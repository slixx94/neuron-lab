# Competition test (Qwen/Qwen3.5-2B: 'sleepy' × 'sarcasm', injected at L8, read at L23)

Probe change at the last position, shown as sleepy / sarcasm, averaged over 8 prompts:

| sleepy \ sarcasm | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| 0 | +0.00 / +0.00 | -0.19 / +1.27 | -0.53 / +2.15 | -0.91 / +3.06 |
| 2 | +2.91 / -0.67 | +2.88 / +0.73 | +2.72 / +1.98 | +2.34 / +2.98 |
| 4 | +6.08 / -1.88 | +5.96 / -0.45 | +5.49 / +0.79 | +4.66 / +1.73 |
| 6 | +7.35 / -2.59 | +6.78 / -1.45 | +6.00 / -0.44 | +5.33 / +0.31 |

Interaction = Δ(both) − Δ(self alone) − Δ(other alone), averaged per prompt, t across prompts. Relative = interaction as a share of the solo effect. Negative = suppression. The random partner separates real competition from generic saturation (big pushes always add up sub-linearly).

| readout | mean interaction | relative | t |
|---|---:|---:|---:|
| sleepy probe, partner sarcasm | -0.217 | -4% | -3.3 |
| sarcasm probe, partner sleepy | +0.236 | +11% | +2.3 |
| sleepy probe, partner RANDOM (control) | +0.352 | +6% | +2.1 |
| sleepy output words | -0.731 | -11% | -2.5 |
| sarcasm output words | -0.462 | -38% | -2.0 |

**Verdict:** **No competition by the pre-registered rule** (needs t <= -3 and >= 20% suppression for both concepts, and clearly more than with a random partner of the same size).
