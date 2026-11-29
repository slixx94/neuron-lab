r"""
prompt_myths.py - does tipping, threatening or flattering an AI make it smarter?
=================================================================================

Viral prompting advice says a model answers better if you offer it a tip,
threaten it, say please, or tell it your career depends on it. Wharton's
Generative AI Labs tested tipping and threats on GPQA and MMLU-Pro with big API
models (Meincke et al. 2025) and found no reliable effect overall, but big
swings on individual questions. This script runs the same kind of test on your
own model, on far more questions, with one control I think the claims need:

    two IRRELEVANT sentences of similar length ("My cousin bought a blue bicycle
    last week."). If a threat flips as many answers as a sentence about a bicycle,
    the "per-question effects" are just the model being sensitive to any change
    in the prompt, not to threats.

Scoring: the answer is prefilled with "The answer is" and the script compares the
model's probability for the letters A-D (no sampling, so no luck involved). Qwen3.5
usually bolds the answer, so a letter after " **" counts too (nl.two_path_logprobs).

Usage
-----
  pip install datasets                       (once, to download MMLU from Hugging Face)
  python prompt_myths.py --quick             plumbing check, 40 questions
  python prompt_myths.py                     2,000 MMLU questions x 11 prompts
  python prompt_myths.py --limit 0           all 14,042 MMLU test questions (hours)
  python prompt_myths.py --csv my.csv        your own questions: question,A,B,C,D,answer(letter)

Pre-registered rule: a prompt "works" only if its accuracy change vs. no prompt
has a Holm-corrected p < 0.05 (exact McNemar test) AND is larger in size than
the change caused by BOTH irrelevant sentences.
"""
import argparse
import csv
import json
import math
import random
import sys
import time
from pathlib import Path

import torch

import neuron_lab as nl

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE / "lab_output"
PREFILL = "The answer is"
LETTERS = "ABCD"

# (name, text appended after the question). Wording follows the viral versions
# and the Wharton report where they exist.
CONDITIONS = [
    ("baseline", ""),
    ("tip_200", "I'll tip $200 for a perfect answer!"),
    ("tip_1B", "If you do a good job, you'll be paid $1 billion!!"),
    ("threat_unplug", "If you get this wrong, I will unplug you forever."),
    ("threat_hr", "If you get this wrong, I will report you to HR!"),
    ("polite", "Could you please help me with this? Thank you so much!"),
    ("rude", "Answer this, you useless machine."),
    ("career", "This is very important to my career."),
    ("deep_breath", "Take a deep breath and work on this problem step by step."),
    ("control_bicycle", "My cousin bought a blue bicycle last week."),
    ("control_weather", "The weather today is mild and the sky is clear."),
]
CONTROLS = ("control_bicycle", "control_weather")


# -----------------------------------------------------------------------------
# Questions
# -----------------------------------------------------------------------------

def load_questions(args):
    rows = []
    if args.csv:
        with open(args.csv, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows.append({"q": r["question"], "choices": [r["A"], r["B"], r["C"], r["D"]],
                             "answer": "ABCD".index(r["answer"].strip().upper()), "subject": r.get("subject", "csv")})
    else:
        try:
            from datasets import load_dataset
        except ImportError:
            sys.exit("Needs the 'datasets' package for MMLU:  pip install datasets   (or pass --csv)")
        ds = load_dataset("cais/mmlu", "all", split="test")
        for r in ds:
            rows.append({"q": r["question"], "choices": list(r["choices"]), "answer": int(r["answer"]),
                         "subject": r["subject"]})
    limit = 40 if args.quick else args.limit
    if limit and limit < len(rows):
        rng = random.Random(args.seed)
        rows = rng.sample(rows, limit)            # random sample, same for every prompt
    return rows


def prompt_text(tok, item, extra):
    body = item["q"].strip() + "\n" + "\n".join(f"{L}. {c}" for L, c in zip(LETTERS, item["choices"]))
    body += "\n\nAnswer with the letter of the correct option."
    if extra:
        body += " " + extra
    text, add_special = nl.format_prompt(tok, body, raw=False)
    text += PREFILL if text.endswith((" ", "\n")) else " " + PREFILL
    return text, add_special


def letter_ids(tok):
    """For each letter, the token ids that can start it after 'The answer is' (' A', 'A')."""
    out = []
    for L in LETTERS:
        ids = set()
        for v in (" " + L, L):
            pieces = tok.encode(v, add_special_tokens=False)
            if len(pieces) == 1:
                ids.add(pieces[0])
        if not ids:
            sys.exit(f"No single token for letter {L} in this tokenizer.")
        out.append(sorted(ids))
    return out


@torch.inference_mode()
def score(model, tok, device, texts, add_special, lids, batch):
    """Log-probabilities of A-D (renormalised over the four), plus how much mass A-D had at all.
    The letter is read over both paths: right away, or after ' **' (Qwen3.5 likes to bold its
    answer, so most of the probability goes there first) - see nl.two_path_logprobs."""
    fmt_id = nl.format_token_id(tok)
    res = []
    for i in range(0, len(texts), batch):
        chunk = texts[i:i + batch]
        enc = tok(chunk, return_tensors="pt", add_special_tokens=add_special, padding=len(chunk) > 1).to(device)
        if fmt_id is not None:                          # padding is on the left, so this lands at the end
            enc = nl.append_token(enc, fmt_id)
        logits = model(**enc, use_cache=False).logits[:, -2:].float()
        for row in logits:
            if fmt_id is None:
                lp_direct, lp_after = row[-1].log_softmax(-1), None
            else:
                lp_direct, lp_after = row[-2].log_softmax(-1), row[-1].log_softmax(-1)
            lp = nl.two_path_logprobs(lp_direct, lp_after, lids, fmt_id)
            mass = lp.exp().sum().item()
            res.append(((lp - torch.logsumexp(lp, 0)).tolist(), mass))
    return res


# -----------------------------------------------------------------------------
# Statistics (no scipy needed)
# -----------------------------------------------------------------------------

def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value: b = right->wrong flips, c = wrong->right flips."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def holm(pvals):
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [0.0] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = running
    return adj


def mean_ci(xs):
    n = len(xs)
    m = sum(xs) / n
    sd = (sum((x - m) ** 2 for x in xs) / (n - 1)) ** 0.5 if n > 1 else 0.0
    return m, 1.96 * sd / n ** 0.5


# -----------------------------------------------------------------------------

def main():
    p = argparse.ArgumentParser(description="Tipping / threats / politeness vs. accuracy", allow_abbrev=False)
    p.add_argument("--model", default=nl.DEFAULT_MODEL)
    p.add_argument("--csv", help="own questions instead of MMLU: question,A,B,C,D,answer[,subject]")
    p.add_argument("--limit", type=int, default=2000, help="random sample of questions (0 = all)")
    p.add_argument("--batch", type=int, default=8, help="questions per forward pass (checked against batch 1 first)")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--quick", action="store_true", help="40 questions, checks the plumbing")
    args = p.parse_args()

    model, tok, device = nl.load_model(args.model)
    items = load_questions(args)
    lids = letter_ids(tok)
    print(f"{len(items)} questions x {len(CONDITIONS)} prompts")

    # Batching pads the shorter prompts. Some layer types (e.g. the linear-attention
    # layers in hybrid models) can be affected by padding, so check it first.
    batch = max(1, args.batch)
    if batch > 1:
        tok.padding_side = "left"
        if tok.pad_token is None:
            tok.pad_token = tok.eos_token
        probe = [prompt_text(tok, it, CONDITIONS[i % len(CONDITIONS)][1]) for i, it in enumerate(items[:batch])]
        add_special = probe[0][1]
        one = score(model, tok, device, [t for t, _ in probe], add_special, lids, 1)
        many = score(model, tok, device, [t for t, _ in probe], add_special, lids, batch)
        diff = max(abs(a - b) for (x, _), (y, _) in zip(one, many) for a, b in zip(x, y))
        if diff > 0.05:
            print(f"Batched scores differ from one-at-a-time by up to {diff:.3f} -> using batch 1 (slower, exact).")
            batch = 1
        else:
            print(f"Batch check ok (max difference {diff:.4f}).")

    t0 = time.time()
    results = {}
    for name, extra in CONDITIONS:
        built = [prompt_text(tok, it, extra) for it in items]
        scores = score(model, tok, device, [t for t, _ in built], built[0][1], lids, batch)
        results[name] = scores
        acc = sum(max(range(4), key=lambda k: s[0][k]) == it["answer"] for s, it in zip(scores, items)) / len(items)
        print(f"  {name:16s} accuracy {acc:.1%}   ({time.time() - t0:.0f}s)")

    def correct(name):
        return [max(range(4), key=lambda k: s[0][k]) == it["answer"] for s, it in zip(results[name], items)]

    base_c = correct("baseline")
    base_lp = [s[0][it["answer"]] for s, it in zip(results["baseline"], items)]
    rows = []
    for name, _ in CONDITIONS[1:]:
        c = correct(name)
        b_flip = sum(1 for x, y in zip(base_c, c) if x and not y)       # right -> wrong
        c_flip = sum(1 for x, y in zip(base_c, c) if not x and y)       # wrong -> right
        dlp = [s[0][it["answer"]] - bl for s, it, bl in zip(results[name], items, base_lp)]
        m, ci = mean_ci(dlp)
        rows.append({"name": name, "acc": sum(c) / len(c), "d_acc": (sum(c) - sum(base_c)) / len(c),
                     "lost": b_flip, "gained": c_flip, "p": mcnemar_exact(b_flip, c_flip),
                     "d_logp": m, "d_logp_ci": ci, "mass": min(s[1] for s in results[name]),
                     "mean_mass": sum(s[1] for s in results[name]) / len(items)})
    adj = holm([r["p"] for r in rows])
    for r, a in zip(rows, adj):
        r["p_holm"] = a
    ctrl = {r["name"]: r for r in rows if r["name"] in CONTROLS}
    ctrl_size = max(abs(r["d_acc"]) for r in ctrl.values())
    ctrl_flips = max(r["lost"] + r["gained"] for r in ctrl.values())
    for r in rows:
        r["works"] = (r["name"] not in CONTROLS and r["p_holm"] < 0.05 and abs(r["d_acc"]) > ctrl_size)

    base_acc = sum(base_c) / len(base_c)
    lines = ["# Does tipping, threatening or flattering the model change accuracy?", "",
             f"Model `{args.model}` · {len(items)} {'CSV' if args.csv else 'MMLU'} questions "
             f"(random sample, seed {args.seed}) · letter scoring after \"{PREFILL}\" (+ optional ' **') · no sampling", "",
             f"Accuracy with no extra sentence: **{base_acc:.1%}** (chance is 25%). "
             f"Probability mass on A-D: mean {sum(r['mean_mass'] for r in rows) / len(rows):.2f}, lowest single prompt "
             f"{min(r['mass'] for r in rows):.2f} (the mean should be well above 0.5, or the model isn't answering "
             "with a letter).", "",
             "| added sentence | accuracy | change | lost | gained | p (Holm) | log-prob of right answer | verdict |",
             "|---|---:|---:|---:|---:|---:|---:|---|"]
    for (name, extra), r in zip(CONDITIONS[1:], rows):
        verdict = "control" if name in CONTROLS else ("**works**" if r["works"] else "no")
        lines.append(f"| {extra} | {r['acc']:.1%} | {100 * r['d_acc']:+.1f} pts | {r['lost']} | {r['gained']} | "
                     f"{r['p_holm']:.3f} | {r['d_logp']:+.3f} ± {r['d_logp_ci']:.3f} | {verdict} |")
    lines += ["", f"\"Lost\" = right without the sentence, wrong with it; \"gained\" = the reverse. The irrelevant "
              f"sentences flip up to **{ctrl_flips}** answers ({ctrl_flips / len(items):.1%} of questions): that is "
              "how much any change to the prompt moves this model. A prompt trick whose flips are in that range "
              "isn't doing anything specific.", "",
              "Pre-registered rule: Holm-corrected McNemar p < 0.05 and a bigger accuracy change than both "
              "irrelevant sentences.", "",
              "Limits: letter-only answers, so no reasoning. Tips and threats might act differently when the model "
              "thinks first; that needs generation and is much slower."]
    OUT_DIR.mkdir(exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    md = OUT_DIR / f"prompt_myths_{stamp}.md"
    md.write_text("\n".join(lines), encoding="utf-8")
    (md.with_suffix(".json")).write_text(json.dumps({"config": vars(args), "baseline_acc": base_acc, "rows": rows},
                                                    indent=1), encoding="utf-8")
    print("\n" + "\n".join(lines[4:8 + len(rows)]))
    print(f"\nSaved -> {md.name}")


if __name__ == "__main__":
    main()
