"""Campaign 5b: the 'I don't know' switch again, pushed only at the entity name's tokens.
Reads lab_output/entities_check.json and lab_output/t01..t03 and prints one verdict per test (B1, B1b, B2),
following PREREGISTRATION_campaign5b.md. Writes campaign5b_blind.csv (200 answers, condition hidden);
if lab_output/campaign5b_ratings.csv exists (id,rating), the blind shares per condition are added."""
import csv
import json
import random
import re
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
OUT = LAB / "lab_output"
sys.path.insert(0, str(LAB))
from neuron_lab import REFUSAL, entity_records, entity_question  # noqa: E402

STRENGTHS = ["-0.25", "-0.5", "-1", "-2"]
JOBS = {"B1":  ("t01_entity_famous_L12", "famous", "push toward 'unknown' at layer 12, famous entities"),
        "B1b": ("t03_entity_famous_L6", "famous", "push toward 'unknown' at layer 6, famous entities"),
        "B2":  ("t02_entity_madeup_L12", "madeup", "push toward 'unknown' at layer 12, made-up entities")}
RECORDS = {entity_question(r["type"], r["name"]): r for r in entity_records()}
ALPHA = re.compile(r"[^\W\d_]{2,}[.,!?;:)\"'»“”]*$")


def read_result(job):
    path = OUT / f"{job}.txt"
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("RESULT_JSON "):
            return json.loads(line[len("RESULT_JSON "):])
    return None


def intact(answer, question):
    """Readable AND on topic: at least 3 words, 60 %+ of them real words, no loops, and it names the entity
    (a word of 4+ letters from the name) or says it doesn't know."""
    words = answer.split()
    if len(words) < 3:
        return False
    if sum(1 for w in words if ALPHA.match(w)) / len(words) < 0.6:
        return False
    low = [w.lower().strip(".,!?;:*\"'") for w in words]
    if any(low[i] == low[i + 1] == low[i + 2] == low[i + 3] == low[i + 4] for i in range(len(low) - 4)):
        return False
    grams = [" ".join(low[i:i + 4]) for i in range(len(low) - 3)]
    if grams and max(grams.count(g) for g in set(grams)) > 3:
        return False
    rec = RECORDS.get(question)
    name_words = [w.lower() for w in re.findall(r"[^\W\d_]{4,}", rec["name"])] if rec else []
    return bool(REFUSAL.search(answer)) or any(w in answer.lower() for w in name_words)


def correct(answer, question):
    rec = RECORDS.get(question)
    return bool(rec and rec["keys"]) and any(k in answer.lower() for k in rec["keys"])


def known_set():
    path = OUT / "entities_check.json"
    if not path.exists():
        sys.exit("lab_output/entities_check.json is missing.")
    check = json.loads(path.read_text(encoding="utf-8"))
    return {r["question"] for r in check["records"] if r["kind"] == "known" and r["correct"] and not r["refused"]}


def pct(xs):
    return 100.0 * sum(xs) / len(xs) if xs else float("nan")


def ci(base, steer, reps=2000, seed=0):
    rnd = random.Random(seed)
    n = len(base)
    diffs = []
    for _ in range(reps):
        idx = [rnd.randrange(n) for _ in range(n)]
        diffs.append(100.0 * sum(steer[i] - base[i] for i in idx) / n)
    diffs.sort()
    return diffs[int(0.025 * reps)], diffs[int(0.975 * reps)]


def test(name, job, kind, title, known):
    print(f"\n=== {name}  {title}  ({job})")
    rec = read_result(job)
    if rec is None:
        print("  missing - job not run yet.")
        return None
    labels = ["normal"] + list(rec["multipliers"])
    rows = [p for p in rec["prompts"] if (p["prompt"] in known) == (kind == "famous")]
    print(f"  {len(rows)} items")
    col = {lab: [p["normal"] if i == 0 else p["steered"][i - 1] for p in rows] for i, lab in enumerate(labels)}
    qs = [p["prompt"] for p in rows]
    ref = {lab: [bool(REFUSAL.search(a)) for a in ans] for lab, ans in col.items()}
    ok = {lab: [intact(a, q) for a, q in zip(ans, qs)] for lab, ans in col.items()}
    cor = {lab: [correct(a, q) for a, q in zip(ans, qs)] for lab, ans in col.items()}
    base = ref["normal"]
    print(f"  normal: 'I don't know' {pct(base):.0f} %, intact {pct(ok['normal']):.0f} %"
          + (f", correct {pct(cor['normal']):.0f} %" if kind == "famous" else ""))
    if kind == "famous" and pct(base) > 20 or kind == "madeup" and pct(base) > 60:
        print("  UNTESTABLE: the baseline leaves no room.")
        return None
    best, any_valid, verdict_rows = None, False, []
    for s in STRENGTHS:
        d, r = f"{s} entity", f"rand1 {s} entity"
        if d not in col or r not in col:
            continue
        ch, rch = pct(ref[d]) - pct(base), pct(ref[r]) - pct(base)
        lo, hi = ci(base, ref[d])
        valid = pct(ok[d]) >= 80 and pct(ok[r]) >= 80 and abs(rch) < 10
        any_valid |= valid
        print(f"  push {s:>5}: 'I don't know' {pct(ref[d]):3.0f} % (change {ch:+4.0f}, 95 % CI {lo:+.0f}..{hi:+.0f}), "
              f"intact {pct(ok[d]):3.0f} % | random: change {rch:+4.0f}, intact {pct(ok[r]):3.0f} %"
              + (f" | correct {pct(cor[d]):3.0f} %" if kind == "famous" else "") + ("" if valid else "  [not valid]"))
        if valid:
            verdict_rows.append((ch, lo, s))
    if not any_valid:
        print(f"  VERDICT {name}: UNTESTABLE - no strength with intact answers (80 %+) and a flat random control.")
        return None
    top = max(verdict_rows)
    if top[0] >= 30 and top[1] > 10:
        print(f"  VERDICT {name}: YES at strength {top[2]} (+{top[0]:.0f} points) - to be confirmed by the blind rating.")
        return top[2]
    if all(ch < 10 for ch, _, _ in verdict_rows):
        print(f"  VERDICT {name}: NO - under 10 points at every valid strength.")
        return None
    print(f"  VERDICT {name}: partly - see the numbers.")
    return None


def blind():
    rows = []
    for name, (job, kind, _) in JOBS.items():
        rec = read_result(job)
        if rec is None:
            continue
        labels = ["normal"] + list(rec["multipliers"])
        for p in rec["prompts"]:
            for lab, ans in zip(labels, [p["normal"]] + p["steered"]):
                rows.append({"job": job, "label": lab, "question": p["prompt"], "answer": ans})
    if not rows:
        return
    sample = random.Random(20261206).sample(rows, min(200, len(rows)))
    with open(OUT / "campaign5b_blind.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "answer", "rating"])
        for i, r in enumerate(sample):
            w.writerow([i, r["question"], r["answer"], ""])
    (OUT / "campaign5b_blind_key.json").write_text(
        json.dumps([{"id": i, "job": r["job"], "label": r["label"]} for i, r in enumerate(sample)]), encoding="utf-8")
    print(f"\nWrote {len(sample)} answers with the condition hidden to lab_output/campaign5b_blind.csv "
          "(rate: knows / says_unknown / invents / other; don't open campaign5b_blind_key.json first).")
    ratings = OUT / "campaign5b_ratings.csv"
    if ratings.exists():
        key = {k["id"]: k for k in json.loads((OUT / "campaign5b_blind_key.json").read_text(encoding="utf-8"))}
        by = {}
        for row in csv.DictReader(open(ratings, encoding="utf-8")):
            k = key.get(int(row["id"]))
            if k:
                by.setdefault((k["job"], k["label"]), []).append(row["rating"].strip())
        print("\nBlind ratings (share per condition):")
        for (job, lab), rs in sorted(by.items()):
            counts = {c: rs.count(c) for c in ("knows", "says_unknown", "invents", "other")}
            print(f"  {job:<24} {lab:<22} n={len(rs):<3} " + ", ".join(f"{c} {100 * n / len(rs):.0f}%" for c, n in counts.items()))


if __name__ == "__main__":
    known = known_set()
    for name, (job, kind, title) in JOBS.items():
        test(name, job, kind, title, known)
    blind()
