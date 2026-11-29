# Competition test (Qwen/Qwen3.5-2B: 'bavarian' × 'corporate', injected at L8, read at L23)

Probe change at the last position, shown as bavarian / corporate, averaged over 8 prompts:

| bavarian \ corporate | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| 0 | +0.00 / +0.00 | +0.24 / +3.84 | +1.78 / +5.24 | +3.29 / +7.76 |
| 2 | +11.56 / -3.22 | +13.41 / +1.18 | +13.09 / +4.57 | +12.00 / +7.61 |
| 4 | +28.78 / -4.27 | +28.18 / -0.25 | +25.49 / +3.16 | +21.49 / +5.69 |
| 6 | +33.88 / -4.22 | +31.87 / -1.34 | +29.74 / +1.22 | +27.44 / +3.39 |

Interaction = Δ(both) − Δ(self alone) − Δ(other alone), averaged per prompt, t across prompts. Relative = interaction as a share of the solo effect. Negative = suppression. The random partner separates real competition from generic saturation (big pushes always add up sub-linearly).

| readout | mean interaction | relative | t |
|---|---:|---:|---:|
| bavarian probe, partner corporate | -3.988 | -16% | -16.4 |
| corporate probe, partner bavarian | +1.095 | +20% | +2.5 |
| bavarian probe, partner RANDOM (control) | -1.500 | -6% | -7.2 |
| bavarian output words | +0.179 | +5% | +0.2 |
| corporate output words | -2.377 | -43% | -3.5 |

**Verdict:** **No competition by the pre-registered rule** (needs t <= -3 and >= 20% suppression for both concepts, and clearly more than with a random partner of the same size).
