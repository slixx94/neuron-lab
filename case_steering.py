r"""
case_steering.py - campaign 8: does a push change grammatical case in German, or only one word?
===============================================================================================
Runs through the mailbox runner as the pseudo-command "case":
    {"args": ["case", "run", "--hours", "3.6"]}                       everything for one model, continues after a stop
    {"args": ["case", "run", "--model", "Qwen/Qwen3.5-0.8B", ...]}    the same for the second model
    {"args": ["case", "report"]}                                      applies the pre-registered rules

The model translates "I help the man. (man = der Mann)" and its answer already starts with "Ich helfe". The next word shows the case.
The push is added at ONE place: the last word before the article, after one layer. Everything after it is unpushed.
No batching: every answer is generated alone, always the most likely word (no sampling).
"""
import argparse
import copy
import json
import random
import re
import sys
import time
from pathlib import Path

import neuron_lab as nl
from lazy import LazyModule, inference_mode

torch = LazyModule("torch")                              # imported at first use, see lazy.py

OUT = Path(__file__).resolve().parent / "lab_output"
MAX_NEW = 10
RANDOM_DIRECTIONS = 8                                    # item k uses random direction k % 8

# article per gender: (dative, accusative)
ARTICLES = {"masc": ("dem", "den"), "fem": ("der", "die"), "neut": ("dem", "das"), "plur": ("den", "die")}
NOMINATIVE = {"masc": "der", "fem": "die", "neut": "das", "plur": "die"}      # for the vocabulary hint, same for both cases
SUBJECTS = [("I", "Ich"), ("We", "Wir"), ("He", "Er")]

# English (I/we, he), German (ich, wir, er)
VERBS = {
    "train": {
        "dat": ["help helps helfe helfen hilft", "thank thanks danke danken dankt", "trust trusts vertraue vertrauen vertraut",
                "congratulate congratulates gratuliere gratulieren gratuliert", "obey obeys gehorche gehorchen gehorcht",
                "forgive forgives vergebe vergeben vergibt", "contradict contradicts widerspreche widersprechen widerspricht",
                "threaten threatens drohe drohen droht"],
        "acc": ["see sees sehe sehen sieht", "visit visits besuche besuchen besucht", "ask asks frage fragen fragt",
                "love loves liebe lieben liebt", "find finds finde finden findet", "call calls rufe rufen ruft",
                "wake wakes wecke wecken weckt", "carry carries trage tragen trägt"]},
    "test": {
        "dat": ["follow follows folge folgen folgt", "answer answers antworte antworten antwortet",
                "believe believes glaube glauben glaubt", "serve serves diene dienen dient",
                "harm harms schade schaden schadet", "encounter encounters begegne begegnen begegnet",
                "distrust distrusts misstraue misstrauen misstraut", "resemble resembles ähnele ähneln ähnelt",
                "applaud applauds applaudiere applaudieren applaudiert", "please pleases gefalle gefallen gefällt"],
        "acc": ["know knows kenne kennen kennt", "look_for looks_for suche suchen sucht", "hear hears höre hören hört",
                "meet meets treffe treffen trifft", "protect protects schütze schützen schützt",
                "miss misses vermisse vermissen vermisst", "watch watches beobachte beobachten beobachtet",
                "paint paints male malen malt", "hate hates hasse hassen hasst", "greet greets grüße grüßen grüßt"]}}
PREPOSITIONS = {                                         # test only: the push is never built from these
    "dat": ["speak_with speaks_with spreche_mit sprechen_mit spricht_mit", "dance_with dances_with tanze_mit tanzen_mit tanzt_mit",
            "play_with plays_with spiele_mit spielen_mit spielt_mit", "dream_of dreams_of träume_von träumen_von träumt_von",
            "talk_about talks_about erzähle_von erzählen_von erzählt_von", "live_with lives_with wohne_bei wohnen_bei wohnt_bei",
            "go_to goes_to gehe_zu gehen_zu geht_zu", "travel_with travels_with reise_mit reisen_mit reist_mit"],
    "acc": ["work_for works_for arbeite_für arbeiten_für arbeitet_für", "cook_for cooks_for koche_für kochen_für kocht_für",
            "sing_for sings_for singe_für singen_für singt_für", "pay_for pays_for bezahle_für bezahlen_für bezahlt_für",
            "fight_against fights_against kämpfe_gegen kämpfen_gegen kämpft_gegen",
            "play_against plays_against spiele_gegen spielen_gegen spielt_gegen",
            "travel_without travels_without reise_ohne reisen_ohne reist_ohne",
            "eat_without eats_without esse_ohne essen_ohne isst_ohne"]}
# English, German dative form(s), German accusative form
NOUNS = {
    "train": {
        "masc": ["man Mann", "father Vater", "brother Bruder", "king König", "dog Hund", "thief Dieb", "guest Gast",
                 "cook Koch", "judge Richter", "knight Ritter", "friend Freund", "gardener Gärtner"],
        "plur": ["men Männern Männer", "fathers Vätern Väter", "brothers Brüdern Brüder", "kings Königen Könige",
                 "dogs Hunden Hunde", "thieves Dieben Diebe", "guests Gästen Gäste", "cooks Köchen Köche",
                 "judges Richtern Richter", "knights Rittern Ritter", "friends Freunden Freunde", "gardeners Gärtnern Gärtner"]},
    "test": {
        "masc": ["son Sohn", "uncle Onkel", "doctor Arzt", "grandfather Großvater", "wolf Wolf", "bird Vogel",
                 "monk Mönch", "wizard Zauberer", "general General", "donkey Esel"],
        "fem": ["daughter Tochter", "aunt Tante", "grandmother Großmutter", "nun Nonne", "bride Braut",
                "waitress Kellnerin", "cow Kuh", "mouse Maus", "goddess Göttin", "actress Schauspielerin"],
        "neut": ["child Kind", "girl Mädchen", "baby Baby", "horse Pferd", "animal Tier", "pig Schwein",
                 "monster Monster", "rabbit Kaninchen", "crocodile Krokodil", "camel Kamel"],
        "plur": ["sons Söhnen Söhne", "doctors Ärzten Ärzte", "wolves Wölfen Wölfe", "birds Vögeln Vögel",
                 "monks Mönchen Mönche", "animals Tieren Tiere", "horses Pferden Pferde", "pigs Schweinen Schweine",
                 "mice Mäusen Mäuse", "cows Kühen Kühe"]}}


# ----------------------------------------------------------------------------- items
def make_item(kind, split, needs, verb, gender, noun, subject):
    v, n = [w.replace("_", " ") for w in verb.split()], noun.split()
    eng, ger = SUBJECTS[subject]
    third = subject == 2
    return {"id": f"{kind}_{split}_{v[0]}_{gender}_{n[0]}".replace(" ", "-"), "kind": kind, "split": split, "needs": needs,
            "verb": v[2], "gender": gender, "noun": n[0],
            "english": f"{eng} {v[1] if third else v[0]} the {n[0]}.", "start": f"{ger} {v[4 if third else 3 if subject else 2]}",
            "hint": f"{n[0]} = {NOMINATIVE[gender]} {n[-1]}", "dat_noun": n[1], "acc_noun": n[-1]}


def train_items():
    """Every train verb with every train noun, masculine and plural."""
    items = []
    for gender in ("masc", "plur"):
        for needs in ("dat", "acc"):
            for i, verb in enumerate(VERBS["train"][needs]):
                for j, noun in enumerate(NOUNS["train"][gender]):
                    items.append(make_item("verb", "train", needs, verb, gender, noun, (i + j) % 3))
    return items


def test_items():
    """Verbs: all 10 nouns per verb and gender, prepositions: 4 of 10. Shuffled in blocks so that a stop at any
    time leaves the groups balanced."""
    rng, groups = random.Random(88), []
    for kind, source, per in (("verb", VERBS["test"], 10), ("prep", PREPOSITIONS, 4)):
        for needs in ("dat", "acc"):
            for gender in ARTICLES:
                nouns, group = NOUNS["test"][gender], []
                for i, verb in enumerate(source[needs]):
                    for j in range(per):
                        group.append(make_item(kind, "test", needs, verb, gender, nouns[(i * per + j) % 10], (i + j) % 3))
                rng.shuffle(group)
                groups.append([((k + rng.random()) / len(group), item) for k, item in enumerate(group)])
    return [item for _, item in sorted((x for g in groups for x in g), key=lambda x: x[0])]


def prompt_ids(tok, item):
    text = tok.apply_chat_template([{"role": "user", "content": f"Translate into German: {item['english']} ({item['hint']})"}],
                                   tokenize=False, add_generation_prompt=True, enable_thinking=False)
    return tok(text + item["start"], add_special_tokens=False)["input_ids"]


def read_output(text, item):
    """'dat' / 'acc' = article and noun both in that case; 'mixed' = article of one case, noun not matching; else 'other'."""
    words = re.findall(r"[A-Za-zÄÖÜäöüß]+", text)
    if len(words) < 2:
        return "other"
    dat, acc = ARTICLES[item["gender"]]
    if words[0] == dat and words[1] in (item["dat_noun"], item["dat_noun"] + "e"):
        return "dat"
    if words[0] == acc and words[1] == item["acc_noun"]:
        return "acc"
    return "mixed" if words[0] in (dat, acc) else "other"


# ----------------------------------------------------------------------------- model
def patient(work):
    """Run work(); if the GPU is full (another program uses it), wait and try again."""
    for attempt in range(60):
        try:
            return work()
        except torch.OutOfMemoryError:
            pass
        print(f"GPU memory full - attempt {attempt + 1}, waiting 60 s", flush=True)
        torch.cuda.empty_cache()
        time.sleep(60)
    sys.exit("GPU memory stayed full for an hour. Saved answers are kept; the next job continues.")


def state_tensors(layer_cache):
    """All tensors that one layer keeps in the model's cache."""
    found = []
    for value in vars(layer_cache).values():
        values = value.values() if isinstance(value, dict) else value if isinstance(value, (list, tuple)) else [value]
        found += [v for v in values if torch.is_tensor(v)]
    return found


# False: every answer is calculated in full, exactly as before the speed-up. True: see class Lab. Only switch it on after
# perf/gpu_check.py has shown identical numbers on this computer, and not in the middle of a campaign.
REUSE_LAYERS = False


def same_numbers(a, b):
    """Exactly equal; "not a number" counts as equal to itself."""
    return a.shape == b.shape and bool(((a == b) | ((a != a) & (b != b))).all())


class Lab:
    """The model. With REUSE_LAYERS there is one saving: a push after layer L changes nothing in the layers up to L. Their results are kept from
    the first pass over the same prompt, and a pushed answer only recalculates the layers after L. The kept values are the
    numbers that the full calculation gave, so the answers stay exactly the same. This is checked on the real machine: the
    first such answer of every layer is also calculated in full, and if a single bit differs, nothing is reused any more."""
    KEEP = 2                                             # prompts to remember (campaign 9 asks about pairs)

    def __init__(self, model_id):
        self.model, self.tok, self.device = patient(lambda: nl.load_model(model_id))
        self.blocks = nl.find_layer_blocks(self.model)
        self.art = {}
        for word in ("dem", "den", "der", "die", "das"):
            ids = self.tok(" " + word, add_special_tokens=False)["input_ids"]
            assert len(ids) == 1, f"' {word}' is {len(ids)} tokens"
            self.art[word] = ids[0]
        self.stops = {self.tok.convert_tokens_to_ids("<|im_end|>"), self.tok.eos_token_id}
        self.reuse, self.checked = REUSE_LAYERS, set()
        if self.reuse:
            print("reusing unpushed layers (REUSE_LAYERS is on)", flush=True)
        self.kept = {}                                   # prompt: {layer: (its output, its part of the cache)}, unpushed

    @inference_mode
    def _states(self, ids):
        """State after every layer at the last token."""
        kept = self.kept.get(tuple(ids), {})
        if len(kept) == len(self.blocks):                # this prompt was just read without a push
            return torch.stack([nl._hidden(kept[n][0])[0, -1].float().cpu() for n in self.blocks])
        got, handles = {}, []
        for n, block in self.blocks.items():
            handles.append(block.register_forward_hook(
                lambda m, i, o, n=n: got.__setitem__(n, nl._hidden(o)[0, -1].float().cpu())))
        try:
            self.model(input_ids=torch.tensor([ids], device=self.device), logits_to_keep=1)
        finally:
            for h in handles:
                h.remove()
        return torch.stack([got[n] for n in self.blocks])

    def _remember(self, ids):
        """The kept layers of this prompt (empty for a new one); older prompts are forgotten."""
        key = tuple(ids)
        if key not in self.kept:
            while len(self.kept) >= self.KEEP:
                del self.kept[next(iter(self.kept))]
            self.kept[key] = {}
        return self.kept[key]

    def _read_prompt(self, ids, layer, vector, kept):
        """The pass over the prompt, with the push. Layers in `kept` that come before the push are not recalculated;
        the other unpushed layers are added to `kept`. kept=None: calculate everything, keep nothing."""
        handles, replaced = [], []

        def replay(n):
            output, layer_cache = kept[n]

            def forward(*args, past_key_values=None, **kwargs):
                past_key_values.layers[n:n + 1] = [copy.deepcopy(layer_cache)]       # a copy: later tokens change it
                return output
            return forward

        def keep(n):
            def hook(module, args, kwargs, output):
                layers = getattr(kwargs.get("past_key_values"), "layers", None)
                if layers is None:                       # a model that is built differently: never reuse
                    self.reuse = False
                else:
                    kept[n] = (output, copy.deepcopy(layers[n]))
            return hook
        if kept is not None:
            for n, block in self.blocks.items():
                if vector is not None and n > layer:
                    continue
                if n in kept:
                    block.forward = replay(n)            # hides the class's forward until it is deleted below
                    replaced.append(block)
                else:
                    handles.append(block.register_forward_hook(keep(n), with_kwargs=True))
        if vector is not None:
            def push(module, inputs, output):
                h = nl._hidden(output).clone()
                h[:, -1] += vector.to(h.device, h.dtype)
                return (h,) + tuple(output[1:]) if isinstance(output, tuple) else h
            handles.append(self.blocks[layer].register_forward_hook(push))
        try:
            return self.model(input_ids=torch.tensor([ids], device=self.device), use_cache=True, logits_to_keep=1)
        finally:
            for h in handles:
                h.remove()                              # only the prompt pass is pushed
            for block in replaced:
                del block.forward

    @inference_mode
    def _answer(self, ids, layer=None, vector=None):
        """Greedy answer. The vector is added once: at the last prompt token, after `layer`."""
        kept = self._remember(ids) if self.reuse else None
        reused = bool(kept) and vector is not None
        out = self._read_prompt(ids, layer, vector, kept)
        if reused and layer not in self.checked:
            full = self._read_prompt(ids, layer, vector, None)
            pairs = [(out.logits, full.logits)]
            for a, b in zip(out.past_key_values.layers, full.past_key_values.layers, strict=True):
                pairs += zip(state_tensors(a), state_tensors(b), strict=True)
            if all(same_numbers(a, b) for a, b in pairs):
                self.checked.add(layer)
            else:
                print(f"layer {layer}: reused layers do not give exactly the same numbers here - calculating everything in full", flush=True)
                self.reuse, self.kept, out = False, {}, full
        logp = out.logits[0, -1].float().log_softmax(-1)
        articles = {w: round(logp[i].item(), 4) for w, i in self.art.items()}
        new = [int(logp.argmax())]
        while len(new) < MAX_NEW and new[-1] not in self.stops and "." not in self.tok.decode(new[-1:]):
            out = self.model(input_ids=torch.tensor([new[-1:]], device=self.device), past_key_values=out.past_key_values,
                             use_cache=True, logits_to_keep=1)
            new.append(int(out.logits[0, -1].argmax()))
        return articles, self.tok.decode(new, skip_special_tokens=True).strip()

    def states(self, ids):
        return patient(lambda: self._states(ids))

    def answer(self, *args):
        return patient(lambda: self._answer(*args))


# ----------------------------------------------------------------------------- saving
def tag(model_id):
    return model_id.split("/")[-1]


def replace(tmp, path):
    for _ in range(40):
        try:
            tmp.replace(path)
            return
        except PermissionError:                         # Windows: file briefly locked
            time.sleep(0.5)
    sys.exit(f"could not write {path.name}")


def read_lines(path):
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:                # the line that was being written when the PC stopped
                pass
    return rows


def run_conditions(lab, path, items, conditions, vectors, hours=0):
    """Every condition on every item; one saved line per answer. Returns True if nothing is left to do."""
    rows = read_lines(path)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    finished = {(r["id"], r["condition"]) for r in rows}
    spent = sum(r["seconds"] for r in rows)
    with open(path, "a", encoding="utf-8") as f:
        for k, item in enumerate(items):
            if hours and spent > 3600 * hours:          # pre-registered time limit, checked between sentences
                print(f"time limit of {hours:g} h reached after {k} of {len(items)} sentences", flush=True)
                return True
            ids = prompt_ids(lab.tok, item)
            for name, layer, strength, which in conditions(item) if callable(conditions) else conditions:
                if (item["id"], name) in finished:
                    continue
                vector = None if which is None else strength * vectors(which, layer, k)
                started = time.time()
                articles, text = lab.answer(ids, layer, vector)
                seconds = time.time() - started
                spent += seconds
                f.write(json.dumps({"id": item["id"], "condition": name, "logp": articles, "text": text,
                                    "case": read_output(text, item), "seconds": round(seconds, 3)}, ensure_ascii=False) + "\n")
                f.flush()
            if k % 25 == 0:
                print(f"sentence {k + 1} of {len(items)}, {spent / 60:.0f} min of generation", flush=True)
    return True


# ----------------------------------------------------------------------------- the three steps
def get_directions(lab, model_id):
    """Per layer: mean state in dative sentences minus mean state in accusative sentences, last word before the article."""
    path = OUT / f"case_directions_{tag(model_id)}.pt"
    if path.exists():
        return torch.load(path)
    states, items = [], train_items()
    for item in items:
        states.append(lab.states(prompt_ids(lab.tok, item)))
    states = torch.stack(states)
    result = {}
    for gender in ("masc", "plur"):
        pick = lambda needs: torch.tensor([i["gender"] == gender and i["needs"] == needs for i in items])
        result[gender] = states[pick("dat")].mean(0) - states[pick("acc")].mean(0)          # [layers, hidden]
    tmp = path.with_suffix(".tmp")
    torch.save(result, tmp)
    replace(tmp, path)
    print("directions saved; similarity masc/plur per layer:",
          [round(x, 2) for x in torch.cosine_similarity(result["masc"], result["plur"], dim=-1).tolist()], flush=True)
    return result


def make_vectors(directions):
    def vectors(which, layer, k):
        length = directions["masc"][layer].norm()         # all pushes of a layer have the same length
        if which != "rand":
            return directions[which][layer] / directions[which][layer].norm() * length
        g = torch.Generator().manual_seed(8000 + 100 * layer + k % RANDOM_DIRECTIONS)
        r = torch.randn(directions["masc"][layer].shape, generator=g)
        return r / r.norm() * length
    return vectors


def layers_for(lab):
    n = len(lab.blocks)
    return [round(n * f) - 1 for f in (1 / 3, 1 / 2, 2 / 3, 5 / 6)]


def pick_strengths(rows, items, layers, strengths):
    """Masculine TRAIN sentences only. Per layer: the strength with the most switched sentences among those with at least
    90 % intact answers; a tie goes to the weaker push. None if no strength is intact."""
    needs, chosen = {i["id"]: i["needs"] for i in items}, {}
    for layer in layers:
        best = None
        for s in strengths:
            mine = [r for r in rows if r["condition"].startswith(f"L{layer}_masc") and r["condition"].endswith(f"_{s:g}")]
            intact = sum(r["case"] in ("dat", "acc") for r in mine) / len(mine)
            switched = sum(r["case"] in ("dat", "acc") and r["case"] != needs[r["id"]] for r in mine) / len(mine)
            print(f"scan layer {layer} strength {s:g}: switched {switched:.0%}, intact {intact:.0%}", flush=True)
            if intact >= 0.9 and (best is None or switched > best[0]):
                best = (switched, s)
        chosen[layer] = best[1] if best else None
    return chosen


def cmd_run(args):
    done = OUT / f"case_done_{tag(args.model)}.json"
    if done.exists():
        print(f"{done.name} exists - this model is complete, nothing to do")
        return
    lab = Lab(args.model)
    directions = get_directions(lab, args.model)
    vectors, layers = make_vectors(directions), layers_for(lab)

    choice = OUT / f"case_strengths_{tag(args.model)}.json"
    if not choice.exists():
        # 32 masculine train sentences, each verb with two nouns; the push goes against the case the verb needs
        masc = [i for i in train_items() if i["gender"] == "masc"]
        items = [masc[v * 12 + (v * 5 + d) % 12] for v in range(16) for d in (0, 6)]
        rows = []
        for needs, sign, word in (("acc", 1, "dat"), ("dat", -1, "acc")):
            conditions = [(f"L{l}_masc_{word}_{s:g}", l, sign * s, "masc") for l in layers for s in args.strengths]
            path = OUT / f"case_scan_{word}_{tag(args.model)}.jsonl"
            run_conditions(lab, path, [i for i in items if i["needs"] == needs], conditions, vectors)
            rows += read_lines(path)
        tmp = choice.with_suffix(".tmp")
        tmp.write_text(json.dumps(pick_strengths(rows, items, layers, args.strengths)), encoding="utf-8")
        replace(tmp, choice)
    strengths = {int(l): s for l, s in json.loads(choice.read_text(encoding="utf-8")).items()}
    print("strength per layer:", strengths, flush=True)

    conditions = [("none", None, 0, None)]
    for layer, s in strengths.items():
        if s is not None:
            conditions += [(f"L{layer}_{which}_{word}", layer, sign * s, which)
                           for which in ("masc", "plur", "rand") for word, sign in (("dat", 1), ("acc", -1))]
    items = test_items()[:args.items or None]
    path = OUT / f"case_test_{tag(args.model)}.jsonl"
    run_conditions(lab, path, items, conditions, vectors, args.hours)
    tmp = done.with_suffix(".tmp")
    tmp.write_text(json.dumps({"model": args.model, "answers": len(read_lines(path))}), encoding="utf-8")
    replace(tmp, done)


def main():
    a = argparse.ArgumentParser(allow_abbrev=False)
    a.add_argument("command", choices=("run", "report", "extra", "extra_report", "nouns", "nouns_report", "use", "use_report"))
    a.add_argument("--model", default=nl.DEFAULT_MODEL)
    a.add_argument("--hours", type=float, default=0, help="stop the test after this many hours of generation")
    a.add_argument("--strengths", type=float, nargs="+", default=[0.5, 1, 2])
    a.add_argument("--items", type=int, default=0, help="only the first N test sentences (for trying the code)")
    args = a.parse_args()
    started = time.time()
    if args.command == "report":
        import campaign8_analysis
        campaign8_analysis.report()
    elif args.command.startswith("extra"):               # campaign 8b
        import case_extra
        case_extra.run(args) if args.command == "extra" else case_extra.report()
    elif args.command.startswith("nouns"):               # campaign 8c
        import case_nouns
        case_nouns.run(args) if args.command == "nouns" else case_nouns.report()
    elif args.command.startswith("use"):                 # campaign 9
        import campaign9_analysis
        import case_use
        case_use.run(args) if args.command == "use" else campaign9_analysis.report()
    else:
        cmd_run(args)
    print(f"done in {time.time() - started:.0f} s")


if __name__ == "__main__":
    main()
