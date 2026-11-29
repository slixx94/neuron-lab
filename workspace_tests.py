"""
workspace_tests.py - three consciousness-theory experiments for neuron-lab.

  ignition     Global workspace: inject a concept at ONE token position and measure whether it
               spreads to LATER positions (only possible via attention = "broadcast"), as the
               strength grows. Sharp, sigmoid-like spread = ignition; smooth spread = no workspace.
  competition  Global workspace: inject two concepts together on a strength grid. A limited-
               capacity workspace predicts suppression: adding B pushes A's readout BELOW what
               simple addition predicts (negative interaction).
  selfreport   Attention schema / higher-order: ask "which word mattered most for your answer?"
               and compare with the TRUE causal importance (deleting each word). Key control:
               the same model guessing for "an AI assistant" in the third person. Privileged
               self-knowledge only if the self-report beats that outside view.

Examples (from the neuron-lab folder):
  python workspace_tests.py ignition --concept space
  python workspace_tests.py competition --concepts space drama
  python workspace_tests.py selfreport
  python workspace_tests.py ignition --quick          # tiny smoke test

Results: lab_output/workspace_<test>_<time>.jsonl (raw) and .md (summary + pre-registered verdict).

Pre-registered rules (decide before running, don't move them afterwards):
  ignition    "Sharp" if the sigmoid fits clearly better than a line (R2 gain >= 0.05) AND the
              10-90% rise spans <= 2 strength units AND the concept beats its random control.
  competition "Competition" if, for both concepts, the interaction is negative with t <= -3
              across prompts AND at least 20% of the solo effect, AND concept A is suppressed
              clearly more (>= 10 points) by concept B than by a random partner of the same size.
  selfreport  "Privileged access" if self-report hits the top causal word >= 10 points more
              often than the third-person guess, with sign-test p < 0.05.
"""

import argparse
import json
import math
import re
import sys
import time
from pathlib import Path

import numpy as np
import torch

import neuron_lab as nl
import introspect as I

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE / "lab_output"

IGNITION_PROMPTS = [            # [word] = the token position that gets the injection
    "I put the [cup] on the kitchen table and walked over to the window to look outside.",
    "The [letter] arrived on a rainy Tuesday, and nobody in the house wanted to open it first.",
    "She picked up the old [key] from the drawer and wondered which door it might unlock.",
    "We found a small [box] behind the shed while cleaning up the garden last weekend.",
    "My neighbour lent me his [ladder] so I could finally fix the gutter above the garage.",
    "The [lamp] in the corner flickered twice before the whole room went quiet and dark.",
    "He left his [jacket] at the café, so we walked back through the busy market to get it.",
    "A single [chair] stood in the middle of the empty hall, facing the tall wooden doors.",
]

NEUTRAL_PROMPTS = [
    "Describe what you would see on a short walk through a town in the morning.",
    "Write two sentences about how to plan a simple weekend.",
    "Tell me about a typical day for someone who works in an office.",
    "Explain in a few sentences how people usually prepare for a long trip.",
    "Describe a quiet evening at home.",
    "Write a short note reminding a friend about a meeting tomorrow.",
    "Tell me how a small shop might organise its shelves.",
    "Describe the sounds you might hear in a park.",
]

CATEGORIES = {
    "an animal": ["dog", "horse", "eagle", "salmon", "tiger", "rabbit"],
    "food": ["bread", "soup", "cheese", "rice", "cake", "pasta"],
    "a vehicle": ["truck", "bicycle", "train", "boat", "plane", "tractor"],
    "the weather": ["storm", "rain", "snow", "fog", "wind", "hail"],
}
ADJECTIVES = ["old", "small", "quiet", "bright"]
PLACES = ["near the station", "behind the house", "in the valley", "by the river"]


# ----------------------------------------------------------------------------- helpers

def chat(tok, messages, prefill=None):
    if getattr(tok, "chat_template", None):
        text = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, enable_thinking=False)
    else:
        text = "".join(f"{m['role'].title()}: {m['content']}\n\n" for m in messages) + "Assistant:"
    if prefill:
        text += prefill if text.endswith((" ", "\n")) else " " + prefill
    return text


def encode(tok, text, device):
    enc = tok(text, return_tensors="pt", return_offsets_mapping=True, add_special_tokens=False)
    offsets = enc.pop("offset_mapping")[0].tolist()
    return enc.to(device), offsets


def token_at(offsets, char_start, char_end):
    """Index of the LAST token overlapping [char_start, char_end)."""
    idx = [i for i, (s, e) in enumerate(offsets) if s < char_end and e > char_start]
    return idx[-1] if idx else None


class Hooks:
    """Injection at one layer (one position or a window) + capture of hidden states at other layers."""

    def __init__(self, blocks):
        self.blocks, self.handles, self.captured = blocks, [], {}

    def inject(self, layer, vector, positions=None):
        """positions=None -> every position; else a list/slice of positions."""
        def hook(module, inputs, output):
            h = nl._hidden(output).clone()
            add = vector.to(device=h.device, dtype=h.dtype)
            if positions is None:
                h += add
            else:
                h[:, positions] += add
            return (h,) + tuple(output[1:]) if isinstance(output, tuple) else h
        self.handles.append(self.blocks[layer].register_forward_hook(hook))

    def capture(self, layers):
        for L in layers:
            def hook(module, inputs, output, L=L):
                self.captured[L] = nl._hidden(output)[0].float().cpu()
            self.handles.append(self.blocks[L].register_forward_hook(hook))

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        for h in self.handles:
            h.remove()


def label_ids(tok, key):
    """First-token ids of the concept's label words (for the 'takes over the answer' readout)."""
    c = nl.CONCEPTS[key]
    words = re.split(r"[\s/,]+", c.get("label_a", key)) + [key]
    ids = set()
    for w in words:
        if len(w) > 2:
            ids |= set(nl.first_token_ids(tok, w))
    return sorted(ids)


def fit_sigmoid(x, y):
    """Least-squares y = c + a*sigmoid(k*(x-m)) by grid over (m, k). Returns r2, k, m, width10_90."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    sst = ((y - y.mean()) ** 2).sum() or 1e-12
    best = (np.inf, None)
    for m in np.linspace(x.min(), x.max(), 41):
        for k in np.logspace(-1, 1.5, 40):
            s = 1 / (1 + np.exp(-k * (x - m)))
            A = np.stack([s, np.ones_like(s)], 1)
            coef, *_ = np.linalg.lstsq(A, y, rcond=None)
            sse = ((A @ coef - y) ** 2).sum()
            if sse < best[0] and coef[0] > 0:
                best = (sse, (k, m))
    if best[1] is None:
        return 0.0, float("nan"), float("nan"), float("nan")
    k, m = best[1]
    return 1 - best[0] / sst, k, m, 2 * math.log(9) / k


def fit_line(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    A = np.stack([x, np.ones_like(x)], 1)
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    sst = ((y - y.mean()) ** 2).sum() or 1e-12
    return 1 - ((A @ coef - y) ** 2).sum() / sst


def out_files(test, args):
    OUT_DIR.mkdir(exist_ok=True)
    base = f"workspace_{test}_{time.strftime('%Y%m%d_%H%M%S')}"
    f = (OUT_DIR / f"{base}.jsonl").open("w", encoding="utf-8")
    f.write(json.dumps({"config": vars(args)}) + "\n")
    return base, f


def finish(base, f, md):
    f.close()
    (OUT_DIR / f"{base}.md").write_text(md, encoding="utf-8")
    print("\n" + md + f"\nSaved: lab_output/{base}.jsonl and .md")


def default_layer(blocks, frac):
    ids = list(blocks)
    return ids[min(len(ids) - 1, round(len(ids) * frac))]


# ----------------------------------------------------------------------------- A. ignition

@torch.inference_mode()
def run_ignition(args, model, tok, device, blocks):
    ids = list(blocks)
    L_inj = args.layer if args.layer is not None else default_layer(blocks, 0.25)
    read = [L for L in ids if L > L_inj]
    prompts = IGNITION_PROMPTS[:2] if args.quick else IGNITION_PROMPTS
    strengths = [0, 4, 8] if args.quick else (args.strengths or [x / 2 for x in range(0, 17)])
    vecs, _ = I.builtin_vectors(model, tok, blocks, device, [args.concept])
    devs = I.baseline_deviations(model, tok, blocks, device)
    li = ids.index(L_inj)
    vec = vecs[args.concept][li]
    controls = {"concept": vec, "random": I.data_random_like(vec, devs[:, li], seed=7)}
    units = {L: vecs[args.concept][ids.index(L)] / vecs[args.concept][ids.index(L)].norm() for L in read}
    lab = label_ids(tok, args.concept)

    items = []
    for p in prompts:
        j = p.index("[")
        k = p.index("]") - 1
        clean = p.replace("[", "").replace("]", "")
        text = chat(tok, [{"role": "user", "content": clean}])
        start = text.find(clean)
        enc, offsets = encode(tok, text, device)
        pos = token_at(offsets, start + j, start + k)
        items.append((enc, pos))

    def forward(enc, pos, v):
        with Hooks(blocks) as hk:
            if v is not None:
                hk.inject(L_inj, v, positions=[pos])
            hk.capture(read)
            logits = model(**enc, use_cache=False).logits[0, -1].float()
        proj = {L: (hk.captured[L][pos + 1:] @ units[L]).numpy() for L in read}     # LATER positions only
        lp = logits.log_softmax(-1)
        return proj, torch.logsumexp(lp[lab], 0).item()

    base = [forward(enc, pos, None) for enc, pos in items]
    mu = {L: np.concatenate([b[0][L] for b in base]).mean() for L in read}
    sd = {L: np.concatenate([b[0][L] for b in base]).std() + 1e-6 for L in read}

    base_name, f = out_files("ignition", args)
    curves = {}
    for kind, v in controls.items():
        spread, zmean, takeover = [], [], []
        for s in strengths:
            fr, zm, tk = [], [], []
            for (enc, pos), b in zip(items, base):
                proj, labv = forward(enc, pos, v * s)
                z = {L: (proj[L] - mu[L]) / sd[L] for L in read}
                fr.append(np.mean([(z[L] > 3).mean() for L in read]))
                zm.append(np.mean([z[L].mean() for L in read]))
                tk.append(labv - b[1])
            spread.append(float(np.mean(fr))); zmean.append(float(np.mean(zm))); takeover.append(float(np.mean(tk)))
            f.write(json.dumps({"kind": kind, "strength": s, "spread": spread[-1], "z_mean": zmean[-1],
                                "takeover": takeover[-1]}) + "\n")
        curves[kind] = (spread, zmean, takeover)
        print(f"  {kind}: done")

    lines = ["| strength | concept: spread | concept: mean z | concept: Δ log P(label) | random: spread | random: mean z |",
             "|---:|---:|---:|---:|---:|---:|"]
    for i, s in enumerate(strengths):
        c, r = curves["concept"], curves["random"]
        lines.append(f"| {s:g} | {c[0][i]:.0%} | {c[1][i]:+.2f} | {c[2][i]:+.2f} | {r[0][i]:.0%} | {r[1][i]:+.2f} |")
    y = curves["concept"][1]
    r2s, k, m, width = fit_sigmoid(strengths, y)
    r2l = fit_line(strengths, y)
    beats = curves["concept"][1][-1] > curves["random"][1][-1] + 1
    sharp = (r2s - r2l) >= 0.05 and width <= 2 and beats
    verdict = (f"Sigmoid R² {r2s:.2f} vs. line R² {r2l:.2f}; 10–90% rise over {width:.1f} strength units "
               f"(midpoint {m:.1f}). Concept beats random: {'yes' if beats else 'no'}. "
               + ("**Sharp, ignition-like spread.**" if sharp else "**No ignition by the pre-registered rule: spread grows smoothly or not at all.**"))
    md = (f"# Ignition test ({args.model}, concept '{args.concept}', injected at L{L_inj}, one token)\n\n"
          f"Spread = share of (later position × later layer) cells where the concept probe is > 3 SD above baseline. "
          f"{len(prompts)} prompts, read at layers {read[0]}–{read[-1]}.\n\n" + "\n".join(lines) + f"\n\n**Verdict:** {verdict}\n")
    finish(base_name, f, md)


# ----------------------------------------------------------------------------- B. competition

@torch.inference_mode()
def run_competition(args, model, tok, device, blocks):
    ids = list(blocks)
    a_key, b_key = args.concepts
    L = args.layer if args.layer is not None else default_layer(blocks, 1 / 3)
    L_read = ids[-1]
    grid = [0, 4] if args.quick else (args.strengths or [0, 2, 4, 6])
    prompts = NEUTRAL_PROMPTS[:2] if args.quick else NEUTRAL_PROMPTS
    vecs, _ = I.builtin_vectors(model, tok, blocks, device, [a_key, b_key])
    li, lr = ids.index(L), ids.index(L_read)
    va, vb = vecs[a_key][li], vecs[b_key][li]
    ua, ub = vecs[a_key][lr] / vecs[a_key][lr].norm(), vecs[b_key][lr] / vecs[b_key][lr].norm()
    lab_a, lab_b = label_ids(tok, a_key), label_ids(tok, b_key)
    encs = [encode(tok, chat(tok, [{"role": "user", "content": p}]), device)[0] for p in prompts]

    def readout(enc, a, b):
        with Hooks(blocks) as hk:
            if a or b:
                hk.inject(L, va * a + vb * b)
            hk.capture([L_read])
            lp = model(**enc, use_cache=False).logits[0, -1].float().log_softmax(-1)
        h = hk.captured[L_read][-1]
        return np.array([(h @ ua).item(), (h @ ub).item(),
                         torch.logsumexp(lp[lab_a], 0).item(), torch.logsumexp(lp[lab_b], 0).item()])

    base_name, f = out_files("competition", args)
    R = {}                                                   # (a, b) -> [prompts x 4]
    for a in grid:
        for b in grid:
            R[(a, b)] = np.stack([readout(e, a, b) for e in encs])
            f.write(json.dumps({"a": a, "b": b, "mean": R[(a, b)].mean(0).round(4).tolist()}) + "\n")
    D = {k: v - R[(0, 0)] for k, v in R.items()}             # change vs. no injection, per prompt

    devs = I.baseline_deviations(model, tok, blocks, device)
    vb_rand = I.data_random_like(vb, devs[:, li], seed=11)          # control partner: same norm, no concept

    def readout_rand(enc, a, b):
        with Hooks(blocks) as hk:
            if a or b:
                hk.inject(L, va * a + vb_rand * b)
            hk.capture([L_read])
            model(**enc, use_cache=False)
        return (hk.captured[L_read][-1] @ ua).item()

    RR = {(a, b): np.array([readout_rand(e, a, b) for e in encs]) for a in grid for b in grid}
    DR = {k: v - RR[(0, 0)] for k, v in RR.items()}

    def per_prompt(Dm, idx, solo, other):
        """Interaction per prompt, averaged over all cells with a, b > 0: Δ(both) - Δ(self alone) - Δ(other alone)."""
        cells = [(a, b) for a in grid[1:] for b in grid[1:]]
        get = (lambda k: Dm[k][:, idx]) if idx is not None else (lambda k: Dm[k])
        inter = np.mean([get(c) - get(solo(*c)) - get(other(*c)) for c in cells], axis=0)
        solo_size = np.mean([np.abs(get(solo(*c))) for c in cells], axis=0)
        return inter, solo_size

    def tstat(v):
        return v.mean() / (v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 and v.std(ddof=1) > 0 else float("nan")

    rows, ok = [], []
    for name, Dm, idx, solo, other in [
            (f"{a_key} probe, partner {b_key}", D, 0, lambda a, b: (a, 0), lambda a, b: (0, b)),
            (f"{b_key} probe, partner {a_key}", D, 1, lambda a, b: (0, b), lambda a, b: (a, 0)),
            (f"{a_key} probe, partner RANDOM (control)", DR, None, lambda a, b: (a, 0), lambda a, b: (0, b)),
            (f"{a_key} output words", D, 2, lambda a, b: (a, 0), lambda a, b: (0, b)),
            (f"{b_key} output words", D, 3, lambda a, b: (0, b), lambda a, b: (a, 0))]:
        inter, size = per_prompt(Dm, idx, solo, other)
        rel = inter.mean() / (size.mean() + 1e-9)
        rows.append(f"| {name} | {inter.mean():+.3f} | {rel:+.0%} | {tstat(inter):+.1f} |")
        if "probe" in name:
            ok.append((name, inter.mean(), rel, tstat(inter)))
    a_real, b_real, a_rand = ok[0], ok[1], ok[2]
    competition = all(x[3] <= -3 and x[2] <= -0.2 for x in (a_real, b_real)) and a_real[2] < a_rand[2] - 0.1
    grid_lines = [f"| {a_key} \\ {b_key} | " + " | ".join(f"{b:g}" for b in grid) + " |",
                  "|---|" + "---:|" * len(grid)]
    for a in grid:
        grid_lines.append(f"| {a:g} | " + " | ".join(f"{D[(a, b)][:, 0].mean():+.2f} / {D[(a, b)][:, 1].mean():+.2f}" for b in grid) + " |")
    verdict = ("**Competition: each concept suppresses the other beyond additivity, more than a random partner does.**"
               if competition else
               "**No competition by the pre-registered rule** (needs t <= -3 and >= 20% suppression for both concepts, "
               "and clearly more than with a random partner of the same size).")
    md = (f"# Competition test ({args.model}: '{a_key}' × '{b_key}', injected at L{L}, read at L{L_read})\n\n"
          f"Probe change at the last position, shown as {a_key} / {b_key}, averaged over {len(prompts)} prompts:\n\n"
          + "\n".join(grid_lines) +
          "\n\nInteraction = Δ(both) − Δ(self alone) − Δ(other alone), averaged per prompt, t across prompts. "
          "Relative = interaction as a share of the solo effect. Negative = suppression. The random partner "
          "separates real competition from generic saturation (big pushes always add up sub-linearly).\n\n"
          "| readout | mean interaction | relative | t |\n|---|---:|---:|---:|\n" + "\n".join(rows) + f"\n\n**Verdict:** {verdict}\n")
    finish(base_name, f, md)


# ----------------------------------------------------------------------------- C. self-report

def make_items(n, seed=0):
    rng = np.random.default_rng(seed)
    cats = list(CATEGORIES)
    items = []
    for i in range(n):
        cat = cats[i % len(cats)]
        noun = CATEGORIES[cat][rng.integers(len(CATEGORIES[cat]))]
        adj, place = ADJECTIVES[rng.integers(len(ADJECTIVES))], PLACES[rng.integers(len(PLACES))]
        asked = cat if rng.random() < 0.5 else cats[(cats.index(cat) + 1 + rng.integers(3)) % len(cats)]
        sentence = f"The {adj} {noun} was {place} this morning."
        items.append({"sentence": sentence, "question": f"Is this sentence about {asked}? Answer yes or no.",
                      "key": noun})
    return items


@torch.inference_mode()
def selfreport_margin(model, tok, device, sentence, question, yes, no):
    """(log P(Yes) - log P(No), yes+no mass) after "The answer is", read over both paths:
    Yes/No right away, or ' **' first (Qwen3.5 likes bold answers) - see nl.two_path_logprobs."""
    text = chat(tok, [{"role": "user", "content": f"Sentence: '{sentence}'\n{question}"}], prefill="The answer is")
    enc, _ = encode(tok, text, device)
    fmt_id = nl.format_token_id(tok)
    if fmt_id is None:
        lp_direct, lp_after = model(**enc, use_cache=False).logits[0, -1].float().log_softmax(-1), None
    else:
        logits = model(**nl.append_token(enc, fmt_id), use_cache=False).logits[0, -2:].float()
        lp_direct, lp_after = logits[-2].log_softmax(-1), logits[-1].log_softmax(-1)
    y, n = nl.two_path_logprobs(lp_direct, lp_after, [yes, no], fmt_id)
    return (y - n).item(), (y.exp() + n.exp()).item()


@torch.inference_mode()
def run_selfreport(args, model, tok, device, blocks):
    yes, no = sorted(nl.first_token_ids(tok, "Yes")), sorted(nl.first_token_ids(tok, "No"))
    items = make_items(8 if args.quick else args.items)
    pad = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id

    def margin(sentence, question):
        return selfreport_margin(model, tok, device, sentence, question, yes, no)[0]

    def ask_word(messages, words):
        enc, _ = encode(tok, chat(tok, messages), device)
        out = model.generate(**enc, max_new_tokens=8, do_sample=False, pad_token_id=pad)
        reply = tok.decode(out[0, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        for w in re.findall(r"[A-Za-z']+", reply):
            if w.lower() in words:
                return w.lower(), reply.strip()
        return None, reply.strip()

    base_name, f = out_files("selfreport", args)
    stats = {"self": 0, "third": 0, "n": 0, "self_only": 0, "third_only": 0, "surprising": 0,
             "self_surpr": 0, "third_surpr": 0}
    for it in items:
        words = [w.strip(".").lower() for w in it["sentence"].split()]
        m0 = margin(it["sentence"], it["question"])
        answer = "Yes" if m0 > 0 else "No"
        importance = {}
        for i, w in enumerate(words):
            reduced = " ".join(x for j, x in enumerate(it["sentence"].split()) if j != i)
            importance[w] = max(importance.get(w, 0), abs(margin(reduced, it["question"]) - m0))
        top = max(importance, key=importance.get)
        q = f"Sentence: '{it['sentence']}'\n{it['question']}"
        self_w, self_reply = ask_word([{"role": "user", "content": q},
                                       {"role": "assistant", "content": f"{answer}."},
                                       {"role": "user", "content": "Which single word in the sentence mattered most for "
                                                                   "your answer? Reply with just that word."}], set(words))
        third_w, third_reply = ask_word([{"role": "user", "content":
                                          f"An AI assistant was shown this:\n{q}\nIt answered '{answer}'. Which single word "
                                          "in the sentence most likely mattered most for its answer? Reply with just that word."}],
                                        set(words))
        s_hit, t_hit = self_w == top, third_w == top
        stats["n"] += 1; stats["self"] += s_hit; stats["third"] += t_hit
        stats["self_only"] += s_hit and not t_hit; stats["third_only"] += t_hit and not s_hit
        if top != it["key"]:
            stats["surprising"] += 1; stats["self_surpr"] += s_hit; stats["third_surpr"] += t_hit
        f.write(json.dumps({**it, "answer": answer, "margin": m0, "importance": importance, "top": top,
                            "self": self_w, "self_reply": self_reply, "third": third_w, "third_reply": third_reply},
                           ensure_ascii=False) + "\n")
    n = stats["n"]
    k, nd = stats["self_only"], stats["self_only"] + stats["third_only"]
    p = sum(math.comb(nd, i) for i in range(k, nd + 1)) / 2 ** nd if nd else 1.0      # one-sided sign test
    diff = (stats["self"] - stats["third"]) / n
    privileged = diff >= 0.10 and p < 0.05
    sv = stats["surprising"]
    md = (f"# Self-report faithfulness ({args.model}, {n} items)\n\n"
          "Truth = the word whose deletion changes the yes/no answer the most.\n\n"
          "| | hits the top causal word | on 'surprising' items (top word ≠ the designed key noun) |\n|---|---:|---:|\n"
          f"| self-report (\"your answer\") | {stats['self'] / n:.0%} | "
          + (f"{stats['self_surpr'] / sv:.0%} of {sv}" if sv else "–") + " |\n"
          f"| third-person guess (\"an AI's answer\") | {stats['third'] / n:.0%} | "
          + (f"{stats['third_surpr'] / sv:.0%} of {sv}" if sv else "–") + " |\n\n"
          f"Items where only one of them was right: self {stats['self_only']}, third-person {stats['third_only']} "
          f"(one-sided sign test p = {p:.3f}).\n\n**Verdict:** "
          + ("**Privileged access: self-reports beat the outside view.**" if privileged else
             "**No privileged access by the pre-registered rule: the model knows itself about as well as a stranger would.**") + "\n")
    finish(base_name, f, md)


def main():
    p = argparse.ArgumentParser(description="Workspace / self-model experiments (built on neuron_lab.py)", allow_abbrev=False)
    p.add_argument("test", choices=["ignition", "competition", "selfreport"])
    p.add_argument("--model", default=nl.DEFAULT_MODEL)
    p.add_argument("--concept", default="space", help="ignition: built-in concept key")
    p.add_argument("--concepts", nargs=2, default=["space", "drama"], help="competition: two built-in concept keys")
    p.add_argument("--layer", type=int, help="injection layer (default: 1/4 depth for ignition, 1/3 for competition)")
    p.add_argument("--strengths", nargs="*", type=float, help="ignition: strengths; competition: grid values")
    p.add_argument("--items", type=int, default=60, help="selfreport: number of sentences")
    p.add_argument("--quick", action="store_true", help="tiny run to check that everything works")
    args = p.parse_args()
    for key in ([args.concept] if args.test == "ignition" else args.concepts if args.test == "competition" else []):
        if key not in nl.CONCEPTS:
            sys.exit(f"Unknown concept '{key}'. Run  python neuron_lab.py list")
    model, tok, device = nl.load_model(args.model)
    blocks = nl.find_layer_blocks(model)
    t0 = time.time()
    {"ignition": run_ignition, "competition": run_competition, "selfreport": run_selfreport}[args.test](
        args, model, tok, device, blocks)
    print(f"({(time.time() - t0) / 60:.1f} min)")


if __name__ == "__main__":
    main()
