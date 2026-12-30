"""campaign9_analysis.py - applies the rules of PREREGISTRATION_campaign9.md. Run by  python case_steering.py use_report"""
from functools import lru_cache

import case_steering as cs
import case_use as cu
from lazy import LazyModule

torch = LazyModule("torch")                    # imported at first use, see lazy.py

OUT = cs.OUT
DRAWS, LEVEL = 4000, 0.9875                    # 98.75 % intervals: 95 % divided over the four layers
HALF, QUARTER = 0.50, 0.25
MIN_PAIRS, MIN_SHARE = 40, 0.50                # pairs that are right without a swap
FULL_FLIPS, FULL_INTACT, MAX_CONTROL = 0.50, 0.80, 0.25
KINDS = {"verb": "verb pairs", "place": "auf/in pairs"}
NAMES = {"home": "only the case position", "rest": "everything except it", "away": "case position of the other kind",
         "push": "push along the other kind's direction"}


@lru_cache(maxsize=4)
def draw_weights(draws, *columns):
    """[draw, row]: how often each row counts in each bootstrap draw. Depends only on the verb groups and nouns of the rows."""
    gen = torch.Generator().manual_seed(9)
    weights = 1
    for column in columns:
        names = sorted(set(column))
        drawn = torch.randint(len(names), (draws, len(names)), generator=gen)
        counts = torch.zeros(draws, len(names)).scatter_add_(1, drawn, torch.ones(draws, len(names)))
        weights = weights * counts[:, [names.index(x) for x in column]]
    return weights


def intervals(rows):
    """rows: (group, noun, a, b, c). Mean of a, and sum of b / sum of c, each with a bootstrap interval. Verb groups and nouns are
    both drawn again, because sentences share them."""
    weights = draw_weights(DRAWS, tuple(r[0] for r in rows), tuple(r[1] for r in rows))
    a, b, c = torch.tensor([r[2:] for r in rows]).T
    keep = (weights.sum(1) > 0) & (weights @ c > 0)
    weights = weights[keep]
    first, second = (weights @ a / weights.sum(1)).tolist(), (weights @ b / (weights @ c)).tolist()
    out = []
    for values, point in ((first, sum(r[2] for r in rows) / len(rows)), (second, sum(r[3] for r in rows) / sum(r[4] for r in rows))):
        values.sort()
        cut = int(len(values) * (1 - LEVEL) / 2)
        out.append((point, values[cut], values[-1 - cut]))
    return out


def verdict(flips, gap):
    if all(x[0] >= HALF and x[1] > QUARTER for x in (flips, gap)):
        return "YES"
    if all(x[2] < QUARTER for x in (flips, gap)):
        return "NO"
    return "PARTLY" if all(x[1] > 0 for x in (flips, gap)) else "inconclusive"


def show(x):
    return "{:.0%} [{:.0%}, {:.0%}]".format(*x)


def odds(x, row):
    """log P(dative article) - log P(accusative article)"""
    dat, acc = cs.ARTICLES[x["gender"]]
    return row["logp"][dat] - row["logp"][acc]


def analyse(pairs, rows, say):
    names = ["none"] + [f"L{l}_{w}" for l in cu.LAYERS for w in cu.SWAPS]
    seen = [p for p in pairs if all((x["id"], "none") in rows for x in p)]
    right = [p for p in seen if all(rows[x["id"], "none"]["case"] == x["needs"] for x in p)]
    good = [p for p in right if all((x["id"], n) in rows for x in p for n in names)]
    say(f"pairs seen: {len(seen)}, both right without a swap: {len(right)}, finished: {len(good)}")
    found = {}
    for kind, title in KINDS.items():
        mine, total = [p for p in good if p[0]["kind"] == kind], sum(p[0]["kind"] == kind for p in seen)
        say(f"\n{title.upper()}: {len(mine)} of {total} pairs count; " + ", ".join(
            f"{g} {sum(p[0]['gender'] == g for p in mine)}" for g in cs.ARTICLES))
        enough = len(mine) >= MIN_PAIRS and len(mine) >= MIN_SHARE * total
        if not enough:
            say("  untestable: too few pairs")
        for layer in cu.LAYERS:
            result = found[kind, layer] = dict.fromkeys(NAMES, "untestable")
            if not enough:
                continue

            def table(which, side=None, control="mix"):
                lines = []
                for p in mine:
                    for x, partner in (p, p[::-1]):
                        if side and x["needs"] != side:
                            continue
                        sign = 1 if partner["needs"] == "dat" else -1
                        plain, row = rows[x["id"], "none"], rows[x["id"], f"L{layer}_{which}"]
                        flips, moved = row["case"] == partner["needs"], odds(x, row) - odds(x, plain)
                        if control:
                            c = rows[x["id"], f"L{layer}_{control}"]
                            flips, moved = flips - (c["case"] == partner["needs"]), odds(x, row) - odds(x, c)
                        natural = odds(partner, rows[partner["id"], "none"]) - odds(x, plain)
                        lines.append((x["group"], x["noun"], float(flips), sign * moved, sign * natural))
                return lines

            def share(which, **more):                        # only the share of flips, without its interval
                lines = table(which, **more)
                return sum(r[2] for r in lines) / len(lines)
            full, mix = intervals(table("full", control=None)), share("mix", control=None)
            whole = [rows[x["id"], f"L{layer}_full"]["case"] in ("dat", "acc") for p in mine for x in p]
            works = full[0][0] >= FULL_FLIPS and sum(whole) / len(whole) >= FULL_INTACT and mix <= MAX_CONTROL
            say(f"  layer {layer + 1}: whole state swapped: {full[0][0]:.0%} written in the partner's case, {full[1][0]:.0%} of the natural gap, "
                f"intact {sum(whole) / len(whole):.0%}; control {mix:.0%} -> {'testable' if works else 'untestable layer'}")
            for which, text in NAMES.items():
                flips, gap = intervals(table(which))
                if works:
                    result[which] = verdict(flips, gap)
                sides = ", ".join(f"{a} {share(which, side=s):.0%}" for a, s in (("dat->acc", "dat"), ("acc->dat", "acc")))
                say(f"    {text}: written {show(flips)}, natural gap {show(gap)} ({sides}) -> {result[which]}")

    def layers(kind, which, word):
        return [l for l in cu.LAYERS if found[kind, l][which] == word]
    testable = {k: [l for l in cu.LAYERS if found[k, l]["home"] != "untestable"] for k in KINDS}
    numbers = lambda x: ", ".join(str(l + 1) for l in x)
    yes = layers("verb", "home", "YES")
    alone = [l for l in yes if found["verb", l]["rest"] == "NO"]
    if not testable["verb"]:
        one = "UNTESTABLE"
    elif alone:
        one = f"USED, AND NOTHING ELSE AT THIS WORD CARRIES THE CASE (layers {numbers(alone)})"
    elif yes and all(found["verb", l]["rest"] in ("YES", "PARTLY") for l in yes):
        one = f"USED, BUT NOT ALONE (layers {numbers(yes)})"
    elif yes:
        one = f"USED (layers {numbers(yes)}); unclear whether alone"
    elif len(layers("verb", "home", "NO")) == len(testable["verb"]):
        one = "NOT USED at any testable layer"
    else:
        one = "INCONCLUSIVE"
    both = [l for l in cu.LAYERS if l in testable["verb"] and l in testable["place"]]
    kinds = {}
    for l in both:
        pair = [found[k, l]["away"] for k in KINDS]
        word = ("shared" if pair == ["YES", "YES"] else "separate" if pair == ["NO", "NO"]
                else "partly shared" if set(pair) <= {"YES", "PARTLY"} else "unclear")
        kinds.setdefault(word, []).append(l)
    two = "; ".join(f"{w.upper()} at layers {numbers(ls)}" for w, ls in kinds.items()) or "UNTESTABLE"
    say(f"\nVERDICT 1, does the model use the direction? {one}\nVERDICT 2, one case signal for verbs and places? {two}")
    return found, one, two


def report():
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
    for model in ("Qwen3.5-2B", "Qwen3.5-0.8B"):
        rows = {(r["id"], r["condition"]): r for r in cs.read_lines(OUT / f"case_use_{model}.jsonl")}
        if not rows:
            say(f"===== {model}: no data")
            continue
        say(f"\n===== {model}" + ("" if (OUT / f"case_use_done_{model}.json").exists() else " (NOT COMPLETE)"))
        analyse(cu.test_pairs(), rows, say)
    (OUT / "campaign9_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
