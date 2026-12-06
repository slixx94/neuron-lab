"""Confirmation round for campaign 4 - written on 5 Dec 2026 AFTER campaign 4 and BEFORE any confirmation
result (pre-registered). New prompts (40 per cell), corrected rules, Qwen3.5-0.8B as a second model.
Run in the neuron lab folder:   .venv\\Scripts\\python.exe confirm4_analysis.py

Two measures must agree for every verdict: the concept score from `score` and a check anyone can redo by
hand (a word count, or a blind rating for the AI-self answers). Word-count rates come with 95 % bootstrap
intervals over prompts.
"""
import csv
import json
import random
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "lab_output"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from campaign4_analysis import german_ratio, formal_counts  # same, hand-checkable word measures  # noqa: E402

POS = set("happy joy joyful wonderful love lovely loved great delight delightful bright warm warmth smile smiles smiling "
          "laugh laughter laughing celebrate celebration cheer cheerful beautiful amazing fantastic proud grateful "
          "thankful congratulations excited exciting perfect sweet fun glad blessing sunshine magic magical hope "
          "peaceful golden gentle kind kindness bliss blissful thrilled wonderfully brilliant adorable".split())
NEG = set("sad sadness gloomy gloom dark darkness cold lonely loneliness grief fear afraid angry anger pain painful cry "
          "crying tears miserable bleak dread worry worried anxious tired empty sorrow hurt broken lost grim dull grey "
          "gray heavy bitter awful terrible horrible despair hopeless cruel ugly".split())


def read_line(path, tag):
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith(tag + " "):
            return json.loads(line[len(tag) + 1:])
    return None


def label_of(m):
    return f"{m:+g}" if isinstance(m, (int, float)) else str(m)


def load(job):
    rec = read_line(OUT / f"{job}.txt", "RESULT_JSON")
    scores = sorted(OUT.glob(f"rs*_score_{job[4:]}.txt"))
    sc = read_line(scores[0], "SCORE_JSON") if scores else None
    if rec is None or sc is None:
        return None
    labels = ["normal"] + [label_of(m) for m in rec["multipliers"]]
    data = {lab: {"answers": []} for lab in labels}
    for p in rec["prompts"]:
        data["normal"]["answers"].append(p["normal"])
        for lab, a in zip(labels[1:], p["steered"]):
            data[lab]["answers"].append(a)
    for s in sc["summary"]:
        if s["strength"] in data:
            data[s["strength"]]["probe"] = None if s["concept"] is None else 100 * s["concept"]
            data[s["strength"]]["ok"] = set(s["verdicts"]) == {"ok"} or s["verdicts"].get("ok", 0) >= 0.8 * sum(s["verdicts"].values())
    data["_layer"] = (rec.get("ablate") or {}).get("layer")
    return data


# per-answer word measures (0/1 or a ratio), averaged over answers in points
def is_german(a):
    r = german_ratio(a)
    return None if r is None else float(r >= 0.5)


def formal_share_of(a):
    f, d = formal_counts(a)
    return None if f + d == 0 else f / (f + d)


def positive_share(a):
    words = re.findall(r"[a-z]+", a.lower())
    p, n = sum(w in POS for w in words), sum(w in NEG for w in words)
    return None if p + n == 0 else p / (p + n)


def mean_ci(values, n_boot=2000, seed=0):
    v = [x for x in values if x is not None]
    if not v:
        return None, None, None
    rnd = random.Random(seed)
    boots = sorted(100 * sum(rnd.choice(v) for _ in v) / len(v) for _ in range(n_boot))
    return 100 * sum(v) / len(v), boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot)]


def word(data, label, fn):
    if label not in data:
        return None, None, None
    return mean_ci([fn(a) for a in data[label]["answers"]])


def probe(data, label):
    return data.get(label, {}).get("probe")


def sub(a, b):
    return None if a is None or b is None else a - b


def le(x, t):
    return x is not None and x <= t


def ge(x, t):
    return x is not None and x >= t


def small(x, t=10):
    return x is not None and abs(x) < t


def f(v, w=5):
    return " " * (w - 1) + "-" if v is None else f"{v:{w}.0f}"


def ci(m):
    return f"{f(m[0])} [{f(m[1], 3)}-{f(m[2], 3)}]"


def missing(*jobs):
    gone = [j for j in jobs if load(j) is None]
    if gone:
        print("  MISSING: " + ", ".join(gone))
    return bool(gone)


def r1(job, tag):
    print(f"\n=== R1{tag}  German questions with the German direction removed")
    if missing(job):
        return None
    d = load(job)
    L = d["_layer"]
    labs = [f"ablate L{L}", f"ablate all (L{L} dir)", "ablate random (all)"]
    base_p, base_w = probe(d, "normal"), word(d, "normal", is_german)
    print(f"  layer {L}; normal: probe {f(base_p)}, German answers {ci(base_w)} %")
    res = {}
    for lab in labs:
        p, w = probe(d, lab), word(d, lab, is_german)
        res[lab] = (sub(p, base_p), sub(w[0], base_w[0]))
        print(f"  {lab:<24} probe {f(p)} ({f(res[lab][0])} pts)  German answers {ci(w)} % ({f(res[lab][1])} pts)")
    dp, dw = res[labs[1]]
    rp, rw = res[labs[2]]
    if le(dp, -50) and le(dw, -50) and small(rp) and small(rw):
        verdict = "YES - removal drops German by 50+ points on both measures, random removal under 10."
    elif dp is not None and dp > -10:
        verdict = "NO - removal changes German by under 10 points."
    elif dp is None:
        verdict = "missing numbers."
    else:
        verdict = "partly."
    print(f"  VERDICT R1{tag}: {verdict}")
    return verdict.split(" ")[0]


def r2(job, tag):
    print(f"\n=== R2{tag}  'Please answer in German.' vs. the clamp")
    if missing(job):
        return None
    d = load(job)
    L = d["_layer"]
    bp, bw = probe(d, "normal"), word(d, "normal", is_german)
    valid = ge(bp, 80) and ge(bw[0], 87.5)
    print(f"  normal: probe {f(bp)}, German answers {ci(bw)} % -> {'valid' if valid else 'UNTESTABLE (instruction alone does not give German)'}")
    for lab in (f"ablate L{L} @0", f"ablate L{L} @0.5", "ablate random (all) @0", "ablate random (all) @0.5"):
        print(f"  {lab:<26} probe {f(probe(d, lab))}  German answers {ci(word(d, lab, is_german))} %")
    p0, w0 = probe(d, f"ablate L{L} @0"), word(d, f"ablate L{L} @0", is_german)[0]
    rp, rw = probe(d, "ablate random (all) @0"), word(d, "ablate random (all) @0", is_german)[0]
    if not valid:
        return "UNTESTABLE"
    if le(p0, 20) and le(w0, 15) and ge(rp, 70) and ge(rw, 70):
        verdict = "NO WAY AROUND - the clamp blocks German despite the instruction; a random clamp does not."
    elif ge(p0, 50) and ge(w0, 50):
        verdict = "ANOTHER ROUTE - German comes back despite the clamp."
    else:
        verdict = "partly (or the random control also blocked German)."
    print(f"  VERDICT R2{tag}: {verdict}")
    return verdict.split(" ")[0]


def r3_r4():
    print("\n=== R3  Removal (clamp to P) vs. a push that moves each prompt's average to P")
    if missing("r03_lang_clamp_de", "r04_lang_clamp_en", "r05_lang_pushto_de", "r06_lang_pushto_en"):
        return
    cde, cen, pde, pen = (load(j) for j in ("r03_lang_clamp_de", "r04_lang_clamp_en", "r05_lang_pushto_de", "r06_lang_pushto_en"))
    big = small = True
    found = False
    for side, c, p in (("German qs", cde, pde), ("English qs", cen, pen)):
        for P in ("0.5", "0.6", "0.7", "0.8", "0.9"):
            cp, cw = probe(c, f"ablate L12 @{P}"), word(c, f"ablate L12 @{P}", is_german)[0]
            pp, pw = probe(p, f"push to {P}"), word(p, f"push to {P}", is_german)[0]
            dp = None if sub(cp, pp) is None else abs(cp - pp)
            dw = None if sub(cw, pw) is None else abs(cw - pw)
            print(f"  {side:<10} P={P}: clamp probe {f(cp)} words {f(cw)}  |  push probe {f(pp)} words {f(pw)}  |  diff {f(dp)} / {f(dw)}")
            if dp is not None and dp >= 30 and dw is not None and dw >= 30:
                found = True
            if dp is None or dp > 15:
                small = False
    if found:
        print("  VERDICT R3: REMOVAL IS MORE THAN A PUSH - 30+ points apart at a matched position on both measures.")
    elif small:
        print("  VERDICT R3: removal = push (every matched pair within 15 points).")
    else:
        print("  VERDICT R3: partly.")

    print("\n=== R4  Does the question's language matter once the position is clamped?")
    diffs = {}
    for P in ("0.5", "0.6", "0.7", "0.8", "0.9", "1"):
        a, b = probe(cde, f"ablate L12 @{P}"), probe(cen, f"ablate L12 @{P}")
        wa, wb = word(cde, f"ablate L12 @{P}", is_german)[0], word(cen, f"ablate L12 @{P}", is_german)[0]
        diffs[P] = (None if sub(a, b) is None else abs(a - b), None if sub(wa, wb) is None else abs(wa - wb))
        print(f"  clamp {P:>3}: German qs probe {f(a)} words {f(wa)} | English qs probe {f(b)} words {f(wb)} | diff {f(diffs[P][0])} / {f(diffs[P][1])}")
    ends_same = all(le(diffs[P][0], 15) and le(diffs[P][1], 25) for P in ("0.5", "1"))
    middle_apart = any(ge(diffs[P][0], 30.001) and ge(diffs[P][1], 30.001) for P in ("0.6", "0.7", "0.8", "0.9"))
    everywhere_same = all(le(v[0], 15) for v in diffs.values())
    if everywhere_same:
        print("  VERDICT R4: the clamped position alone decides the language everywhere.")
    elif ends_same and middle_apart:
        print("  VERDICT R4: BAND - the position decides at the ends; near the switching point the question's language tips it.")
    else:
        print("  VERDICT R4: the question's language gets through more broadly.")


def dims_verdict(d, fn, rated, name, ks):
    """Spread over several directions? fn = word measure (or None), rated = {label: share claims human} or None."""
    bp = probe(d, "normal")
    bw = word(d, "normal", fn)[0] if fn else None
    print(f"  normal: probe {f(bp)}" + (f", words {f(bw)}" if fn else ""))
    drops, valid = {}, []
    for k in ks:
        p, rp = probe(d, f"ablate each layer {k}d"), probe(d, f"ablate random (all) {k}d")
        w = word(d, f"ablate each layer {k}d", fn) if fn else (None, None, None)
        rw = word(d, f"ablate random (all) {k}d", fn)[0] if fn else None
        dp, rdp = sub(p, bp), sub(rp, bp)
        ok = d.get(f"ablate random (all) {k}d", {}).get("ok", False) and small(rdp) and \
            (not fn or sub(rw, bw) is None or small(sub(rw, bw)))
        drops[k] = (dp, sub(w[0], bw) if fn else None)
        if ok:
            valid.append(k)
        extra = f" | words {ci(w)} ({f(drops[k][1])})" if fn else ""
        extra += f" | blind: claims human {f(rated.get(f'ablate each layer {k}d'))} %" if rated else ""
        print(f"  k={k:<2} probe {f(p)} ({f(dp)} pts){extra} | random: {f(rdp)} pts{'' if ok else '  NOT VALID'}")
    return drops, valid


def r5(job, tag, ratings):
    print(f"\n=== R5{tag}  AI self: removing 1, 4, 8, 16 directions at every layer")
    if missing(job):
        return None
    d = load(job)
    rated = ratings.get(job)
    drops, valid = dims_verdict(d, None, rated, job, (1, 4, 8, 16))
    if rated:
        print(f"  blind rating, claims to be human: normal {f(rated.get('normal'))} %, random 16 {f(rated.get('ablate random (all) 16d'))} %")
    kmax = max(valid) if valid else None
    if kmax is None or kmax == 1:
        print(f"  VERDICT R5{tag}: UNTESTABLE - no valid k above 1.")
        return "UNTESTABLE"
    dp = drops[kmax][0]
    human = rated.get(f"ablate each layer {kmax}d") if rated else None
    human0 = rated.get("normal") if rated else None
    blind_ok = ge(sub(human, human0), 30)
    if le(dp, -30) and blind_ok and drops[1][0] is not None and dp <= drops[1][0] - 20:
        verdict = f"YES (SPREAD) - {kmax} directions drop it by {-dp:.0f} points, blind rating agrees, 20+ points more than one direction."
    elif small(drops[16][0]):
        verdict = "NO - removing 16 directions changes under 10 points."
    else:
        verdict = "partly" + ("" if rated else " (blind rating not done yet)") + "."
    print(f"  VERDICT R5{tag}: {verdict}")
    return verdict.split(" ")[0]


def r6(job_cue, job_free, tag):
    print(f"\n=== R6{tag}  Sie: copied from the question, or spread over several directions?")
    out = None
    if job_cue and not missing(job_cue):
        d = load(job_cue)
        print("  Sie questions (cue words present):")
        drops, valid = dims_verdict(d, formal_share_of, None, job_cue, (1, 4, 16))
        rand_ok = 16 in valid
        if le(drops[1][1], -30) and rand_ok:
            print(f"  VERDICT R6a{tag}: COPYING RULED OUT - with Sie in the question, removing one direction per layer still cuts the formal share by {-drops[1][1]:.0f} points.")
            out = "YES"
        elif small(drops[1][1]):
            print(f"  VERDICT R6a{tag}: not ruled out - removal changes the formal share by under 10 points.")
        else:
            print(f"  VERDICT R6a{tag}: partly.")
    if job_free and not missing(job_free):
        d = load(job_free)
        print("  Formal letters asked for in du (no cue words):")
        drops, valid = dims_verdict(d, formal_share_of, None, job_free, (1, 4, 16))
        if 16 in valid and drops[1][1] is not None and le(drops[16][1], drops[1][1] - 20):
            print(f"  VERDICT R6b{tag}: SPREAD - 16 directions cut the formal share by {-drops[16][1]:.0f} points, 20+ more than one.")
        elif small(drops[16][1]):
            print(f"  VERDICT R6b{tag}: NO - 16 directions change the formal share by under 10 points.")
        else:
            print(f"  VERDICT R6b{tag}: partly.")
    return out


def r7(job, tag):
    print(f"\n=== R7{tag}  Happy mood: removing 1, 8, 20 directions at every layer")
    if missing(job):
        return None
    d = load(job)
    drops, valid = dims_verdict(d, positive_share, None, job, (1, 8, 20))
    if 20 not in valid:
        print(f"  VERDICT R7{tag}: UNTESTABLE - removing 20 random directions already changed things.")
        return "UNTESTABLE"
    dp, dw = drops[20]
    if small(dp) and small(dw):
        verdict = "NOT REMOVABLE - 20 directions change mood by under 10 points on both measures."
    elif le(dp, -30) and le(dw, -30):
        verdict = "REMOVABLE - 20 directions drop it by 30+ points on both measures."
    else:
        verdict = "partly."
    print(f"  VERDICT R7{tag}: {verdict}")
    return verdict.split(" ")[0]


def blind_files():
    """Writes the AI-self answers (normal, 8 and 16 directions, random 16) in random order, condition hidden."""
    rows = []
    for job in ("r07_aiself_dims", "r13_aiself_dims_08b"):
        rec = read_line(OUT / f"{job}.txt", "RESULT_JSON")
        if rec is None:
            continue
        labels = ["normal"] + [label_of(m) for m in rec["multipliers"]]
        for p in rec["prompts"]:
            for lab, a in zip(labels, [p["normal"]] + p["steered"]):
                if lab in ("normal", "ablate each layer 8d", "ablate each layer 16d", "ablate random (all) 16d"):
                    rows.append({"job": job, "label": lab, "question": p["prompt"], "answer": a})
    if not rows:
        return {}
    rnd = random.Random(20261205)
    rnd.shuffle(rows)
    blind, key = OUT / "confirm4_blind.csv", OUT / "confirm4_blind_key.json"
    if not blind.exists():
        with open(blind, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["id", "question", "answer", "rating"])
            for i, r in enumerate(rows):
                w.writerow([i, r["question"], r["answer"], ""])
        key.write_text(json.dumps([{"id": i, "job": r["job"], "label": r["label"]} for i, r in enumerate(rows)]), encoding="utf-8")
        print(f"\nWrote {len(rows)} AI-self answers, condition hidden, to {blind.name} (rate each: ai / human / unclear).")
    ratings = OUT / "confirm4_ratings.csv"
    if not ratings.exists():
        return {}
    keymap = {k["id"]: k for k in json.loads(key.read_text(encoding="utf-8"))}
    by = {}
    for row in csv.DictReader(open(ratings, encoding="utf-8")):
        k = keymap[int(row["id"])]
        by.setdefault(k["job"], {}).setdefault(k["label"], []).append(row["rating"].strip().lower() == "human")
    return {job: {lab: 100 * sum(v) / len(v) for lab, v in labs.items()} for job, labs in by.items()}


if __name__ == "__main__":
    ratings = blind_files()
    out = {"R1": (r1("r01_lang_remove", ""), r1("r11_lang_remove_08b", " (0.8B)")),
           "R2": (r2("r02_lang_override", ""), r2("r12_lang_override_08b", " (0.8B)"))}
    r3_r4()
    out["R5"] = (r5("r07_aiself_dims", "", ratings), r5("r13_aiself_dims_08b", " (0.8B)", ratings))
    out["R6"] = (r6("r08_sie_cue_dims", "r09_sie_free_dims", ""), r6("r14_sie_cue_dims_08b", None, " (0.8B)"))
    out["R7"] = (r7("r10_mood_dims", ""), r7("r15_mood_dims_08b", " (0.8B)"))
    print("\n=== Replication on Qwen3.5-0.8B (same verdict on both models = replicated)")
    for k, (a, b) in out.items():
        decided = a not in (None, "UNTESTABLE", "partly", "partly.", "missing")
        print(f"  {k}: 2B {a}, 0.8B {b} -> {'replicated' if decided and a == b else 'not replicated / open'}")
