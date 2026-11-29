# Competition test (Qwen/Qwen3.5-2B: 'drama' × 'space', injected at L8, read at L23)

Probe change at the last position, shown as drama / space, averaged over 8 prompts:

| drama \ space | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| 0 | +0.00 / +0.00 | +1.81 / +7.59 | +1.56 / +6.86 | +1.62 / +8.58 |
| 2 | +3.85 / +1.53 | +4.17 / +7.66 | +3.01 / +7.66 | +2.77 / +8.80 |
| 4 | +7.25 / +2.79 | +5.73 / +7.13 | +4.41 / +8.44 | +3.53 / +8.35 |
| 6 | +8.62 / +3.15 | +7.80 / +6.97 | +5.59 / +7.92 | +3.88 / +7.54 |

Interaction = Δ(both) − Δ(self alone) − Δ(other alone), averaged per prompt, t across prompts. Relative = interaction as a share of the solo effect. Negative = suppression. The random partner separates real competition from generic saturation (big pushes always add up sub-linearly).

| readout | mean interaction | relative | t |
|---|---:|---:|---:|
| drama probe, partner space | -3.694 | -56% | -5.6 |
| space probe, partner drama | -2.338 | -30% | -6.1 |
| drama probe, partner RANDOM (control) | -0.189 | -3% | -0.6 |
| drama output words | -0.430 | -15% | -0.5 |
| space output words | -3.510 | -43% | -8.7 |

**Verdict:** **Competition: each concept suppresses the other beyond additivity, more than a random partner does.**
