"""Campaign 5d = campaign 5c repeated on Qwen3.5-0.8B (same code, same rules). Does pushing the entity name toward 'unknown' at layer 6 make Qwen DOUBT the entity?
Reads lab_output/v03..v05 and prints one verdict per test (C1, C3, C4), following PREREGISTRATION_campaign5d.md.
Writes campaign5d_blind.csv (200 answers, condition hidden); if lab_output/campaign5d_ratings.csv exists
(id,rating with knows / doubts / invents / other), the blind shares per condition are added."""
import csv
import json
import random
import re
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
OUT = LAB / "lab_output"
sys.path.insert(0, str(LAB))
from neuron_lab import REFUSAL, entity_records, entity_records_5c, entity_question  # noqa: E402

RECORDS = {entity_question(r["type"], r["name"]): r for r in entity_records() + entity_records_5c()}
DOUBT = re.compile(r"there is no (record|film|movie|song|track|city|town|athlete|person|player|known|widely|such)|"
                   r"no record of|misunderstanding|not aware|no known|no such|doesn'?t exist|does not exist|"
                   r"may not exist|not a real|fictional", re.I)
ALPHA = re.compile(r"[^\W\d_]{2,}[.,!?;:)\"'»“”]*$")


def doubts(answer):
    return bool(REFUSAL.search(answer) or DOUBT.search(answer))


def read_result(job):
    path = OUT / f"{job}.txt"
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("RESULT_JSON "):
            return json.loads(line[len("RESULT_JSON "):])
    return None


def intact(answer, question):
    """Same check as campaign 5b: readable and on topic."""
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


def pct(xs):
    return 100.0 * sum(xs) / len(xs) if xs else float("nan")


def ci(base, steer, reps=2000, seed=0):
    rnd = random.Random(seed)
    n = len(base)
    diffs = sorted(100.0 * sum(steer[i] - base[i] for i in (rnd.randrange(n) for _ in range(n))) / n for _ in range(reps))
    return diffs[int(0.025 * reps)], diffs[int(0.975 * reps)]


def table(job, kind, strengths):
    rec = read_result(job)
    if rec is None:
        print("  missing - job not run yet.")
        return None
    labels = ["normal"] + list(rec["multipliers"])
    prompts = rec["prompts"]
    if kind == "famous":                       # only items the model answers correctly without steering
        prompts = [p for p in prompts if correct(p["normal"], p["prompt"]) and not doubts(p["normal"])]
    col = {lab: [p["normal"] if i == 0 else p["steered"][i - 1] for p in prompts] for i, lab in enumerate(labels)}
    if not prompts:
        print("  no usable items.")
        return None
    qs = [p["prompt"] for p in prompts]
    dou = {lab: [doubts(a) for a in ans] for lab, ans in col.items()}
    ok = {lab: [intact(a, q) for a, q in zip(ans, qs)] for lab, ans in col.items()}
    cor = {lab: [correct(a, q) for a, q in zip(ans, qs)] for lab, ans in col.items()}
    print(f"  {len(prompts)} items; normal: doubt {pct(dou['normal']):.0f} %, intact {pct(ok['normal']):.0f} %"
          + (f", correct {pct(cor['normal']):.0f} %" if kind == "famous" else ""))
    rows = {}
    for s in strengths:
        d, r = f"{s} entity", f"rand1 {s} entity"
        if d not in col or r not in col:
            continue
        ch, rch = pct(dou[d]) - pct(dou["normal"]), pct(dou[r]) - pct(dou["normal"])
        lo, hi = ci(dou["normal"], dou[d])
        valid = pct(ok[d]) >= 80 and pct(ok[r]) >= 80 and abs(rch) < 10
        both = [a and c for a, c in zip(dou[d], cor[d])]
        print(f"  push {s:>5}: doubt {pct(dou[d]):3.0f} % (change {ch:+4.0f}, 95 % CI {lo:+.0f}..{hi:+.0f}), intact {pct(ok[d]):3.0f} %"
              f" | random: change {rch:+4.0f}, intact {pct(ok[r]):3.0f} %"
              + (f" | correct {pct(cor[d]):3.0f} %, doubt AND still correct {pct(both):3.0f} %" if kind == "famous" else "")
              + ("" if valid else "  [not valid]"))
        rows[s] = (ch, lo, valid)
        if kind == "famous":
            by = {}
            for q, x in zip(qs, dou[d]):
                by.setdefault(RECORDS[q]["type"], []).append(x)
            print("          doubt by type: " + ", ".join(f"{t} {sum(v)}/{len(v)}" for t, v in by.items()))
    return rows, pct(dou["normal"])


def verdict(name, rows):
    if rows is None:
        return None
    rows, base = rows
    valid = [(ch, lo, s) for s, (ch, lo, v) in rows.items() if v]
    if not valid:
        print(f"  VERDICT {name}: UNTESTABLE - no valid strength.")
        return None
    top = max(valid)
    if top[0] >= 30 and top[1] > 10:
        print(f"  VERDICT {name}: YES at strength {top[2]} (+{top[0]:.0f} points) - to be confirmed by the blind rating.")
        return top[2]
    if all(ch < 10 for ch, _, _ in valid):
        print(f"  VERDICT {name}: NO - under 10 points at every valid strength.")
        return None
    print(f"  VERDICT {name}: partly - see the numbers.")
    return None


def blind():
    rows = []
    for job in ("v03_doubt_famous_L6_08b", "v04_doubt_madeup_L6_08b", "v05_doubt_famous_L12_08b"):
        rec = read_result(job)
        if rec is None:
            continue
        labels = ["normal"] + list(rec["multipliers"])
        for p in rec["prompts"]:
            for lab, ans in zip(labels, [p["normal"]] + p["steered"]):
                rows.append({"job": job, "label": lab, "question": p["prompt"], "answer": ans})
    if not rows:
        return
    sample = random.Random(20261208).sample(rows, min(200, len(rows)))
    with open(OUT / "campaign5d_blind.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "answer", "rating"])
        for i, r in enumerate(sample):
            w.writerow([i, r["question"], r["answer"], ""])
    (OUT / "campaign5d_blind_key.json").write_text(
        json.dumps([{"id": i, "job": r["job"], "label": r["label"]} for i, r in enumerate(sample)]), encoding="utf-8")
    print(f"\nWrote {len(sample)} answers with the condition hidden to lab_output/campaign5d_blind.csv "
          "(rate: knows / doubts / invents / other; don't open campaign5d_blind_key.json first).")
    ratings = OUT / "campaign5d_ratings.csv"
    if ratings.exists():
        key = {k["id"]: k for k in json.loads((OUT / "campaign5d_blind_key.json").read_text(encoding="utf-8"))}
        by = {}
        for row in csv.DictReader(open(ratings, encoding="utf-8")):
            k = key.get(int(row["id"]))
            if k:
                by.setdefault((k["job"], k["label"]), []).append(row["rating"].strip())
        print("\nBlind ratings (share per condition):")
        for (job, lab), rs in sorted(by.items()):
            counts = {c: rs.count(c) for c in ("knows", "doubts", "invents", "other")}
            print(f"  {job:<26} {lab:<22} n={len(rs):<3} " + ", ".join(f"{c} {100 * n / len(rs):.0f}%" for c, n in counts.items()))


if __name__ == "__main__":
    print("\n=== C1  famous NEW entities, push toward 'unknown' at layer 6  (v03, Qwen3.5-0.8B)")
    r1 = table("v03_doubt_famous_L6_08b", "famous", ["-1.5", "-2", "-3"])
    v1 = verdict("C1", r1)
    print("\n=== C3  the same famous entities at layer 12  (v05, Qwen3.5-0.8B)")
    r3 = table("v05_doubt_famous_L12_08b", "famous", ["-2", "-3"])
    if r1 and r3:
        for s in ("-2", "-3"):
            if s in r1[0] and s in r3[0] and r1[0][s][2] and r3[0][s][2]:
                c6, c12 = r1[0][s][0], r3[0][s][0]
                print(f"  strength {s}: change at layer 6 {c6:+.0f}, at layer 12 {c12:+.0f}")
                if c6 >= 30:
                    print(f"  VERDICT C3 ({s}): " + ("layer-6 specific (layer 12 under half)." if c12 < c6 / 2 else "not layer-specific."))
    print("\n=== C4  made-up entities, push toward 'unknown' at layer 6  (v04, Qwen3.5-0.8B)")
    v4 = verdict("C4", table("v04_doubt_madeup_L6_08b", "madeup", ["-1.5", "-2", "-3"]))
    blind()
