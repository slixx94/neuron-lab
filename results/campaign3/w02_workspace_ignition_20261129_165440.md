# Ignition test (Qwen/Qwen3.5-2B, concept 'space', injected at L6, one token)

Spread = share of (later position × later layer) cells where the concept probe is > 3 SD above baseline. 8 prompts, read at layers 7–23.

| strength | concept: spread | concept: mean z | concept: Δ log P(label) | random: spread | random: mean z |
|---:|---:|---:|---:|---:|---:|
| 0 | 0% | +0.01 | +0.00 | 0% | +0.01 |
| 0.5 | 0% | +0.03 | +0.08 | 0% | +0.01 |
| 1 | 0% | +0.06 | +0.13 | 0% | +0.01 |
| 1.5 | 0% | +0.10 | +0.21 | 0% | +0.00 |
| 2 | 0% | +0.14 | +0.28 | 0% | +0.00 |
| 2.5 | 0% | +0.18 | +0.40 | 0% | +0.00 |
| 3 | 0% | +0.22 | +0.50 | 0% | +0.00 |
| 3.5 | 0% | +0.25 | +0.63 | 0% | +0.00 |
| 4 | 0% | +0.27 | +0.75 | 0% | +0.00 |
| 4.5 | 0% | +0.29 | +0.80 | 0% | +0.00 |
| 5 | 1% | +0.31 | +0.88 | 0% | +0.00 |
| 5.5 | 1% | +0.32 | +0.92 | 0% | +0.00 |
| 6 | 1% | +0.33 | +1.03 | 0% | +0.01 |
| 6.5 | 0% | +0.35 | +1.11 | 0% | +0.01 |
| 7 | 0% | +0.36 | +1.20 | 0% | +0.01 |
| 7.5 | 0% | +0.37 | +1.31 | 0% | +0.01 |
| 8 | 0% | +0.38 | +1.39 | 0% | +0.01 |

**Verdict:** Sigmoid R² 1.00 vs. line R² 0.95; 10–90% rise over 8.7 strength units (midpoint 1.6). Concept beats random: no. **No ignition by the pre-registered rule: spread grows smoothly or not at all.**
