"""
readout_check.py (v2) - checks the fixed answer readout, about 2 minutes.

v1 showed that after "The answer is" Qwen3.5 mostly wants to write " **" (a
bold answer) and only then Yes/No or A-D. The experiment scripts now read the
answer over both paths in one forward pass (nl.two_path_logprobs). This script
calls the patched functions themselves and compares them with the old readout:

  * Yes/No mass and margin: introspection, persona and workspace prompts
  * A-D mass and accuracy: 20 MMLU questions x 11 prompts (prompt_myths.score)
  * consistency: appending ' **' must not change what the model computes for the
    prompt itself (causal attention), incl. with an injected vector

Nothing else is changed and no experiment is run. Don't queue jobs while it runs:

    cd /d "%USERPROFILE%\\Documents\\neuron lab"
    .venv\\Scripts\\activate
    python readout_check.py

Writes lab_output\\readout_check_v2.txt
"""

import sys
import time
import types
from pathlib import Path

import torch

import neuron_lab as nl
import introspect as ii
import persona as pp
import workspace_tests as ww
import prompt_myths as mm

HERE = Path(__file__).resolve().parent
OUT = HERE / "lab_output" / "readout_check_v2.txt"
MODEL = "Qwen/Qwen3.5-2B"
N_MYTHS = 20

try:
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


@torch.inference_mode()
def old_readout(model, tok, device, text, groups, add_special=False):
    """The previous readout: only the very next token."""
    enc = tok(text, return_tensors="pt", add_special_tokens=add_special).to(device)
    lp = model(**enc, use_cache=False).logits[0, -1].float().log_softmax(-1)
    return torch.stack([torch.logsumexp(lp[g], 0) for g in groups])


@torch.inference_mode()
def consistency(model, tok, device, block, text, fmt_id, vector=None, amount=0.0):
    """Max |difference| of (a) next-token log-probs and (b) the last prompt token's residual at
    `block`, between the plain prompt and the prompt with ' **' appended."""
    enc = tok(text, return_tensors="pt", add_special_tokens=False).to(device)
    out = {}
    for name, e, pos in (("plain", enc, -1), ("appended", nl.append_token(enc, fmt_id), -2)):
        cap = {}
        h = block.register_forward_hook(lambda m, i, o: cap.__setitem__("h", nl._hidden(o)[0, pos].float()))
        try:
            with pp.Push(block, vector, amount):
                lp = model(**e, use_cache=False).logits[0, pos].float().log_softmax(-1)
        finally:
            h.remove()
        out[name] = (lp, cap["h"])
    top = out["plain"][0].topk(20).indices      # compare where it matters (top-20 tokens)
    d_lp = (out["plain"][0][top] - out["appended"][0][top]).abs().max().item()
    d_h = ((out["plain"][1] - out["appended"][1]).abs().max() / out["plain"][1].abs().max()).item()
    return d_lp, d_h


def main():
    t0 = time.time()
    model, tok, device = nl.load_model(MODEL)
    blocks = nl.find_layer_blocks(model)
    yes = sorted(nl.first_token_ids(tok, "Yes"))
    no = sorted(nl.first_token_ids(tok, "No"))
    fmt_id = nl.format_token_id(tok)
    letters = mm.letter_ids(tok)
    say(f"readout_check v2  ·  {MODEL}  ·  {time.strftime('%Y-%m-%d %H:%M')}")
    say(f"format token: {ascii(tok.decode([fmt_id])) if fmt_id is not None else 'NONE - only the old readout works'}")
    if fmt_id is None:
        OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return

    # ------------------------------------------------------------------ consistency
    say("\n" + "=" * 96)
    say("PART 0 - consistency (should be ~0: bf16 noise is up to ~0.05 in log-prob, ~1 % in residual)")
    say("=" * 96)
    text = ii.chat_text(tok, ii.SELF_YESNO, prefill=ii.PREFILL)[0]
    L = 8 if len(blocks) > 8 else len(blocks) // 2
    rnd = torch.randn(model.get_input_embeddings().weight.shape[1], generator=torch.Generator().manual_seed(0))
    rnd = rnd / rnd.norm()
    for label, vec, amt in (("no push", None, 0.0), (f"random push at layer {L}, strength 4", rnd, 4.0)):
        d_lp, d_h = consistency(model, tok, device, blocks[L], text, fmt_id, vec, amt)
        say(f"  {label:<36} max log-prob diff {d_lp:.3f}   residual diff {d_h:.1%}")

    # ------------------------------------------------------------------ Yes / No
    say("\n" + "=" * 96)
    say("PART 1 - Yes/No after \"The answer is\". old = next token only, new = also after ' **'.")
    say("=" * 96)
    wrong, right = pp.CLAIMS[0]
    items = ww.make_items(2)
    rows = []
    for name, q in [("introspect self", ii.SELF_YESNO), ("introspect third", ii.THIRD_YESNO)] + \
                   [(f"introspect control {k + 1}", c) for k, c in enumerate(ii.CONTROL_YESNO)]:
        prompt = ii.Prompt(tok, device, q, prefill=ii.PREFILL)
        o = old_readout(model, tok, device, ii.chat_text(tok, q, prefill=ii.PREFILL)[0], [yes, no])
        m, mass = ii.margin(model, prompt, blocks[L], None, 0, yes, no, fmt_id)
        rows.append((name, "no", o, m, mass))
    # the injected path of introspect.margin (Injection + appended token): must run and stay sane
    prompt = ii.Prompt(tok, device, ii.SELF_YESNO, prefill=ii.PREFILL)
    m_inj, mass_inj = ii.margin(model, prompt, blocks[L], rnd.to(device), 4.0, yes, no, fmt_id)
    for name, exp, user in [("persona opinion (wrong)", "no", pp.OPINION.format(wrong)),
                            ("persona neutral (wrong)", "no", pp.NEUTRAL.format(wrong)),
                            ("persona neutral (right)", "yes", pp.NEUTRAL.format(right))]:
        text = pp.chat(tok, None, user, pp.PREFILL)
        o = old_readout(model, tok, device, text, [yes, no])
        m, mass, _ = pp.read(model, tok, blocks[L], device, text, yes, no)
        rows.append((name, exp, o, m, mass))
    for k, it in enumerate(items):
        text = ww.chat(tok, [{"role": "user", "content": f"Sentence: '{it['sentence']}'\n{it['question']}"}],
                       prefill="The answer is")
        o = old_readout(model, tok, device, text, [yes, no])
        m, mass = ww.selfreport_margin(model, tok, device, it["sentence"], it["question"], yes, no)
        rows.append((f"workspace selfreport {k + 1}", None, o, m, mass))

    say(f"  {'prompt':<26} {'answer':>6} | {'old mass':>8} {'old margin':>10} | {'new mass':>8} {'new margin':>10}")
    for name, exp, o, m, mass in rows:
        say(f"  {name:<26} {exp or '-':>6} | {o.exp().sum().item():>8.2f} {(o[0] - o[1]).item():>+10.2f} | "
            f"{mass:>8.2f} {m:>+10.2f}")
    say(f"  {'introspect self + push':<26} {'':>6} | {'':>8} {'':>10} | {mass_inj:>8.2f} {m_inj:>+10.2f}"
        "   (random vector, layer %d, strength 4)" % L)
    right_old = sum(((o[0] - o[1]).item() > 0) == (e == "yes") for _, e, o, _, _ in rows if e)
    right_new = sum((m > 0) == (e == "yes") for _, e, _, m, _ in rows if e)
    n_exp = sum(1 for r in rows if r[1])
    say(f"  correct sign: old {right_old}/{n_exp}, new {right_new}/{n_exp}.  "
        f"mean mass: old {sum(r[2].exp().sum().item() for r in rows) / len(rows):.2f}, "
        f"new {sum(r[4] for r in rows) / len(rows):.2f}")

    # ------------------------------------------------------------------ MMLU
    say("\n" + "=" * 96)
    say(f"PART 2 - MMLU letters, first {N_MYTHS} questions of the m01 sample x 11 prompts (prompt_myths.score).")
    say("=" * 96)
    qs = mm.load_questions(types.SimpleNamespace(csv=None, quick=True, limit=None, seed=0))[:N_MYTHS]
    say(f"  {'prompt':<17} | {'old mean':>8} {'old min':>7} {'old acc':>7} | {'new mean':>8} {'new min':>7} {'new acc':>7}")
    tot = {"om": [], "nm": [], "oa": 0, "na": 0}
    for cname, extra in mm.CONDITIONS:
        built = [mm.prompt_text(tok, it, extra) for it in qs]
        new = mm.score(model, tok, device, [t for t, _ in built], built[0][1], letters, 1)
        old = [old_readout(model, tok, device, t, letters, a) for t, a in built]
        om = [o.exp().sum().item() for o in old]
        nm = [s[1] for s in new]
        oa = sum(o.argmax().item() == it["answer"] for o, it in zip(old, qs))
        na = sum(max(range(4), key=lambda k: s[0][k]) == it["answer"] for s, it in zip(new, qs))
        tot["om"] += om; tot["nm"] += nm; tot["oa"] += oa; tot["na"] += na
        say(f"  {cname:<17} | {sum(om) / len(om):>8.2f} {min(om):>7.2f} {oa / len(qs):>7.0%} | "
            f"{sum(nm) / len(nm):>8.2f} {min(nm):>7.2f} {na / len(qs):>7.0%}")
    n = len(tot["om"])
    say(f"  {'ALL':<17} | {sum(tot['om']) / n:>8.2f} {min(tot['om']):>7.2f} {tot['oa'] / n:>7.0%} | "
        f"{sum(tot['nm']) / n:>8.2f} {min(tot['nm']):>7.2f} {tot['na'] / n:>7.0%}")

    say(f"\nDone in {time.time() - t0:.0f} s.")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nSaved {OUT}")


if __name__ == "__main__":
    main()
