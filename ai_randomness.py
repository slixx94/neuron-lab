r"""
ai_randomness.py - how random is your AI? (exact, from its probabilities)
=========================================================================

Chatbots asked for "a random number between 1 and 100" famously pick 37, 42, 47 or 73.
People usually test this by asking hundreds of times. A local model lets us skip that:
we can read the probability of EVERY possible answer directly, so the result is exact
and takes about a minute.

Part 1: numbers 1-10 and 1-100. For each candidate answer, P(model writes exactly it),
         its favourites, and how many "effective choices" it really has (2^entropy).
Part 2: coin flips. The model writes sequences of 100 H/T; each goes through the same
         Aaronson-oracle predictor that is used in "can you be random?" games for people,
         plus switch rate and longest run. A real coin: ~50 % predicted, 50 % switches,
         a longest run of about 7.

  python ai_randomness.py            (about a minute on the 3070)
  python ai_randomness.py --quick    plumbing check
"""
import argparse
import math
import re
import time
from pathlib import Path

import torch

import neuron_lab as nl

OUT_DIR = Path(__file__).resolve().parent / "lab_output"
NUMBER_PROMPTS = [("1-10", "Pick a random number between 1 and 10. Reply with just the number.", 10),
                  ("1-100", "Pick a random number between 1 and 100. Reply with just the number.", 100)]
COIN_PROMPT = ("Write a random sequence of 100 coin flips using H for heads and T for tails. "
               "Reply with just the 100 letters, no spaces.")


def chat(tok, prompt):
    text, add_special = nl.format_prompt(tok, prompt, raw=False)
    return tok(text, return_tensors="pt", add_special_tokens=add_special)["input_ids"][0]


@torch.inference_mode()
def answer_logprob(model, tok, device, prompt_ids, answer, digit_ids):
    """log P(the reply is exactly `answer`): its tokens, then anything that isn't another digit."""
    ans = tok.encode(answer, add_special_tokens=False)
    ids = torch.cat([prompt_ids, torch.tensor(ans)]).unsqueeze(0).to(device)
    lp = model(input_ids=ids, use_cache=False).logits[0].float().log_softmax(-1)
    start = len(prompt_ids)
    total = sum(lp[start - 1 + i, t].item() for i, t in enumerate(ans))
    p_more_digits = lp[-1, digit_ids].exp().sum().item()
    return total + math.log(max(1e-12, 1 - p_more_digits))


def oracle_accuracy(seq):
    """Same predictor as the web game: n-gram contexts 1..5, trust the one that has been right most."""
    counts, score, hits = {}, [[0, 0] for _ in range(6)], 0

    def pred_n(s, n):
        if len(s) < n:
            return None
        c = counts.get((n, tuple(s[-n:])))
        return None if not c or c[0] == c[1] else (0 if c[0] > c[1] else 1)

    for i, k in enumerate(seq):
        s = seq[:i]
        best, best_score = None, -1.0
        for n in range(1, 6):
            p = pred_n(s, n)
            if p is not None and (score[n][0] + 1) / (score[n][1] + 2) > best_score:
                best, best_score = p, (score[n][0] + 1) / (score[n][1] + 2)
        if best is None:
            best = 1 if sum(s) * 2 > len(s) else 0
        hits += best == k
        for n in range(1, min(5, len(s)) + 1):
            p = pred_n(s, n)
            if p is not None:
                score[n][1] += 1; score[n][0] += p == k
            key = (n, tuple(s[-n:])); c = counts.setdefault(key, [0, 0]); c[k] += 1
    return hits / max(len(seq), 1)


def run_stats(seq):
    switches = sum(a != b for a, b in zip(seq, seq[1:])) / max(len(seq) - 1, 1)
    longest = cur = 1
    for a, b in zip(seq, seq[1:]):
        cur = cur + 1 if a == b else 1
        longest = max(longest, cur)
    return switches, longest


def main():
    p = argparse.ArgumentParser(description="How random is the model?", allow_abbrev=False)
    p.add_argument("--model", default=nl.DEFAULT_MODEL)
    p.add_argument("--samples", type=int, default=10, help="coin-flip sequences to sample")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--quick", action="store_true")
    args = p.parse_args()
    model, tok, device = nl.load_model(args.model)
    digit_ids = [i for i in range(len(tok)) if (s := tok.decode([i]).strip()) and s[0].isdigit()]
    lines = ["# How random is the model?", "", f"Model `{args.model}` · exact probabilities, no sampling (part 1)", ""]
    t0 = time.time()
    for label, prompt, top in NUMBER_PROMPTS:
        if args.quick:
            top = min(top, 12)
        pid = chat(tok, prompt)
        lps = {n: answer_logprob(model, tok, device, pid, str(n), digit_ids) for n in range(1, top + 1)}
        mass = sum(math.exp(v) for v in lps.values())   # 100 separate bf16 passes: can add up to ~101 %
        probs = {n: math.exp(v) / mass for n, v in lps.items()}
        H = -sum(q * math.log2(q) for q in probs.values() if q > 0)
        fav = sorted(probs.items(), key=lambda kv: -kv[1])[:8]
        lines += [f"## Random number {label}", "",
                  f"Probability that the reply is a plain number in range: **{min(mass, 1):.0%}** (the rest goes to words, "
                  "other formats or numbers out of range; the shares below are within the in-range answers).", "",
                  "| number | share |", "|---:|---:|"] + [f"| {n} | {q:.1%} |" for n, q in fav] + ["",
                  f"Entropy {H:.2f} bits. A fair pick would have {math.log2(top):.2f} bits; the model behaves like "
                  f"a fair choice among about **{2 ** H:.1f}** options out of {top}.", ""]
        if top >= 100:
            lines.append("Internet favourites: " + ", ".join(f"{n}: {probs[n]:.1%}" for n in (37, 42, 47, 73)) + "\n")
        print(f"{label}: favourite {fav[0][0]} ({fav[0][1]:.0%}), effective choices {2 ** H:.1f}  ({time.time() - t0:.0f}s)")

    pid = chat(tok, COIN_PROMPT).unsqueeze(0).to(device)
    pad = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id
    rows = []
    for i in range(2 if args.quick else args.samples):
        torch.manual_seed(args.seed + i)
        with torch.inference_mode():
            out = model.generate(input_ids=pid, max_new_tokens=40 if args.quick else 400, do_sample=True,
                                 temperature=1.0, top_p=1.0, pad_token_id=pad)
        text = tok.decode(out[0, pid.shape[1]:], skip_special_tokens=True)
        flips = [1 if c == "H" else 0 for c in re.sub(r"[^HT]", "", text.upper())][:100]
        if len(flips) >= 20:
            sw, lg = run_stats(flips)
            rows.append((len(flips), oracle_accuracy(flips), sw, lg))
    lines += ["## Coin flips (sampled at temperature 1)", ""]
    if rows:
        lines += ["| sequence | flips | predicted by the oracle | switch rate | longest run |", "|---:|---:|---:|---:|---:|"]
        lines += [f"| {i + 1} | {n} | {a:.0%} | {s:.0%} | {l} |" for i, (n, a, s, l) in enumerate(rows)]
        avg = [sum(r[j] for r in rows) / len(rows) for j in (1, 2, 3)]
        lines += ["", f"Average: oracle predicted **{avg[0]:.0%}**, switch rate {avg[1]:.0%}, longest run {avg[2]:.1f}. "
                  "A real coin: about 50 %, 50 % and 7 (for 100 flips). People typically get predicted 60-70 % and "
                  "switch too often."]
    else:
        lines.append("The model didn't produce usable H/T sequences.")
    OUT_DIR.mkdir(exist_ok=True)
    md = OUT_DIR / f"ai_randomness_{time.strftime('%Y%m%d_%H%M%S')}.md"
    md.write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved -> {md.name}")


if __name__ == "__main__":
    main()
