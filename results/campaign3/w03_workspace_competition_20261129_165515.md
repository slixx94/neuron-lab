# Competition test (Qwen/Qwen3.5-2B: 'space' × 'drama', injected at L8, read at L23)

Probe change at the last position, shown as space / drama, averaged over 8 prompts:

| space \ drama | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| 0 | +0.00 / +0.00 | +1.53 / +3.85 | +2.79 / +7.25 | +3.15 / +8.62 |
| 2 | +7.59 / +1.81 | +7.66 / +4.17 | +7.13 / +5.73 | +6.97 / +7.80 |
| 4 | +6.86 / +1.56 | +7.66 / +3.01 | +8.44 / +4.41 | +7.92 / +5.59 |
| 6 | +8.58 / +1.62 | +8.80 / +2.77 | +8.35 / +3.53 | +7.54 / +3.88 |

Interaction = Δ(both) − Δ(self alone) − Δ(other alone), averaged per prompt, t across prompts. Relative = interaction as a share of the solo effect. Negative = suppression. The random partner separates real competition from generic saturation (big pushes always add up sub-linearly).

| readout | mean interaction | relative | t |
|---|---:|---:|---:|
| space probe, partner drama | -2.338 | -30% | -6.1 |
| drama probe, partner space | -3.694 | -56% | -5.6 |
| space probe, partner RANDOM (control) | -0.546 | -7% | -2.0 |
| space output words | -3.510 | -43% | -8.7 |
| drama output words | -0.430 | -15% | -0.5 |

**Verdict:** **Competition: each concept suppresses the other beyond additivity, more than a random partner does.**
