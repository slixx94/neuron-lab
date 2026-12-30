r"""
case_use.py - campaign 9: does the model use the case direction, and is it case or only "this verb takes the dative"?
=====================================================================================================================
Started through case_steering.py:
    {"args": ["case", "use"]}                                  everything for one model, continues after a stop
    {"args": ["case", "use", "--model", "Qwen/Qwen3.5-0.8B"]}  the same for the second model
    {"args": ["case", "use_report"]}                           applies PREREGISTRATION_campaign9.md

Every sentence has a partner that needs the other case and has the same subject and noun:
    verb pairs: "Ich winke (dem Maler)"  / "Ich rette (den Maler)"
    auf/in pairs: "I hop around on the roof" / "I hop onto the roof": both answers start "Ich hüpfe auf", only the case differs.
Nothing is pushed by a chosen strength. The state at the last word before the article is SWAPPED with the partner's own value:
    full  the whole state                                      home  only its position along the case direction of its own kind
    rest  everything except that position                      away  only its position along the case direction of the OTHER kind
    push  the other kind's direction, as far as `home` moves   mix   control as long as `home`: swaps verbs, keeps the case mix equal
Directions: V = masculine push of campaign 8 (from verbs, unchanged), P = the same built from auf-sentences with other verbs and nouns.
"""
import json
import random
import time

import case_steering as cs
from lazy import LazyModule

torch = LazyModule("torch")                              # imported at first use, see lazy.py

OUT = cs.OUT
LAYERS = [11, 15, 19, 21]                                # layers 12, 16, 20 (as in campaign 8) and 22 (as in 8b)
SWAPS = ("full", "home", "rest", "away", "push", "mix")
PER_GROUP = {"verb": 3, "place": 2}                      # nouns per verb pair and group

# English (I/we, he), German (ich, wir, er)
DATIVE = ["escape escapes entkomme entkommen entkommt", "impress impresses imponiere imponieren imponiert",
          "wave_to waves_to winke winken winkt", "listen_to listens_to lausche lauschen lauscht", "advise advises rate raten rät",
          "defy defies trotze trotzen trotzt", "agree_with agrees_with stimme stimmen stimmt", "elude eludes entgehe entgehen entgeht",
          "command commands befehle befehlen befiehlt", "report_to reports_to berichte berichten berichtet"]
ACCUSATIVE = ["kiss kisses küsse küssen küsst", "chase chases jage jagen jagt", "push pushes schiebe schieben schiebt",
              "hug hugs umarme umarmen umarmt", "admire admires bewundere bewundern bewundert", "invite invites lade laden lädt",
              "draw draws zeichne zeichnen zeichnet", "rescue rescues rette retten rettet", "catch catches fange fangen fängt",
              "praise praises lobe loben lobt"]
MOVES = {"train": ["walk walks laufe laufen läuft", "jump jumps springe springen springt", "crawl crawls krieche kriechen kriecht",
                   "ride rides reite reiten reitet", "roll rolls rolle rollen rollt", "sneak sneaks schleiche schleichen schleicht"],
         "test": ["run runs renne rennen rennt", "dance dances tanze tanzen tanzt", "climb climbs klettere klettern klettert",
                  "hop hops hüpfe hüpfen hüpft", "march marches marschiere marschieren marschiert", "limp limps humple humpeln humpelt",
                  "slide slides rutsche rutschen rutscht", "stumble stumbles stolpere stolpern stolpert",
                  "drive drives fahre fahren fährt", "stomp stomps stampfe stampfen stampft"]}
# English, German dative form, German accusative form
NOUNS = {
    "verb": {"masc": ["teacher Lehrer", "painter Maler", "driver Fahrer", "baker Bäcker", "fisherman Fischer", "student Schüler"],
             "fem": ["queen Königin", "witch Hexe", "sister Schwester", "princess Prinzessin", "singer Sängerin", "dancer Tänzerin"],
             "neut": ["sheep Schaf", "chicken Huhn", "lamb Lamm", "calf Kalb", "ghost Gespenst", "deer Reh"],
             "plur": ["teachers Lehrern Lehrer", "painters Malern Maler", "chickens Hühnern Hühner", "drivers Fahrern Fahrer",
                      "frogs Fröschen Frösche", "lambs Lämmern Lämmer"]},
    "auf_train": {"masc": ["hill Hügel", "table Tisch", "balcony Balkon", "chair Stuhl", "tower Turm", "mountain Berg",
                           "carpet Teppich", "desk Schreibtisch"]},
    "auf": {"masc": ["rock Felsen", "cupboard Schrank", "stone Stein", "square Platz", "tree Baum"],
            "fem": ["bridge Brücke", "stage Bühne", "wall Mauer", "meadow Wiese", "island Insel"],
            "neut": ["roof Dach", "bed Bett", "field Feld", "boat Boot", "sofa Sofa"],
            "plur": ["roofs Dächern Dächer", "ships Schiffen Schiffe", "boats Booten Boote", "fields Feldern Felder", "stones Steinen Steine"]},
    "in": {"fem": ["church Kirche", "cave Höhle", "kitchen Küche", "city Stadt", "garage Garage"],     # no masc/neut: "in dem" -> "im"
           "plur": ["forests Wäldern Wälder", "houses Häusern Häuser", "rooms Zimmern Zimmer", "tents Zelten Zelte", "cellars Kellern Keller"]}}


# ----------------------------------------------------------------------------- items
def item(kind, needs, pair, group, gender, noun, subject, verb, english, german):
    eng, ger = cs.SUBJECTS[subject]
    v, n = [w.replace("_", " ") for w in verb.split()], noun.split()
    third = subject == 2
    return {"id": f"{pair}_{needs}", "pair": pair, "kind": kind, "group": group, "needs": needs, "gender": gender, "noun": n[0],
            "english": f"{eng} {v[1] if third else v[0]}{english} the {n[0]}.",
            "start": f"{ger} {v[4 if third else 3 if subject else 2]}{german}",
            "hint": f"{n[0]} = {cs.NOMINATIVE[gender]} {n[-1]}", "dat_noun": n[1], "acc_noun": n[-1]}


def verb_pair(i, gender, noun, subject):
    name = f"verb{i}_{gender}_{noun.split()[0]}"
    return tuple(item("verb", needs, name, f"verb{i}", gender, noun, subject, verbs[i], "", "")
                 for needs, verbs in (("dat", DATIVE), ("acc", ACCUSATIVE)))


def place_pair(word, verb, gender, noun, subject):
    name = f"{word}_{verb.split()[0]}_{gender}_{noun.split()[0]}"
    english = {"auf": (" around on", " onto"), "in": (" around in", " into")}[word]
    return tuple(item("place", needs, name, verb.split()[0], gender, noun, subject, verb, e, " " + word)
                 for needs, e in zip(("dat", "acc"), english))


def test_pairs():
    """Balanced random order, so that every group is filled evenly."""
    rng, groups = random.Random(99), []
    for gender, nouns in NOUNS["verb"].items():
        groups.append([verb_pair(i, gender, nouns[(i * 3 + j) % 6], (i + j) % 3) for i in range(10) for j in range(PER_GROUP["verb"])])
    for word in ("auf", "in"):
        for gender, nouns in NOUNS[word].items():
            groups.append([place_pair(word, v, gender, nouns[(i * 2 + j) % 5], (i + j) % 3)
                           for i, v in enumerate(MOVES["test"]) for j in range(PER_GROUP["place"])])
    order = []
    for g in groups:
        rng.shuffle(g)
        order += [((k + rng.random()) / len(g), pair) for k, pair in enumerate(g)]
    return [pair for _, pair in sorted(order, key=lambda x: x[0])]


def train_pairs():
    return [place_pair("auf", v, "masc", n, (i + j) % 3) for i, v in enumerate(MOVES["train"])
            for j, n in enumerate(NOUNS["auf_train"]["masc"])]


# ----------------------------------------------------------------------------- swaps
# which 3 of the 6 auf-verbs are on the plus side of a control direction
SPLITS = [(0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5), (0, 2, 3), (0, 2, 4), (0, 2, 5), (0, 3, 4)]


def place_directions(lab, model_id):
    """P [layer, hidden]: mean state in 'where' sentences minus mean state in 'where to' sentences, at the word 'auf'.
    mix [8, layer, hidden]: 3 verbs minus the 3 others, each in both cases."""
    path = OUT / f"case_place_{cs.tag(model_id)}.pt"
    if not path.exists():
        states = torch.stack([torch.stack([lab.states(cs.prompt_ids(lab.tok, x)) for x in pair]) for pair in train_pairs()])
        states = states.view(6, 8, *states.shape[1:]).mean(1)                # [verb, dat/acc, layer, hidden]
        mix = [states[list(p)].mean((0, 1)) - states[[v for v in range(6) if v not in p]].mean((0, 1)) for p in SPLITS]
        tmp = path.with_suffix(".tmp")
        torch.save({"P": (states[:, 0] - states[:, 1]).mean(0), "mix": torch.stack(mix)}, tmp)
        cs.replace(tmp, path)
    return torch.load(path)


def change(which, own, partner, home, away, mix):
    """What has to be added to `own` (the state at one layer) for one swap."""
    diff, u, a = partner - own, home / home.norm(), away / away.norm()
    step = diff @ u                                      # from the own to the partner's position along the case direction
    if which == "full":
        return diff
    if which == "home":
        return step * u
    if which == "rest":
        return diff - step * u
    if which == "away":
        return (diff @ a) * a
    if which == "push":
        return step * a
    return step * mix / mix.norm()


def answer_line(lab, x, name, ids, layer=None, vector=None, **more):
    started = time.time()
    articles, text = lab.answer(ids, layer, vector)
    return {"id": x["id"], "condition": name, "logp": articles, "text": text, "case": cs.read_output(text, x),
            "seconds": round(time.time() - started, 3), **more}


def run(args):
    done = OUT / f"case_use_done_{cs.tag(args.model)}.json"
    if done.exists():
        print(f"{done.name} exists - this model is complete, nothing to do")
        return
    saved = [OUT / f"case_{x}_{cs.tag(args.model)}.pt" for x in ("directions", "swap")]
    assert all(x.exists() for x in saved), "the direction files of campaign 8 are missing in lab_output"
    lab = cs.Lab(args.model)
    V, V_mix = torch.load(saved[0])["masc"], torch.load(saved[1])
    place = place_directions(lab, args.model)
    P, P_mix = place["P"], place["mix"]
    print("similarity of V and P in layers 12, 16, 20, 22:",
          [round(torch.cosine_similarity(V[l], P[l], dim=0).item(), 2) for l in LAYERS], flush=True)
    path = OUT / f"case_use_{cs.tag(args.model)}.jsonl"
    rows = cs.read_lines(path)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    known = {(r["id"], r["condition"]): r for r in rows}
    pairs = test_pairs()[:args.items or None]
    with open(path, "a", encoding="utf-8") as f:
        def ask(x, name, *rest, **more):
            if (x["id"], name) not in known:
                known[x["id"], name] = answer_line(lab, x, name, *rest, **more)
                f.write(json.dumps(known[x["id"], name], ensure_ascii=False) + "\n")
                f.flush()
            return known[x["id"], name]
        for k, pair in enumerate(pairs):
            ids = [cs.prompt_ids(lab.tok, x) for x in pair]
            plain = [ask(x, "none", i) for x, i in zip(pair, ids)]
            if all(r["case"] == x["needs"] for r, x in zip(plain, pair)):      # only pairs that are right without a swap
                states = [lab.states(i) for i in ids]
                home, away, mix = (V, P, V_mix) if pair[0]["kind"] == "verb" else (P, V, P_mix)
                for own, x in enumerate(pair):
                    for layer in LAYERS:
                        for which in SWAPS:
                            vector = change(which, states[own][layer], states[1 - own][layer], home[layer], away[layer],
                                            mix[k % len(mix)][layer])
                            ask(x, f"L{layer}_{which}", ids[own], layer, vector, length=round(vector.norm().item(), 3))
            if k % 10 == 0:
                print(f"pair {k + 1} of {len(pairs)}, {sum(r['seconds'] for r in known.values()) / 60:.0f} min of generation", flush=True)
    tmp = done.with_suffix(".tmp")
    tmp.write_text(json.dumps({"model": args.model, "answers": len(known)}), encoding="utf-8")
    cs.replace(tmp, done)
