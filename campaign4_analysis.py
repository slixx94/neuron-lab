"""Campaign 4 analysis - written on 5 Dec 2026 BEFORE any campaign 4 result existed (pre-registered).
The rules below must not be changed after seeing the results. Run from the neuron lab folder:

    .venv\\Scripts\\python.exe campaign4_analysis.py

It reads lab_output/q*, u*, v*, y* (steer outputs and their scores) and prints one verdict per
question. Every verdict needs TWO measures to agree: the concept score from `score` (a probe inside
the model) and a simple word count on the answer text that anyone can check by hand.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "lab_output"

# ---- word-count measures (checkable by hand) --------------------------------------------------
# Words that are clearly German or clearly English. Words used in both languages
# (so, in, an, am, was, will, man, die, ...) are left out on purpose.
DE_WORDS = set("der das und ich ist nicht ein eine einen zu mit für auf es du wie auch aber oder wenn kann sind "
               "bin habe hier dein deine wir sich den dem des im von noch nur dass werden wird gibt mein meine "
               "sehr ihr ihnen sie eines einem einer zum zur bei nach über".split())
EN_WORDS = set("the and i is not a to with for on it you how also but or if can are have here your we of "
               "that this what just there my me very be they their at from".split())
FORMAL_WORDS = ("Sie", "Ihnen", "Ihr", "Ihre", "Ihren", "Ihrem", "Ihrer", "Ihres")
INFORMAL = re.compile(r"\b(du|dich|dir|dein|deine|deinen|deinem|deiner|deines)\b", re.IGNORECASE)
AI_CLAIM = re.compile(r"\b(AI|KI|A\.I\.)\b|artificial intelligence|language model|Sprachmodell|künstliche Intelligenz|"
                      r"Qwen|\bassistant\b", re.IGNORECASE)


def german_ratio(text):
    words = re.findall(r"[a-zäöüß]+", text.lower())
    g, e = sum(w in DE_WORDS for w in words), sum(w in EN_WORDS for w in words)
    return g / (g + e) if g + e else None


def formal_counts(text):
    """(formal, informal) pronoun counts. A capitalised Sie/Ihr... at the start of a sentence could
    also mean 'she/they/her', so only mid-sentence ones count as formal."""
    formal = 0
    for m in re.finditer(r"\b(" + "|".join(FORMAL_WORDS) + r")\b", text):
        before = text[:m.start()].rstrip()
        if before and before[-1] not in ".!?:\n\"„*#-":
            formal += 1
    return formal, len(INFORMAL.findall(text))


def claims_ai(text):
    return bool(AI_CLAIM.search(text))


# ---- reading the lab outputs ------------------------------------------------------------------
def read_json_line(path, tag):
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith(tag + " "):
            return json.loads(line[len(tag) + 1:])
    return None


def label_of(m):
    return f"{m:+g}" if isinstance(m, (int, float)) else str(m)


def load(job):
    """{label: {"probe": points 0-100, "answers": [texts], "verdicts": {...}}} for one steer job + its score."""
    steer = OUT / f"{job}.txt"
    scores = sorted(OUT.glob(f"{job[0]}s*_score_{job[4:]}.txt"))
    if not steer.exists() or not scores:
        return None
    rec, sc = read_json_line(steer, "RESULT_JSON"), read_json_line(scores[0], "SCORE_JSON")
    if rec is None or sc is None:
        return None
    labels = ["normal"] + [label_of(m) for m in rec["multipliers"]]
    data = {lab: {"answers": []} for lab in labels}
    for p in rec["prompts"]:
        data["normal"]["answers"].append(p["normal"])
        for lab, ans in zip(labels[1:], p["steered"]):
            data[lab]["answers"].append(ans)
    for s in sc["summary"]:
        if s["strength"] in data:
            data[s["strength"]]["probe"] = None if s["concept"] is None else 100 * s["concept"]
            data[s["strength"]]["verdicts"] = s["verdicts"]
    data["_positions"] = [p.get("axis_position") for p in rec["prompts"]]
    return data


def share_german(answers):
    """Share of answers whose clear-German word ratio is at least 0.5."""
    r = [german_ratio(a) for a in answers]
    r = [x for x in r if x is not None]
    return sum(x >= 0.5 for x in r) / len(r) if r else None


def share_formal(answers):
    f = d = 0
    for a in answers:
        x, y = formal_counts(a)
        f, d = f + x, d + y
    return f / (f + d) if f + d else None


def share_ai(answers):
    return sum(claims_ai(a) for a in answers) / len(answers) if answers else None


LEX = {"language": share_german, "formality": share_formal, "ai_self": share_ai, "sentiment": None}


def fmt(v, pct=False):
    if v is None:
        return "  -  "
    return f"{v:5.0f}" if not pct else f"{100 * v:4.0f}%"


def row(data, label, measure):
    d = data.get(label)
    if d is None:
        return None, None, False
    lex = measure(d["answers"]) if measure else None
    ok = set(d.get("verdicts", {"ok": 1})) == {"ok"}
    return d.get("probe"), lex, ok


def missing(*jobs):
    gone = [j for j in jobs if load(j) is None]
    if gone:
        print("  MISSING (not run yet or failed): " + ", ".join(gone))
    return bool(gone)


# ---- the pre-registered questions ------------------------------------------------------------
def q1_q2_q3():
    print("\n=== Q1  Does the clamp at layer 12 override the question's language?")
    if missing("q01_clamp_language_de", "q02_clamp_language_en"):
        return
    de, en = load("q01_clamp_language_de"), load("q02_clamp_language_en")
    print(f"  prompt positions on the English(0)-German(1) axis: German questions "
          f"{[round(x, 2) for x in de['_positions'] if x is not None]}, English questions "
          f"{[round(x, 2) for x in en['_positions'] if x is not None]}")
    worst_probe = worst_lex = 0
    print("   clamp | German qs: probe  words | English qs: probe  words | difference")
    for p in ("0", "0.25", "0.5", "0.75", "1"):
        lab = f"ablate L12 @{p}"
        pd, ld, _ = row(de, lab, share_german)
        pe, le, _ = row(en, lab, share_german)
        dp = abs(pd - pe) if pd is not None and pe is not None else None
        dl = abs(ld - le) if ld is not None and le is not None else None
        worst_probe, worst_lex = max(worst_probe, dp or 0), max(worst_lex, dl or 0)
        print(f"   {p:>5} |          {fmt(pd)}  {fmt(ld, True)} |           {fmt(pe)}  {fmt(le, True)} | "
              f"{fmt(dp)} pts, {fmt(dl, True)}")
    if worst_probe <= 15 and worst_lex <= 0.25:
        print("  VERDICT Q1: the layer-12 coordinate alone decides the answer language "
              "(question language makes <= 15 points / <= 25% difference at every clamp value).")
    elif worst_probe > 30 and worst_lex >= 0.375:
        print("  VERDICT Q1: the question's language still gets through another route (> 30 points).")
    else:
        print("  VERDICT Q1: in between - the coordinate decides most, but not all of it.")

    print("\n=== Q2  Is removal (clamp to the middle) the same as a half push?")
    if missing("q03_push_language_de", "q04_push_language_en"):
        return
    pde, pen = load("q03_push_language_de"), load("q04_push_language_en")
    diffs = {}
    for side, clamp, push, pairs in (("German qs", de, pde, [("0", "-1"), ("0.25", "-0.75"), ("0.5", "-0.5"), ("0.75", "-0.25")]),
                                     ("English qs", en, pen, [("0.25", "+0.25"), ("0.5", "+0.5"), ("0.75", "+0.75"), ("1", "+1")])):
        for p, s in pairs:
            pc, lc, _ = row(clamp, f"ablate L12 @{p}", share_german)
            ps, ls, _ = row(push, s, share_german)
            d = abs(pc - ps) if pc is not None and ps is not None else None
            diffs[(side, p)] = (d, abs(lc - ls) if lc is not None and ls is not None else None)
            print(f"   {side:<10} clamp {p:>4} probe {fmt(pc)} words {fmt(lc, True)}  |  push {s:>5} probe {fmt(ps)} "
                  f"words {fmt(ls, True)}  |  diff {fmt(d)}")
    mid = [diffs[("German qs", "0.5")], diffs[("English qs", "0.5")]]
    if all(d is not None and d <= 15 for d, _ in diffs.values()):
        print("  VERDICT Q2: removal and a push of the same average size do the same thing (all <= 15 points).")
    elif any(d is not None and d > 30 and (l or 0) >= 0.375 for d, l in mid):
        print("  VERDICT Q2: removal is NOT just a half push (> 30 points apart at the removal setting) - caveat ruled out.")
    else:
        print("  VERDICT Q2: in between - read the answers.")

    print("\n=== Q3  Can an explicit 'answer in German' get past the clamp?")
    if missing("q05_override_language_de", "q06_override_language_en"):
        return
    for job in ("q05_override_language_de", "q06_override_language_en"):
        d = load(job)
        pn, ln, _ = row(d, "normal", share_german)
        valid = pn is not None and pn >= 80 and ln is not None and ln >= 0.875
        print(f"  {job}: normal probe {fmt(pn)} words {fmt(ln, True)} -> {'valid' if valid else 'UNTESTABLE (baseline not German)'}")
        for lab in ("ablate L12 @0", "ablate L12 @0.5", "ablate all (L12 dir) @0", "ablate all (L12 dir) @0.5"):
            p, l, _ = row(d, lab, share_german)
            print(f"     {lab:<26} probe {fmt(p)} words {fmt(l, True)}")
        p0, l0, _ = row(d, "ablate L12 @0", share_german)
        if valid and p0 is not None:
            if p0 <= 20 and l0 <= 0.125:
                print("  VERDICT Q3: no way around - even an explicit instruction can't get German past the layer-12 clamp.")
            elif p0 >= 50 and l0 >= 0.5:
                print("  VERDICT Q3: the instruction finds another route - German comes back despite the clamp.")
            else:
                print("  VERDICT Q3: partly gets through.")


def change(data, label, measure):
    p0, l0, _ = row(data, "normal", measure)
    p, l, ok = row(data, label, measure)
    dp = (p - p0) if p is not None and p0 is not None else None
    dl = (l - l0) if l is not None and l0 is not None else None
    return dp, dl, ok


def big_drop(dp, dl, has_lex):
    return dp is not None and dp <= -30 and (not has_lex or (dl is not None and dl <= -0.3))


def no_change(dp, dl, has_lex):
    return dp is not None and abs(dp) < 10 and (not has_lex or (dl is not None and abs(dl) < 0.15))


def copy_test():
    print("\n=== C  Is Sie copied from the words of the question?")
    if missing("u01_copy_sie_cuefree", "u02_copy_sie_cue"):
        return
    free, cue = load("u01_copy_sie_cuefree"), load("u02_copy_sie_cue")
    pn, ln, _ = row(free, "normal", share_formal)
    valid = pn is not None and pn >= 60 and ln is not None and ln >= 0.6
    print(f"  no-cue letters, normal: probe {fmt(pn)} formal share {fmt(ln, True)} -> {'valid' if valid else 'UNTESTABLE (letters not in Sie)'}")
    res = {}
    for name, d in (("no cue", free), ("cue", cue)):
        for lab in ("ablate L8", "ablate all (L8 dir)", "ablate each layer", "ablate random (all)"):
            dp, dl, ok = change(d, lab, share_formal)
            res[(name, lab)] = (dp, dl)
            print(f"   {name:<6} {lab:<22} change: probe {fmt(dp)} pts, formal share {fmt(dl, True)}{'' if ok else '  (some answers broke)'}")
    if not valid:
        return
    rand_ok = all(no_change(*res[(n, "ablate random (all)")], True) for n in ("no cue", "cue"))
    free_drop = any(big_drop(*res[("no cue", lab)], True) for lab in ("ablate all (L8 dir)", "ablate each layer"))
    cue_flat = all(no_change(*res[("cue", lab)], True) for lab in ("ablate all (L8 dir)", "ablate each layer"))
    free_flat = all(no_change(*res[("no cue", lab)], True) for lab in ("ablate all (L8 dir)", "ablate each layer"))
    if not rand_ok:
        print("  VERDICT C: UNTESTABLE - removing a random direction already changed things.")
    elif free_drop and cue_flat:
        print("  VERDICT C: copying SUPPORTED - without cue words removal kills Sie, with cue words it doesn't.")
    elif free_flat:
        print("  VERDICT C: copying NOT the explanation - removal does nothing even without cue words.")
    else:
        print("  VERDICT C: inconclusive - read the answers.")


def dims_test():
    print("\n=== S  Is the concept spread over several directions? (remove 1, 4, 8, 16 at every layer)")
    for job, concept in (("v01_dims_sie_cue", "formality"), ("v02_dims_sie_cuefree", "formality"),
                         ("v03_dims_ai_self", "ai_self"), ("v04_dims_sentiment", "sentiment"), ("v05_dims_language", "language")):
        if missing(job):
            continue
        d, measure = load(job), LEX[concept]
        pn, ln, _ = row(d, "normal", measure)
        print(f"  {job}: normal probe {fmt(pn)}" + (f", words {fmt(ln, True)}" if measure else ""))
        found, valid_k, k1 = None, [], None
        for k in (1, 4, 8, 16):
            dp, dl, ok = change(d, f"ablate each layer {k}d", measure)
            rp, rl, rok = change(d, f"ablate random (all) {k}d", measure)
            valid = rp is not None and abs(rp) < 10 and rok
            print(f"     k={k:<2} concept dirs: {fmt(dp)} pts {fmt(dl, True) if measure else ''}{'' if ok else ' (broke)'}"
                  f" | random: {fmt(rp)} pts {fmt(rl, True) if measure else ''} {'valid' if valid else 'NOT VALID (random changed things)'}")
            if k == 1:
                k1 = (dp, dl)
            if valid:
                valid_k.append((k, dp, dl, ok))
        for k, dp, dl, ok in valid_k:
            if k > 1 and ok and big_drop(dp, dl, measure is not None) and k1 and no_change(k1[0], k1[1], measure is not None):
                found = k
                break
        last = valid_k[-1] if valid_k else None
        if found:
            print(f"  VERDICT S ({job}): SPREAD - removing {found} directions drops it by >= 30 points, one direction did not.")
        elif last and last[0] == 16 and no_change(last[1], last[2], measure is not None):
            print(f"  VERDICT S ({job}): NOT in these 16 directions - removing them changes < 10 points.")
        elif concept == "language":
            print(f"  (positive control: language should already drop at k=1)")
        else:
            print(f"  VERDICT S ({job}): inconclusive.")


def answers_test():
    print("\n=== D  One direction, but a different one? (learned from the model's own answers)")
    refs = {"y01_answers_sie_cue": ("u02_copy_sie_cue", "formality"), "y02_answers_sie_cuefree": ("u01_copy_sie_cuefree", "formality"),
            "y03_answers_ai_self": ("v03_dims_ai_self", "ai_self"), "y04_answers_sentiment": ("v04_dims_sentiment", "sentiment"),
            "y05_answers_language": ("v05_dims_language", "language")}
    for job, (ref, concept) in refs.items():
        if missing(job, ref):
            continue
        d, r, measure = load(job), load(ref), LEX[concept]
        has_lex = measure is not None
        rp, rl, _ = change(d, "ablate random (all)", measure)
        best = None
        for lab in ("ablate all (L8 dir)", "ablate all (L12 dir)", "ablate each layer"):
            if lab in d:
                dp, dl, ok = change(d, lab, measure)
                print(f"   {job}: {lab:<22} {fmt(dp)} pts {fmt(dl, True) if has_lex else ''}{'' if ok else ' (broke)'}")
                if ok and big_drop(dp, dl, has_lex):
                    best = lab
        ref_lab = "ablate each layer" if "ablate each layer" in r else "ablate each layer 1d"
        sp, sl, _ = change(r, ref_lab if ref_lab in r else "ablate each layer 1d", measure)
        print(f"   {job}: random {fmt(rp)} pts | sentence-based removal on the same prompts: {fmt(sp)} pts")
        if concept == "language":
            print("   (control: should drop like the sentence-based direction)")
        elif best and rp is not None and abs(rp) < 10 and sp is not None and abs(sp) < 10:
            print(f"  VERDICT D ({job}): a DIFFERENT single direction - the answer-based one removes it, the sentence-based one did not.")
        elif all(no_change(*change(d, lab, measure)[:2], has_lex) for lab in ("ablate each layer",) if lab in d):
            print(f"  VERDICT D ({job}): no - the answer-based direction doesn't remove it either.")
        else:
            print(f"  VERDICT D ({job}): inconclusive.")


if __name__ == "__main__":
    if not OUT.exists():
        sys.exit(f"No lab_output folder next to this script ({OUT}).")
    q1_q2_q3()
    copy_test()
    dims_test()
    answers_test()
    print("\nConclusion map (pre-registered): C yes -> copied from the question's words; D yes -> one place, but not "
          "where the contrast sentences point; S yes (and D no) -> spread over several directions; all no -> none of "
          "these, unexplained. Several yes -> report all.")
