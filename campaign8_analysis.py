"""campaign8_analysis.py - applies the rules of PREREGISTRATION_campaign8.md. Run by  python case_steering.py report"""
import json
import random
from functools import lru_cache
from operator import mul
from pathlib import Path

import case_steering as cs

OUT = cs.OUT
DRAWS, LEVEL = 4000, 0.9875                    # 98.75 % intervals: 95 % divided over the four layers
MIN_SHIFT, MIN_SWITCH = 0.5, 0.10
MIN_ACCURACY, MIN_ITEMS, HOME_SWITCH, HOME_INTACT, MAX_RANDOM = 0.80, 20, 0.25, 0.80, 0.10
# name: (what, kind, genders of the test sentences, case the verb needs, push)
TESTS = {"T1": ("masculine push on plurals (die -> den)", "verb", ("plur",), "acc", "masc_dat"),
         "T2": ("plural push on masculines (den -> dem)", "verb", ("masc",), "acc", "plur_dat"),
         "T3": ("masculine push on feminines (die -> der)", "verb", ("fem",), "acc", "masc_dat"),
         "T4": ("masculine push after prepositions, plural + feminine", "prep", ("plur", "fem"), "acc", "masc_dat"),
         "T5": ("backwards: masculine push on plurals (den -> die)", "verb", ("plur",), "dat", "masc_acc")}


@lru_cache(maxsize=8)
def draw_weights(draws, n_verbs, n_nouns, places):
    """For every bootstrap draw: (how often each sentence counts, the sum of that). The draws always start from the same
    seed and depend only on which sentences share a verb or a noun (places), so every layer and measure uses the same ones."""
    rng, result = random.Random(8), []
    for _ in range(draws):
        v, n = [0] * n_verbs, [0] * n_nouns
        for _ in range(n_verbs):
            v[int(rng.random() * n_verbs)] += 1
        for _ in range(n_nouns):
            n[int(rng.random() * n_nouns)] += 1
        w = [v[a] * n[b] for a, b in places]
        total = sum(w)
        if total:
            result.append((w, total))
    return result


def interval(items, values):
    """Mean and bootstrap interval; verbs and nouns are both drawn again, because sentences share them."""
    verbs, nouns = sorted({i["verb"] for i in items}), sorted({i["noun"] for i in items})
    places = tuple((verbs.index(i["verb"]), nouns.index(i["noun"])) for i in items)
    means = [sum(map(mul, w, values)) / total for w, total in draw_weights(DRAWS, len(verbs), len(nouns), places)]
    means.sort()
    cut = int(len(means) * (1 - LEVEL) / 2)
    return sum(values) / len(values), means[cut], means[-1 - cut]


def compare(items, rows, layer, push):
    """The push minus the random push, on sentences that were right without a push:
    change of log P(article of the pushed case), and share of sentences written in the pushed case."""
    case = push[-3:]
    shift, switch = [], []
    for i in items:
        word = cs.ARTICLES[i["gender"]][0 if case == "dat" else 1]
        real, rand = rows[i["id"], f"L{layer}_{push}"], rows[i["id"], f"L{layer}_rand_{case}"]
        shift.append(real["logp"][word] - rand["logp"][word])
        switch.append((real["case"] == case) - (rand["case"] == case))
    return interval(items, shift), interval(items, switch)


def show(x, percent=False):
    return "{:+.0%} [{:+.0%}, {:+.0%}]".format(*x) if percent else "{:+.2f} [{:+.2f}, {:+.2f}]".format(*x)


def verdict(shift, switch):
    if shift[0] >= MIN_SHIFT and shift[1] > 0 and switch[0] >= MIN_SWITCH and switch[1] > 0:
        return "YES"
    if shift[2] < MIN_SHIFT and switch[2] < MIN_SWITCH:
        return "NO"
    return "inconclusive"


def analyse(items, rows, strengths, say):
    """rows: {(sentence id, condition): saved line}. Returns {layer: {test: verdict}} and the overall verdict."""
    conditions = {c for _, c in rows}
    items = [i for i in items if all((i["id"], c) in rows for c in conditions)]        # finished sentences only
    right = {i["id"] for i in items if rows[i["id"], "none"]["case"] == i["needs"]}
    group = lambda kind, genders, needs: [i for i in items if i["kind"] == kind and i["gender"] in genders and i["needs"] == needs]
    say(f"finished sentences: {len(items)}")
    for kind in ("verb", "prep"):
        say(f"right without a push, {kind}: " + ", ".join(
            f"{g}/{n} {sum(i['id'] in right for i in x)}/{len(x)}" for g in cs.ARTICLES for n in ("dat", "acc") for x in [group(kind, (g,), n)]))
    found = {}
    for layer, strength in strengths.items():
        say(f"\nLAYER {layer}, strength {strength}")
        found[layer] = dict.fromkeys(TESTS, "untestable")
        if strength is None:
            say("  no intact strength in the scan: untestable")
            continue
        home = [i for i in group("verb", ("masc",), "acc") if i["id"] in right]
        if len(home) < MIN_ITEMS:
            say("  too few correct masculine sentences: untestable")
            continue
        shift, switch = compare(home, rows, layer, "masc_dat")
        intact = sum(rows[i["id"], f"L{layer}_masc_dat"]["case"] in ("dat", "acc") for i in home) / len(home)
        verb_items = [i for i in items if i["id"] in right]
        noise = sum(rows[i["id"], f"L{layer}_rand_{c}"]["case"] == c for i in verb_items for c in ("dat", "acc") if c != i["needs"]) / len(verb_items)
        works = switch[0] >= HOME_SWITCH and switch[1] > 0 and intact >= HOME_INTACT and noise <= MAX_RANDOM
        say(f"  T0 push at home (den -> dem): log P(dem) {show(shift)}, written {show(switch, True)}, intact {intact:.0%}, "
            f"random push switches {noise:.0%} -> {'works' if works else 'untestable layer'}")
        for name, (what, kind, genders, needs, push) in TESTS.items():
            pool = group(kind, genders, needs)
            good = [i for i in pool if i["id"] in right]
            if len(good) < MIN_ITEMS or len(good) < MIN_ACCURACY * len(pool):
                say(f"  {name} {what}: untestable, only {len(good)}/{len(pool)} right without a push")
                continue
            shift, switch = compare(good, rows, layer, push)
            result = verdict(shift, switch) if works else "untestable"
            found[layer][name] = result
            say(f"  {name} {what}: log P {show(shift)}, written {show(switch, True)}, n={len(good)} -> {result}")
    main = [(v["T1"], v["T2"]) for v in found.values() if "untestable" not in (v["T1"], v["T2"])]
    if not main:
        overall = "UNTESTABLE"
    elif ("YES", "YES") in main:
        overall = "CONFIRMED: at least one layer has a push that changes the case, not just one word"
    elif all(pair == ("NO", "NO") for pair in main):
        overall = f"DEBUNKED at all {len(main)} testable layers: the push does not carry over between word forms"
    else:
        overall = "INCONCLUSIVE"
    say(f"\nMAIN VERDICT: {overall}")
    return found, overall


def report():
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
    for model in ("Qwen3.5-2B", "Qwen3.5-0.8B"):
        choice = OUT / f"case_strengths_{model}.json"
        if not choice.exists():
            say(f"===== {model}: no data")
            continue
        say(f"\n===== {model}" + ("" if (OUT / f"case_done_{model}.json").exists() else " (NOT COMPLETE)"))
        rows = {(r["id"], r["condition"]): r for r in cs.read_lines(OUT / f"case_test_{model}.jsonl")}
        strengths = {int(k): v for k, v in json.loads(choice.read_text(encoding="utf-8")).items()}
        analyse(cs.test_items(), rows, strengths, say)
    (OUT / "campaign8_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
