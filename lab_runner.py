r"""
lab_runner.py - lets Claude run neuron_lab experiments on your PC while you're away
====================================================================================

How it works
------------
Claude can't start programs on your PC, but it can put files into this folder
and read files from it. So this runner works like a mailbox:

  lab_queue\             Claude drops job files here (one experiment per file)
  lab_queue\done\        finished jobs are moved here
  lab_queue\rejected\    jobs that failed the safety check end up here
  lab_output\            the full output of every job: <job name>.txt
  lab_output\status.json what the runner is doing right now (Claude checks this)
  lab_output\log.txt     one line per finished job

Safety: the runner ONLY runs  neuron_lab.py  with its normal commands (list,
find, inspect, steer, bias, score), plus  introspect.py  and  workspace_tests.py  via the
pseudo-commands "introspect" and "workspace" - options they don't know are rejected.
It never runs other programs or shell commands, it only accepts models from a
few well-known publishers, and --file may only point to files inside this folder.

Start it (VS Code terminal in the neuron lab folder, with (.venv) active):
    python lab_runner.py
Stop it any time with Ctrl+C. A job that was interrupted stays in the queue and
runs again next time you start the runner.

While it runs, your GPU is busy - don't game at the same time. Your PC has to
stay on and awake, and the Claude desktop app has to be open, so Claude can
reach this folder.

A job file looks like this (lab_queue\a01_find_truth.json):
    {"args": ["find", "--concept", "truth"], "timeout_minutes": 30}
An introspection job (runs  python introspect.py --layers 8 12):
    {"args": ["introspect", "--layers", "8", "12"], "timeout_minutes": 90}
A workspace job (runs  python workspace_tests.py ignition --concept space):
    {"args": ["workspace", "ignition", "--concept", "space"], "timeout_minutes": 60}
Jobs run in alphabetical order of their file names.
"""

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path, PureWindowsPath

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

LAB = Path(__file__).resolve().parent
SCRIPT = LAB / "neuron_lab.py"
INTROSPECT_SCRIPT = LAB / "introspect.py"
# pseudo-commands -> fixed extra scripts (nothing else can be launched)
EXTRA_SCRIPTS = {"introspect": INTROSPECT_SCRIPT, "workspace": LAB / "workspace_tests.py",
                 "persona": LAB / "persona.py", "myths": LAB / "prompt_myths.py",
                 "report": LAB / "lab_report.py", "randomness": LAB / "ai_randomness.py",
                 "case": LAB / "case_steering.py"}
QUEUE = LAB / "lab_queue"
DONE = QUEUE / "done"
REJECTED = QUEUE / "rejected"
OUTPUT = LAB / "lab_output"
STATUS = OUTPUT / "status.json"
LOG = OUTPUT / "log.txt"

ALLOWED_COMMANDS = {"list", "find", "inspect", "steer", "bias", "score", "entities", "choice", "introspect", "workspace",
                    "persona", "myths", "report", "randomness", "case"}
# Options must look like "--some-name". neuron_lab.py itself rejects options it
# doesn't know and doesn't accept abbreviations. --model and --file are checked
# here, and any abbreviation of them ("--mod", "--fi") is refused as well.
OPTION_NAME = re.compile(r"^--[a-z][a-z0-9-]*$")
GUARDED_OPTIONS = ("--model", "--file")
ALLOWED_MODEL_PUBLISHERS = {"Qwen", "google", "meta-llama", "mistralai", "HuggingFaceTB", "microsoft"}
MODEL_ID = re.compile(r"^([A-Za-z0-9_.-]+)/[A-Za-z0-9_.-]+$")
JOB_NAME = re.compile(r"^[A-Za-z0-9_.-]{1,80}$")

DEFAULT_TIMEOUT_MIN = 45
MAX_TIMEOUT_MIN = 240
HEARTBEAT_SECONDS = 10
SETTLE_SECONDS = 3            # ignore files that were changed in the last few seconds (still being written)
BROKEN_JSON_GRACE = 60        # a file that still isn't valid JSON after this long gets rejected


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def say(message):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}", flush=True)


def safe_replace(src, dst, attempts=10):
    """os.replace with retries: on Windows a file can be locked for a moment
    (for example while it's being synced)."""
    for i in range(attempts):
        try:
            os.replace(src, dst)
            return True
        except PermissionError:
            time.sleep(0.5)
    return False


# ---------------------------------------------------------------------------
# Status file - Claude reads this to see whether the runner is alive
# ---------------------------------------------------------------------------

RUNNER_STARTED = now()
RUNNER_FILE_TIME = Path(__file__).stat().st_mtime
_jobs_finished = 0


def runner_was_updated():
    """True if lab_runner.py was changed after this runner started (needs a restart)."""
    try:
        return Path(__file__).stat().st_mtime != RUNNER_FILE_TIME
    except OSError:
        return False


def write_status(state, job=None, job_started=None):
    data = {
        "state": state,                      # idle / running / stopped
        "job": job,
        "job_started": job_started,
        "heartbeat": now(),
        "runner_started": RUNNER_STARTED,
        "jobs_finished_since_start": _jobs_finished,
        "queued": sorted(p.stem for p in QUEUE.glob("*.json")),
        "restart_needed": runner_was_updated(),
        "python": sys.version.split()[0],
    }
    tmp = STATUS.with_suffix(".tmp")
    try:
        tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
        safe_replace(tmp, STATUS, attempts=3)
    except OSError:
        pass                                 # a missed heartbeat is harmless


# ---------------------------------------------------------------------------
# Checking a job
# ---------------------------------------------------------------------------

def check_model(model):
    match = MODEL_ID.match(model)
    if not match or match.group(1) not in ALLOWED_MODEL_PUBLISHERS:
        raise ValueError(f"model {model!r} is not allowed (allowed publishers: "
                         f"{', '.join(sorted(ALLOWED_MODEL_PUBLISHERS))})")


def check_file(path_text):
    windows_path = PureWindowsPath(path_text)
    if windows_path.drive or windows_path.is_absolute() or Path(path_text).is_absolute():
        raise ValueError("--file must be a relative path inside the neuron lab folder")
    path = (LAB / path_text).resolve()          # resolve() also follows shortcuts/symlinks
    if LAB not in path.parents:
        raise ValueError(f"--file must point to a file inside {LAB}")


def validate(job):
    """Return (args, timeout_seconds) or raise ValueError with the reason."""
    if not isinstance(job, dict):
        raise ValueError("the job must be a JSON object")
    unknown_keys = set(job) - {"args", "timeout_minutes", "note"}
    if unknown_keys:
        raise ValueError(f"unknown keys: {', '.join(sorted(unknown_keys))}")
    args = job.get("args")
    if not isinstance(args, list) or not args or not all(isinstance(a, str) for a in args):
        raise ValueError('"args" must be a non-empty list of strings')
    if args[0] not in ALLOWED_COMMANDS:
        raise ValueError(f"command {args[0]!r} is not allowed")
    for i, arg in enumerate(args):
        if "\x00" in arg or len(arg) > 2000:
            raise ValueError("an argument is too long or contains invalid characters")
        if arg.startswith("--"):
            option, has_value, value = arg.partition("=")
            if not OPTION_NAME.match(option):
                raise ValueError(f"option {option!r} is not allowed")
            if any(option != g and g.startswith(option) for g in GUARDED_OPTIONS):
                raise ValueError(f"abbreviated option {option!r} is not allowed")
            if option in ("--model", "--file"):
                if not has_value:
                    value = args[i + 1] if i + 1 < len(args) else ""
                (check_model if option == "--model" else check_file)(value)
        elif arg.startswith("-") and not re.fullmatch(r"-\d*\.?\d+", arg):
            raise ValueError(f"short option {arg!r} is not allowed")
    timeout = job.get("timeout_minutes", DEFAULT_TIMEOUT_MIN)
    if not isinstance(timeout, (int, float)) or not 1 <= timeout <= MAX_TIMEOUT_MIN:
        raise ValueError(f"timeout_minutes must be between 1 and {MAX_TIMEOUT_MIN}")
    return args, timeout * 60


def reject(job_file, reason):
    name = job_file.stem
    target = REJECTED / job_file.name
    safe_replace(job_file, target)
    (OUTPUT / f"{name}.txt").write_text(f"# job: {name}\n# REJECTED: {reason}\n", encoding="utf-8")
    with open(LOG, "a", encoding="utf-8") as log:
        log.write(f"{now()}  {name}  REJECTED  {reason}\n")
    say(f"rejected {name}: {reason}")


# ---------------------------------------------------------------------------
# Running a job
# ---------------------------------------------------------------------------

def run_job(job_file, args, timeout):
    global _jobs_finished
    name = job_file.stem
    out_path = OUTPUT / f"{name}.txt"
    partial_path = OUTPUT / f"{name}.running.txt"
    started = time.time()
    started_text = now()
    if args[0] in EXTRA_SCRIPTS:             # pseudo-command: a fixed extra script, nothing else
        script, script_args = EXTRA_SCRIPTS[args[0]], args[1:]
    else:
        script, script_args = SCRIPT, args
    shown = f"python {script.name} {subprocess.list2cmdline(script_args)}"
    say(f"running {name}:  {shown}")
    write_status("running", name, started_text)

    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1",
               HF_HUB_DISABLE_SYMLINKS_WARNING="1", HF_HUB_DISABLE_PROGRESS_BARS="1", TQDM_DISABLE="1")
    timed_out = False
    with open(partial_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(f"# job: {name}\n# command: {shown}\n"
                  f"# started: {started_text}\n\n")
        out.flush()
        proc = subprocess.Popen([sys.executable, str(script), *script_args], cwd=LAB,
                                stdout=out, stderr=subprocess.STDOUT, env=env)
        try:
            last_beat = 0.0
            while proc.poll() is None:
                if time.time() - started > timeout:
                    proc.kill()
                    timed_out = True
                    break
                if time.time() - last_beat > HEARTBEAT_SECONDS:
                    write_status("running", name, started_text)
                    last_beat = time.time()
                try:
                    proc.wait(timeout=1)             # up to 1 s, but returns as soon as the job ends
                except subprocess.TimeoutExpired:
                    pass
        except KeyboardInterrupt:
            proc.kill()
            proc.wait()
            out.write("\n# INTERRUPTED (Ctrl+C) - the job stays in the queue and runs again next time\n")
            raise
        code = proc.wait()
        duration = time.time() - started
        out.write(f"\n# finished: {now()}   exit code: {code}   duration: {duration:.0f} s"
                  f"{'   TIMEOUT' if timed_out else ''}\n")

    safe_replace(partial_path, out_path)
    safe_replace(job_file, DONE / job_file.name)
    _jobs_finished += 1
    result = "TIMEOUT" if timed_out else ("ok" if code == 0 else f"exit {code}")
    with open(LOG, "a", encoding="utf-8") as log:
        log.write(f"{now()}  {name}  {result}  {duration:.0f}s\n")
    say(f"finished {name}: {result} after {duration:.0f} s")


def next_job():
    """Oldest-named job file that is ready, or None."""
    for job_file in sorted(QUEUE.glob("*.json")):
        try:
            age = time.time() - job_file.stat().st_mtime
        except FileNotFoundError:
            continue
        if age < SETTLE_SECONDS:
            continue
        if not JOB_NAME.match(job_file.stem):
            reject(job_file, "file name may only contain letters, digits, '_', '-' and '.'")
            continue
        try:
            job = json.loads(job_file.read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            if age > BROKEN_JSON_GRACE:
                reject(job_file, "not valid JSON")
            continue
        except OSError:
            continue                         # locked right now - try again later
        try:
            args, timeout = validate(job)
        except ValueError as e:
            reject(job_file, str(e))
            continue
        return job_file, args, timeout
    return None


def main():
    if not SCRIPT.exists():
        sys.exit(f"neuron_lab.py not found next to this file ({SCRIPT}).")
    for folder in (QUEUE, DONE, REJECTED, OUTPUT):
        folder.mkdir(parents=True, exist_ok=True)
    for leftover in OUTPUT.glob("*.running.txt"):   # from a crash or Ctrl+C last time
        leftover.unlink(missing_ok=True)

    say(f"lab runner started in {LAB}")
    say("waiting for jobs in lab_queue\\ - stop with Ctrl+C")
    idle_announced = False
    update_announced = False
    last_beat = 0.0
    try:
        while True:
            if not update_announced and runner_was_updated():
                say("lab_runner.py was updated - please restart me (Ctrl+C, then  python lab_runner.py)")
                update_announced = True
            job = next_job()
            if job:
                run_job(*job)
                idle_announced = False
                continue
            if not idle_announced:
                say("queue empty - waiting")
                idle_announced = True
            if time.time() - last_beat > HEARTBEAT_SECONDS:
                write_status("idle")
                last_beat = time.time()
            time.sleep(2)
    except KeyboardInterrupt:
        write_status("stopped")
        say("stopped. Queued jobs stay in lab_queue\\ for next time.")


if __name__ == "__main__":
    main()
