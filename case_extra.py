"""case_extra.py - campaign 8b, the add-on in PREREGISTRATION_campaign8b.md. Run by  python case_steering.py extra
1. "swap" push: the difference between two mixed groups of train verbs (4 dative + 4 accusative on each side), so it changes
   the verb but not the case. The case push must beat it.
2. The last three layers, where the masculine and the plural push are really different directions."""
import json

import campaign8_analysis as an
import case_steering as cs
from lazy import LazyModule

torch = LazyModule("torch")                              # imported at first use, see lazy.py

LATE = (21, 22, 23)
# which 4 of the 8 dative and which 4 of the 8 accusative train verbs are on the plus side
SPLITS = [((0, 1, 2, 3), (0, 1, 2, 3)), ((0, 1, 2, 3), (4, 5, 6, 7)), ((0, 2, 4, 6), (0, 2, 4, 6)), ((0, 2, 4, 6), (1, 3, 5, 7)),
          ((0, 1, 4, 5), (0, 1, 4, 5)), ((0, 1, 4, 5), (2, 3, 6, 7)), ((0, 3, 5, 6), (0, 3, 5, 6)), ((0, 3, 5, 6), (1, 2, 4, 7))]


def sentences():
    """The verb sentences of T1 and T2: masculine and plural, accusative needed."""
    return [i for i in cs.test_items() if i["kind"] == "verb" and i["needs"] == "acc" and i["gender"] in ("masc", "plur")]


def swap_directions(lab, model_id):
    path = cs.OUT / f"case_swap_{cs.tag(model_id)}.pt"
    if path.exists():
        return torch.load(path)
    items = [i for i in cs.train_items() if i["gender"] == "masc"]          # 16 verbs x 12 nouns, dative verbs first
    states = torch.stack([lab.states(cs.prompt_ids(lab.tok, i)) for i in items])
    verbs = states.view(16, 12, *states.shape[1:]).mean(1)                  # [verb, layer, hidden]
    result = []
    for dat, acc in SPLITS:
        plus = [*dat, *(8 + a for a in acc)]
        result.append(verbs[plus].mean(0) - verbs[[v for v in range(16) if v not in plus]].mean(0))
    result = torch.stack(result)                                            # [split, layer, hidden]
    tmp = path.with_suffix(".tmp")
    torch.save(result, tmp)
    cs.replace(tmp, path)
    return result


def run(args):
    tag = cs.tag(args.model)
    done = cs.OUT / f"case_extra_done_{tag}.json"
    if done.exists():
        print(f"{done.name} exists - nothing to do")
        return
    lab = cs.Lab(args.model)
    directions, swaps = cs.get_directions(lab, args.model), swap_directions(lab, args.model)
    plain = cs.make_vectors(directions)

    def vectors(which, layer, k):
        if which != "swap":
            return plain(which, layer, k)
        v = swaps[k % len(SPLITS)][layer]
        return v / v.norm() * directions["masc"][layer].norm()

    # strengths of the late layers: same rule as in the main run, on the 16 accusative train sentences
    masc = [i for i in cs.train_items() if i["gender"] == "masc"]
    items = [masc[v * 12 + (v * 5 + d) % 12] for v in range(8, 16) for d in (0, 6)]
    scan = cs.OUT / f"case_extra_scan_{tag}.jsonl"
    cs.run_conditions(lab, scan, items, [(f"L{l}_masc_dat_{s:g}", l, s, "masc") for l in LATE for s in args.strengths], vectors)
    late = cs.pick_strengths(cs.read_lines(scan), items, LATE, args.strengths)
    main = {int(l): s for l, s in json.loads((cs.OUT / f"case_strengths_{tag}.json").read_text(encoding="utf-8")).items()}
    print("strengths:", main, late, flush=True)

    conditions = [("none", None, 0, None)]
    conditions += [(f"L{l}_{w}_dat", l, s, w) for l, s in main.items() if s is not None for w in ("swap",)]
    conditions += [(f"L{l}_{w}_dat", l, s, w) for l, s in late.items() if s is not None for w in ("masc", "plur", "rand")]
    path = cs.OUT / f"case_extra_{tag}.jsonl"
    cs.run_conditions(lab, path, sentences()[:args.items or None], conditions, vectors, args.hours)
    tmp = done.with_suffix(".tmp")
    tmp.write_text(json.dumps({"model": args.model, "main": main, "late": late}), encoding="utf-8")
    cs.replace(tmp, done)


def compare(items, rows, layer, push, control):
    """Like campaign8_analysis.compare, with any control push; everything here pushes towards the dative."""
    shift, switch = [], []
    for i in items:
        word = cs.ARTICLES[i["gender"]][0]
        a, b = rows[i["id"], f"L{layer}_{push}_dat"], rows[i["id"], f"L{layer}_{control}_dat"]
        shift.append(a["logp"][word] - b["logp"][word])
        switch.append((a["case"] == "dat") - (b["case"] == "dat"))
    return an.interval(items, shift), an.interval(items, switch)


def report():
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
    for model in ("Qwen3.5-2B", "Qwen3.5-0.8B"):
        done = cs.OUT / f"case_extra_done_{model}.json"
        if not done.exists():
            say(f"===== {model}: add-on not complete")
            continue
        info = json.loads(done.read_text(encoding="utf-8"))
        rows = {(r["id"], r["condition"]): r for r in cs.read_lines(cs.OUT / f"case_extra_{model}.jsonl")}
        names = {c for _, c in rows}
        for r in cs.read_lines(cs.OUT / f"case_test_{model}.jsonl"):        # the case pushes of the main run, same sentences
            if r["condition"] in [f"L{l}_{w}_dat" for l in info["main"] for w in ("masc", "plur")]:
                rows[r["id"], r["condition"]] = r
                names.add(r["condition"])
        items = [i for i in sentences() if all((i["id"], c) in rows for c in names)]
        good = [i for i in items if rows[i["id"], "none"]["case"] == "acc"]
        groups = {g: [i for i in good if i["gender"] == g] for g in ("masc", "plur")}
        totals = {g: sum(i["gender"] == g for i in items) for g in groups}
        say(f"\n===== {model}: right without a push {', '.join(f'{g} {len(groups[g])}/{totals[g]}' for g in groups)}")
        usable = all(len(groups[g]) >= an.MIN_ITEMS and len(groups[g]) >= an.MIN_ACCURACY * totals[g] for g in groups)
        for part, strengths, control in (("SPECIFIC? case push minus swap push", info["main"], "swap"),
                                         ("LATE LAYERS, case push minus random push", info["late"], "rand")):
            say(part)
            for layer, s in strengths.items():
                if s is None or not usable:
                    say(f"  layer {layer}: untestable")
                    continue
                home, intact = groups["masc"], None
                shift, switch = compare(home, rows, layer, "masc", control)
                intact = sum(rows[i["id"], f"L{layer}_masc_dat"]["case"] in ("dat", "acc") for i in home) / len(home)
                works = switch[0] >= an.HOME_SWITCH and switch[1] > 0 and intact >= an.HOME_INTACT
                if control == "rand":
                    works = works and sum(rows[i["id"], f"L{layer}_rand_dat"]["case"] == "dat" for i in good) / len(good) <= an.MAX_RANDOM
                say(f"  layer {layer}, strength {s}: at home written {an.show(switch, True)}, intact {intact:.0%}")
                for name, group, push in (("T1 masculine push on plurals", "plur", "masc"), ("T2 plural push on masculines", "masc", "plur")):
                    shift, switch = compare(groups[group], rows, layer, push, control)
                    result = an.verdict(shift, switch) if works or control == "swap" else "untestable"
                    say(f"    {name}: log P {an.show(shift)}, written {an.show(switch, True)} -> {result}")
    (cs.OUT / "campaign8b_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
