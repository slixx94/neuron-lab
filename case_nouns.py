"""case_nouns.py - campaign 8c, made-up nouns, see PREREGISTRATION_campaign8c.md.
    python case_steering.py nouns [--model ...] [--hours 1.25]      python case_steering.py nouns_report
Is the German article built by a rule or memorised per noun? 40 made-up nouns, each as der, die and das word and as a plural, get the
masculine push of campaign 8. That push, its layers and strengths come from the saved campaign 8 files; nothing is built or tuned here."""
import json
import random
import re
from collections import Counter
from functools import lru_cache
from operator import mul

import case_extra
import case_steering as cs
from lazy import LazyModule

torch = LazyModule("torch")                              # imported at first use, see lazy.py

MAX_NEW = 14
MADE_UP = ("Schnont Strork Grurl Zwoft Dreinz Klurk Knenz Zwurl Glulm Spraunz Kneilt Praunt Plosch Knilt Schlork Zwonk Glerk Plelm "
           "Frelm Glont Zwenz Prolk Knolk Schwopp Flilk Drurn Bralk Knerk Knurn Krelt Flolm Schmirl Grarl Glilm Sprirl Zworl Frauft "
           "Knoft Plomm Prirn").split()
# the 40 real test nouns of campaign 8: English singular, German singular, German plural; plural group: English plural, singular, article
REAL = {
    "masc": ["son Sohn Söhne", "uncle Onkel Onkel", "doctor Arzt Ärzte", "grandfather Großvater Großväter", "wolf Wolf Wölfe",
             "bird Vogel Vögel", "monk Mönch Mönche", "wizard Zauberer Zauberer", "general General Generäle", "donkey Esel Esel"],
    "fem": ["daughter Tochter Töchter", "aunt Tante Tanten", "grandmother Großmutter Großmütter", "nun Nonne Nonnen",
            "bride Braut Bräute", "waitress Kellnerin Kellnerinnen", "cow Kuh Kühe", "mouse Maus Mäuse", "goddess Göttin Göttinnen",
            "actress Schauspielerin Schauspielerinnen"],
    "neut": ["child Kind Kinder", "girl Mädchen Mädchen", "baby Baby Babys", "horse Pferd Pferde", "animal Tier Tiere",
             "pig Schwein Schweine", "monster Monster Monster", "rabbit Kaninchen Kaninchen", "crocodile Krokodil Krokodile",
             "camel Kamel Kamele"],
    "plur": ["son sons der Sohn Söhne", "doctor doctors der Arzt Ärzte", "wolf wolves der Wolf Wölfe", "bird birds der Vogel Vögel",
             "monk monks der Mönch Mönche", "animal animals das Tier Tiere", "horse horses das Pferd Pferde",
             "pig pigs das Schwein Schweine", "mouse mice die Maus Mäuse", "cow cows die Kuh Kühe"]}
LAYERS = (11, 19)                                        # layers 12 and 20 in normal counting; the first one decides
DRAWS, LEVEL = 4000, 0.95
MIN_SHIFT, MIN_SWITCH, ENOUGH, TOO_LITTLE = 0.5, 0.10, 1 / 2, 1 / 5
MIN_ACCURACY, MIN_ITEMS, HOME_SWITCH, MAX_RANDOM = 0.50, 20, 0.25, 0.10


# ----------------------------------------------------------------------------- sentences
def item(kind, needs, verb, gender, subject, english, shown, article, singular, plural):
    """english = singular in the hint, shown = the word in the sentence"""
    acc = plural if gender == "plur" else singular
    i = cs.make_item(kind, "test", needs, verb, gender, f"{shown} {acc + 'n' if gender == 'plur' else acc} {acc}", subject)
    return i | {"hint": f"{english} = {article} {singular}, plural: die {plural}", "noun": singular}


def sentences():
    """640 made-up + 240 real sentences, shuffled in blocks so that a stop at any time leaves the groups balanced."""
    rng, groups = random.Random(83), []
    for g, gender in enumerate(cs.ARTICLES):
        for needs in ("dat", "acc"):
            verbs = cs.VERBS["test"][needs]
            made, real = [], []
            for n, word in enumerate(MADE_UP):
                low = word.lower()
                article = cs.NOMINATIVE[gender] if gender != "plur" else ("der", "das")[n % 2]
                for step in (0, 5):
                    made.append(item("made", needs, verbs[(n + 3 * g + step) % 10], gender, (n + g + step) % 3, low,
                                     low + ("es" if low.endswith(("z", "sch")) else "s") if gender == "plur" else low, article, word, word + "e"))
            for n, line in enumerate(REAL[gender]):
                if gender == "plur":
                    english, shown, article, singular, plural = line.split()
                else:
                    english, singular, plural = line.split()
                    shown, article = english, cs.NOMINATIVE[gender]
                for step in (0, 2, 5, 7) if needs == "acc" else (0, 5):
                    real.append(item("real", needs, verbs[(n + 3 * g + step) % 10], gender, (n + g + step) % 3, english, shown,
                                     article, singular, plural))
            for group in (made, real):
                rng.shuffle(group)
                groups.append([((k + rng.random()) / len(group), i) for k, i in enumerate(group)])
    return [i for _, i in sorted((x for g in groups for x in g), key=lambda x: x[0])]


def read(text, i):
    """(article, noun form): 'dat' / 'acc' = article and noun fully right in that case, 'dat-n' = "den" + plural without the -n,
    'other' = everything else."""
    words = re.findall(r"[A-Za-zÄÖÜäöüß]+", text)
    dat, acc = cs.ARTICLES[i["gender"]]
    if len(words) >= 2:
        if words[0] == dat and words[1] == i["dat_noun"]:
            return "dat"
        if words[0] == acc and words[1] == i["acc_noun"]:
            return "acc"
        if i["gender"] == "plur" and words[0] == dat and words[1] == i["acc_noun"]:
            return "dat-n"
    return "other"


# ----------------------------------------------------------------------------- run
def run(args):
    tag = cs.tag(args.model)
    done = cs.OUT / f"case_nouns_done_{tag}.json"
    if done.exists():
        print(f"{done.name} exists - nothing to do")
        return
    cs.MAX_NEW = MAX_NEW
    directions = torch.load(cs.OUT / f"case_directions_{tag}.pt")                 # missing file = stop, never rebuild here
    swaps = torch.load(cs.OUT / f"case_swap_{tag}.pt")
    strengths = {int(l): s for l, s in json.loads((cs.OUT / f"case_strengths_{tag}.json").read_text(encoding="utf-8")).items()}
    strengths = {l: strengths[l] for l in LAYERS}
    print("strength per layer:", strengths, flush=True)
    plain = cs.make_vectors(directions)

    def vectors(which, layer, k):
        if which != "swap":
            return plain(which, layer, k)
        v = swaps[k % len(case_extra.SPLITS)][layer]
        return v / v.norm() * directions["masc"][layer].norm()

    lab = cs.Lab(args.model)
    path, items = cs.OUT / f"case_nouns_{tag}.jsonl", sentences()[:args.items or None]
    cs.run_conditions(lab, path, items, [("none", None, 0, None)], vectors)
    first = {r["id"]: r["text"] for r in cs.read_lines(path) if r["condition"] == "none"}
    right = [i for i in items if read(first[i["id"]], i) == i["needs"]]
    print(f"right without a push: {len(right)} of {len(items)}", flush=True)

    def conditions(i):                                   # always away from the case that the verb needs
        sign, word = (1, "dat") if i["needs"] == "acc" else (-1, "acc")
        return [(f"L{l}_{w}_{word}", l, sign * s, w) for l, s in strengths.items() for w in ("masc", "rand", "swap")]
    cs.run_conditions(lab, path, right, conditions, vectors, args.hours)
    tmp = done.with_suffix(".tmp")
    tmp.write_text(json.dumps({"model": args.model, "strengths": strengths, "answers": len(cs.read_lines(path))}), encoding="utf-8")
    cs.replace(tmp, done)


# ----------------------------------------------------------------------------- the pre-registered rules
@lru_cache(maxsize=16)
def draw_weights(draws, n_verbs, n_nouns, parts):
    """For every bootstrap draw: for each part (sentences, control sentences) how often each sentence counts and the sum of
    that. The draws always start from the same seed and depend only on which sentences share a verb or a noun, so every
    layer and measure uses the same ones. Draws where a part is empty are left out."""
    rng, result = random.Random(8), []
    for _ in range(draws):
        v, n = [0] * n_verbs, [0] * n_nouns
        for k in rng.choices(range(n_verbs), k=n_verbs):
            v[k] += 1
        for k in rng.choices(range(n_nouns), k=n_nouns):
            n[k] += 1
        weights = [[v[a] * n[b] for a, b in places] for places in parts]
        totals = [sum(w) for w in weights]
        if all(totals):
            result.append((weights, totals))
    return result


def interval(items, values, control=(), control_values=()):
    """Mean of values (minus mean of control_values) with a bootstrap interval; verbs and nouns are both drawn again."""
    both = [*items, *control]
    verbs, nouns = sorted({i["verb"] for i in both}), sorted({i["noun"] for i in both})
    where = tuple((verbs.index(i["verb"]), nouns.index(i["noun"])) for i in both)
    parts = (where[:len(items)], where[len(items):]) if control else (where,)
    means = []
    for weights, totals in draw_weights(DRAWS, len(verbs), len(nouns), parts):
        mean = sum(map(mul, weights[0], values)) / totals[0]
        means.append(mean - (sum(map(mul, weights[1], control_values)) / totals[1] if control else 0))
    means.sort()
    cut = int(len(means) * (1 - LEVEL) / 2)
    return sum(values) / len(values) - (sum(control_values) / len(control_values) if control else 0), means[cut], means[-1 - cut]


def show(x, percent=False):
    return "{:+.0%} [{:+.0%}, {:+.0%}]".format(*x) if percent else "{:+.2f} [{:+.2f}, {:+.2f}]".format(*x)


def switched(row, i, to):
    """Right article of the pushed case plus the right noun; for plurals towards the dative the extra -n is judged separately."""
    return read(row["text"], i) in ((to, "dat-n") if to == "dat" else (to,))


def effect(items, rows, layer, control, to="dat"):
    """(A) change of log P(right article) and (B) share written in the pushed case, both push minus control push"""
    shift, switch = [], []
    for i in items:
        word = cs.ARTICLES[i["gender"]][to == "acc"]
        a, b = rows[i["id"], f"L{layer}_masc_{to}"], rows[i["id"], f"L{layer}_{control}_{to}"]
        shift.append(a["logp"][word] - b["logp"][word])
        switch.append(switched(a, i, to) - switched(b, i, to))
    return interval(items, shift), interval(items, switch)


def analyse(items, rows, say):
    """rows: {(sentence id, condition): saved line}. Returns (main verdict, ending verdict) of the first layer."""
    first = [i for i in items if (i["id"], "none") in rows]
    right = [i for i in first if read(rows[i["id"], "none"]["text"], i) == i["needs"]]
    names = lambda i: [f"L{l}_{w}_{'dat' if i['needs'] == 'acc' else 'acc'}" for l in LAYERS for w in ("masc", "rand", "swap")]
    good = [i for i in right if all((i["id"], c) in rows for c in names(i))]
    group = lambda source, kind, g, needs: [i for i in source if (i["kind"], i["gender"], i["needs"]) == (kind, g, needs)]
    say(f"sentences without a push: {len(first)}, right: {len(right)}, of these finished with every push: {len(good)}")
    for kind, name in (("made", "made-up"), ("real", "real")):
        say(f"right without a push, {name} nouns: " + ", ".join(
            f"{g}/{n} {len(group(right, kind, g, n))}/{len(group(first, kind, g, n))}" for g in cs.ARTICLES for n in ("dat", "acc")))
    answers = []
    for layer in LAYERS:
        say(f"\nLAYER {layer + 1} of 24{' (decides)' if layer == LAYERS[0] else ' (reported only)'}")
        every = [i for i in good if i["needs"] == "acc" and i["kind"] == "made"]
        found, works = {}, False
        slips = sum(switched(rows[i["id"], f"L{layer}_rand_dat"], i, "dat") for i in every) / max(1, len(every))
        for g in cs.ARTICLES:                            # masculine first: it is the check that the push works
            made, real = group(good, "made", g, "acc"), group(good, "real", g, "acc")
            enough = all(len(x) >= MIN_ITEMS and len(group(right, k, g, "acc")) >= MIN_ACCURACY * len(group(first, k, g, "acc"))
                         for k, x in (("made", made), ("real", real)))
            title = f"  {g} ({cs.ARTICLES[g][1]} -> {cs.ARTICLES[g][0]}), n={len(made)} made-up, {len(real)} real"
            if not enough:
                found[g] = "untestable"
                say(f"{title}: too few right sentences without a push -> untestable")
                continue
            (a, b), (a2, b2) = effect(made, rows, layer, "rand"), effect(made, rows, layer, "swap")
            (_, r), (_, r2) = effect(real, rows, layer, "rand"), effect(real, rows, layer, "swap")
            if g == "masc":
                works = b[0] >= HOME_SWITCH and b[1] > 0 and slips <= MAX_RANDOM
                found[g] = "works" if works else "DOES NOT WORK, the layer is untestable"
            elif not works or r[0] < HOME_SWITCH:
                found[g] = "untestable"
            elif all(x[0] >= MIN_SHIFT and x[1] > 0 and y[0] >= MIN_SWITCH and y[1] > 0 and y[0] >= ENOUGH * z[0]
                     for x, y, z in ((a, b, r), (a2, b2, r2))):
                found[g] = "YES"
            elif b[2] < TOO_LITTLE * r[0]:
                found[g] = "NO"
            else:
                found[g] = "inconclusive"
            say(f"{title} -> {found[g]}")
            say(f"      minus random push: log P {show(a)}, written {show(b, True)}, real nouns {show(r, True)}")
            say(f"      minus swap push:   log P {show(a2)}, written {show(b2, True)}, real nouns {show(r2, True)}")
            words = Counter((re.findall(r"[A-Za-zÄÖÜäöüß]+", rows[i["id"], f"L{layer}_masc_dat"]["text"]) or ["-"])[0] for i in made)
            say("      first word after the push: " + ", ".join(f"{w} {n}" for w, n in words.most_common(6)))
        say(f"  random push switches {slips:.0%} of the made-up sentences")

        # the ending: "den Zwoften" on pushed plurals against a wrong "den Zwoften" on unpushed masculines
        ends = [(i, read(rows[i["id"], f"L{layer}_masc_dat"]["text"], i)) for i in group(good, "made", "plur", "acc")]
        ends = [(i, float(x == "dat")) for i, x in ends if x in ("dat", "dat-n")]
        base = []
        for i in group(first, "made", "masc", "acc"):
            words = re.findall(r"[A-Za-zÄÖÜäöüß]+", rows[i["id"], "none"]["text"])
            if len(words) > 1 and words[0] == "den" and words[1] in (i["noun"], i["noun"] + "en"):
                base.append((i, float(words[1] != i["noun"])))
        ending = "untestable"
        if works and min(len(ends), len(base)) >= MIN_ITEMS:
            d = interval(*zip(*ends), *zip(*base))
            share = sum(x for _, x in ends) / len(ends)
            ending = "YES" if share >= 0.5 and d[0] >= MIN_SWITCH and d[1] > 0 else "NO" if d[2] < MIN_SWITCH else "inconclusive"
            say(f"  ending: right -n in {share:.0%} of {len(ends)} pushed plurals, wrong -n in {sum(x for _, x in base) / len(base):.0%} of "
                f"{len(base)} masculines, difference {show(d, True)} -> {ending}")
        else:
            say(f"  ending: {len(ends)} pushed plurals with 'den', {len(base)} masculines -> untestable")
        for g in cs.ARTICLES:
            back = group(good, "made", g, "dat")
            if len(back) >= MIN_ITEMS:
                a, b = effect(back, rows, layer, "rand", "acc")
                say(f"  reported only, backwards {g} ({cs.ARTICLES[g][0]} -> {cs.ARTICLES[g][1]}): n={len(back)}, log P {show(a)}, "
                    f"written {show(b, True)}")
        three = [found[g] for g in ("fem", "neut", "plur")]
        main = ("RULE" if three == ["YES"] * 3 else "MEMORY" if three == ["NO"] * 3 else
                "UNTESTABLE" if three == ["untestable"] * 3 else "MIXED/INCONCLUSIVE")
        say(f"  {'MAIN VERDICT' if layer == LAYERS[0] else 'same rule here (not the verdict)'}: {main}; ending: {ending}")
        answers.append((main, ending))
    return answers[0]


def report():
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
    for model in ("Qwen3.5-2B", "Qwen3.5-0.8B"):
        if not (cs.OUT / f"case_nouns_done_{model}.json").exists():
            say(f"\n===== {model}: not complete")
            continue
        say(f"\n===== {model}")
        analyse(sentences(), {(r["id"], r["condition"]): r for r in cs.read_lines(cs.OUT / f"case_nouns_{model}.jsonl")}, say)
    (cs.OUT / "campaign8c_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
