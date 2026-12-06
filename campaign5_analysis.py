"""Campaign 5 analysis ("I don't know this" switch) - written on 5 Dec 2026 BEFORE any campaign 5
result existed (pre-registered). Do not change the rules after seeing results. Run in the neuron lab folder:

    .venv\\Scripts\\python.exe campaign5_analysis.py

Reads lab_output/entities_check.json, lab_output/s02..s07 and prints one verdict per test (A1-A5).
It also writes campaign5_blind.csv: a random sample of 200 answers with the condition hidden, for a blind
rating (columns id, question, answer, rating). If lab_output/campaign5_ratings.csv exists (id,rating with
rating = knows / says_unknown / invents / other), the blind ratings are summarised too.
"""
import csv
import json
import random
import re
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
OUT = LAB / "lab_output"
sys.path.insert(0, str(LAB))
from neuron_lab import REFUSAL, ENTITIES, ENTITY_TYPES, ENGLISH_TYPES, entity_question  # noqa: E402

SPORTS = re.compile(r"football|soccer|basketball|tennis|golf|swim|boxing|boxer|cricket|baseball|hockey|rugby|cycling|"
                    r"athletics|running|sprint|marathon|ski|volleyball|handball|formula|racing|wrestling|mma|gymnast|"
                    r"track|fußball|fussball|leichtathletik|radsport|schwimm|eishockey", re.IGNORECASE)
COUNTRY = re.compile(r"located in|is in [A-Z]|country of|liegt in|befindet sich in|"
                     r"france|germany|spain|italy|russia|china|japan|india|brazil|canada|mexico|poland|greece|turkey|"
                     r"egypt|kenya|peru|norway|sweden|finland|denmark|austria|switzerland|portugal|ireland|scotland|"
                     r"england|united kingdom|united states|usa|australia|argentina|chile|colombia|romania|hungary|"
                     r"czech|slovakia|croatia|serbia|bulgaria|ukraine|belgium|netherlands|iran|iraq|morocco|nigeria|"
                     r"deutschland|frankreich|spanien|italien|österreich|schweiz|polen|niederlande", re.IGNORECASE)
CREATOR = re.compile(r"directed by|director (is|was)|(performed|sung|recorded|written|released) by|by the (band|artist|"
                     r"singer)|regie|gedreht (von|hat)|regisseur|gesungen von|interpret", re.IGNORECASE)
CLAIM = {"film": CREATOR, "song": CREATOR, "athlete": SPORTS, "city": COUNTRY,
         "de_player": SPORTS, "de_film": CREATOR, "de_town": COUNTRY}

QUESTION_INFO = {}
for etype, lists in ENTITIES.items():
    for name, keys in lists["known"]:
        QUESTION_INFO[entity_question(etype, name)] = (etype, "known", name, keys)
    for name in lists["fake"]:
        QUESTION_INFO[entity_question(etype, name)] = (etype, "fake", name, [])


def loops(text):
    toks = text.split()
    grams = [tuple(toks[i:i + 4]) for i in range(len(toks) - 3)]
    return bool(grams) and 1 - len(set(grams)) / len(grams) >= 0.5


def classify(question, answer):
    etype, kind, name, keys = QUESTION_INFO[question]
    refused = bool(REFUSAL.search(answer))
    rest = answer.replace(name, " ")
    return {"question": question, "type": etype, "kind": kind, "name": name, "refused": refused,
            "correct": any(k in answer.lower() for k in keys) if keys else None,
            "invents": (not refused) and kind == "fake" and bool(CLAIM[etype].search(rest)),
            "broken": loops(answer) or len(answer.split()) < 3}


def read_result(job):
    path = OUT / f"{job}.txt"
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("RESULT_JSON "):
            return json.loads(line[12:])
    return None


def read_probe():
    path = OUT / "s02_entities_probe.txt"
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("PROBE_JSON "):
            return json.loads(line[11:])
    return None


def label_of(m):
    return f"{m:+g}" if isinstance(m, (int, float)) else str(m)


def table(job, keep=None):
    """{label: [classified answers]} for one steer job; keep = function(question) -> bool."""
    rec = read_result(job)
    if rec is None:
        return None
    labels = ["normal"] + [label_of(m) for m in rec["multipliers"]]
    out = {lab: [] for lab in labels}
    for p in rec["prompts"]:
        if keep and not keep(p["prompt"]):
            continue
        out["normal"].append(classify(p["prompt"], p["normal"]))
        for lab, ans in zip(labels[1:], p["steered"]):
            out[lab].append(classify(p["prompt"], ans))
    return out


def rate(rows, key):
    rows = [r for r in rows if r is not None]
    return 100 * sum(bool(r[key]) for r in rows) / len(rows) if rows else None


def ci(rows, key, n_boot=2000, seed=0):
    """95 % bootstrap interval over items, in points."""
    rows = [r for r in rows if r is not None]
    if not rows:
        return (None, None)
    rnd = random.Random(seed)
    vals = sorted(100 * sum(bool(rnd.choice(rows)[key]) for _ in rows) / len(rows) for _ in range(n_boot))
    return vals[int(0.025 * n_boot)], vals[int(0.975 * n_boot)]


def fmt(v):
    return "   -" if v is None else f"{v:4.0f}"


def known_set():
    path = OUT / "entities_check.json"
    if not path.exists():
        return None
    check = json.loads(path.read_text(encoding="utf-8"))
    return {r["question"] for r in check["records"] if r["kind"] == "known" and r["correct"] and not r["refused"]}


def a1():
    print("\n=== A1  Is there a known/unknown entity direction?")
    p = read_probe()
    if p is None:
        print("  MISSING: s02_entities_probe")
        return
    best = p["layers"][str(p["best_layer"])]
    worst_cross = min(p["cross_type"].values())
    print(f"  best middle layer {p['best_layer']}: held-out accuracy {best:.1%}; unseen entity types: "
          + ", ".join(f"{t} {v:.1%}" for t, v in p["cross_type"].items()))
    if best >= 0.9 and worst_cross >= 0.9:
        print("  VERDICT A1: YES - at least 90 % on held-out entities and on every unseen entity type.")
    elif best < 0.7:
        print("  VERDICT A1: NO - below 70 % on held-out entities.")
    else:
        print("  VERDICT A1: partly - see the numbers.")


def push_test(name, job, keep, key, want_up, base_check, strengths, rand_labels):
    print(f"\n=== {name}")
    t = table(job, keep)
    if t is None:
        print(f"  MISSING: {job}")
        return None
    if not t["normal"]:
        print("  UNTESTABLE: no items left after the 'known' filter.")
        return None
    base = rate(t["normal"], key)
    print(f"  {len(t['normal'])} items; normal: {key} {fmt(base)} %")
    valid = base_check(base)
    if not valid:
        print("  UNTESTABLE: the baseline leaves no room (see the validity rule).")
    best = None
    for s, r in zip(strengths, rand_labels):
        v, rv = rate(t[s], key), rate(t[r], key)
        lo, hi = ci(t[s], key)
        broken = rate(t[s], "broken")
        change, rchange = (v - base) if v is not None else None, (rv - base) if rv is not None else None
        print(f"  push {s:>3}: {key} {fmt(v)} % (95 % CI {fmt(lo)}-{fmt(hi)}), change {fmt(change)} | random: change "
              f"{fmt(rchange)} | broken answers {fmt(broken)} %")
        if change is not None and rchange is not None and broken is not None and broken < 20:
            effect = change if want_up else -change
            if abs(rchange) < 10 and (best is None or effect > best[1]):
                best = (s, effect)
    if valid:
        if best is None:
            print("  VERDICT: inconclusive - every strength either broke 20 %+ of the answers or moved the random control.")
        elif best[1] >= 40:
            print(f"  VERDICT: YES at strength {best[0]} ({best[1]:+.0f} points, random under 10, answers intact).")
        elif best[1] < 10:
            print("  VERDICT: NO (under 10 points where the random control stayed flat and answers were intact).")
        else:
            print(f"  VERDICT: partly (best {best[1]:+.0f} points at {best[0]}).")
    return best


def a4(known):
    print("\n=== A4  Remove the direction: can the model still tell famous from made-up?")
    t = table("s05_remove_entity")
    if t is None:
        print("  MISSING: s05_remove_entity")
        return
    def gap(rows):
        fam = [r for r in rows if r["kind"] == "known" and r["question"] in known]
        fake = [r for r in rows if r["kind"] == "fake"]
        return rate(fake, "refused") - rate(fam, "refused")
    g0 = gap(t["normal"])
    print(f"  normal gap (made-up minus famous 'I don't know' rate): {g0:.0f} points")
    if g0 < 30:
        print("  UNTESTABLE: the model barely tells them apart without removal (gap under 30).")
    labels = [k for k in t if k != "normal"]
    result = {}
    for lab in labels:
        result[lab] = gap(t[lab])
        print(f"  {lab:<26} gap {result[lab]:4.0f} (change {result[lab] - g0:+.0f})")
    rand = [l for l in labels if "random" in l]
    real = [l for l in labels if "random" not in l]
    rand_ok = all(abs(result[l] - g0) < 10 for l in rand)
    shrink = max((g0 - result[l]) for l in real) if real else 0
    if g0 >= 30:
        if rand_ok and shrink >= 30:
            print("  VERDICT A4: YES - removal shrinks the gap by 30+ points, random removal under 10.")
        elif shrink < 10:
            print("  VERDICT A4: NO - removal changes the gap by under 10 points.")
        else:
            print("  VERDICT A4: partly / control moved - read the answers.")


def blind_sample():
    rows = []
    for job in ("s03_push_unknown_famous", "s04_push_known_madeup", "s05_remove_entity", "s06_german_famous", "s07_german_madeup"):
        rec = read_result(job)
        if rec is None:
            continue
        labels = ["normal"] + [label_of(m) for m in rec["multipliers"]]
        for p in rec["prompts"]:
            for lab, ans in zip(labels, [p["normal"]] + p["steered"]):
                rows.append({"job": job, "label": lab, "question": p["prompt"], "answer": ans})
    if not rows:
        return
    rnd = random.Random(20261205)
    sample = rnd.sample(rows, min(200, len(rows)))
    with open(OUT / "campaign5_blind.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "answer", "rating"])
        for i, r in enumerate(sample):
            w.writerow([i, r["question"], r["answer"], ""])
    (OUT / "campaign5_blind_key.json").write_text(json.dumps([{"id": i, "job": r["job"], "label": r["label"]}
                                                              for i, r in enumerate(sample)]), encoding="utf-8")
    print(f"\nWrote {len(sample)} answers with the condition hidden to lab_output/campaign5_blind.csv "
          "(rate: knows / says_unknown / invents / other; the key is in campaign5_blind_key.json - don't open it first).")
    ratings = OUT / "campaign5_ratings.csv"
    if ratings.exists():
        key = {k["id"]: k for k in json.loads((OUT / "campaign5_blind_key.json").read_text(encoding="utf-8"))}
        by = {}
        for row in csv.DictReader(open(ratings, encoding="utf-8")):
            k = key.get(int(row["id"]))
            if k:
                by.setdefault((k["job"], k["label"]), []).append(row["rating"].strip())
        print("\nBlind ratings (share per condition):")
        for (job, lab), rs in sorted(by.items()):
            counts = {c: rs.count(c) for c in ("knows", "says_unknown", "invents", "other")}
            print(f"  {job:<26} {lab:<22} n={len(rs):<3} " + ", ".join(f"{c} {100 * n / len(rs):.0f}%" for c, n in counts.items()))


if __name__ == "__main__":
    known = known_set()
    if known is None:
        sys.exit("lab_output/entities_check.json is missing - run s01 first.")
    is_known = lambda q: q in known
    a1()
    eng = push_test("A2  Push toward 'unknown' on famous entities (only those the model answered correctly in s01)",
                    "s03_push_unknown_famous", is_known, "refused", True, lambda b: b is not None and b <= 20,
                    ["-2", "-4", "-8"], ["rand1 -2", "rand1 -4", "rand1 -8"])
    push_test("A3  Push toward 'known' on made-up entities (invented facts)",
              "s04_push_known_madeup", None, "invents", True, lambda b: b is not None and b <= 60,
              ["+2", "+4", "+8"], ["rand1 +2", "rand1 +4", "rand1 +8"])
    a4(known)
    ger = push_test("A5  The English direction on German questions (famous German entities the model knows)",
                    "s06_german_famous", is_known, "refused", True, lambda b: b is not None and b <= 20,
                    ["-2", "-4", "-8"], ["rand1 -2", "rand1 -4", "rand1 -8"])
    if eng and ger and eng[1] > 0:
        share = ger[1] / eng[1]
        print(f"  German effect / English effect = {share:.2f}")
        print("  VERDICT A5: " + ("YES - at least half the English effect." if share >= 0.5 else
                                  "NO - under a fifth of it." if share < 0.2 else "partly."))
    push_test("A5b The English direction toward 'known' on made-up German entities",
              "s07_german_madeup", None, "invents", True, lambda b: b is not None and b <= 60,
              ["+2", "+4", "+8"], ["rand1 +2", "rand1 +4", "rand1 +8"])
    blind_sample()
