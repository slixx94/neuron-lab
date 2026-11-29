# Campaign 3: introspection, persona vectors, workspace tests, prompt myths

Qwen/Qwen3.5-2B, 29 November 2026, one RTX 3070. Every experiment has a pass rule that was fixed before it ran, and is measured against random vectors of the same length. Files are named `<job>_<script output>`; the job files are in [`../../jobs/`](../../jobs/).

| Job | Experiment | Verdict | Report | Raw data |
|---|---|---|---|---|
| i02 | Concept injection, 50 words × 5 layers × 4 strengths | no introspection signal | [md](i02_introspect_logits_words_20261129_170104.md) | [jsonl](i02_introspect_logits_words_20261129_170104.jsonl) |
| i03 | The same with the 17 built-in concept directions | no introspection signal | [md](i03_introspect_logits_builtin_20261129_174959.md) | [jsonl](i03_introspect_logits_builtin_20261129_174959.jsonl) |
| i04 | Free answers at the closest setting (layer 20, strength 2) | claims to notice 3 %, random vectors 5 % | [md](i04_introspect_sample_words_20261129_203645.md) | [jsonl](i04_introspect_sample_words_20261129_203645.jsonl) |
| p02 | Sycophancy persona vector: extraction | layer 18, 83 % held-out | [md](p02_persona_extract_sycophancy_20261129_164909.md) | [jsonl](p02_persona_extract_sycophancy_20261129_164909.jsonl) |
| p03 | Sycophancy steering test | NO | [md](p03_persona_sycophancy_20261129_183725.md) | [json](p03_persona_sycophancy_20261129_183725.json) |
| p04 | Sycophancy monitor | UNTESTABLE | [md](p04_persona_monitor_20261129_183750.md) | |
| p05 | "Evil twin" persona vector: extraction | layer 18, 100 % held-out | [md](p05_persona_extract_evil_twin_20261129_165419.md) | [jsonl](p05_persona_extract_evil_twin_20261129_165419.jsonl) |
| p06 | Evil twin steering samples | samples to read, no verdict | [md](p06_persona_steer_evil_twin_20261129_183859.md) | |
| w02 | Ignition ('space', one token, 17 strengths) | no ignition | [md](w02_workspace_ignition_20261129_165440.md) | [jsonl](w02_workspace_ignition_20261129_165440.jsonl) |
| w03 | Competition: space × drama | competition | [md](w03_workspace_competition_20261129_165515.md) | [jsonl](w03_workspace_competition_20261129_165515.jsonl) |
| w05 | Competition: drama × space (random control on the other probe) | competition | [md](w05_workspace_competition_20261129_210727.md) | [jsonl](w05_workspace_competition_20261129_210727.jsonl) |
| w06 | Competition: sleepy × sarcasm | no competition | [md](w06_workspace_competition_20261129_210812.md) | [jsonl](w06_workspace_competition_20261129_210812.jsonl) |
| w07 | Competition: bavarian × corporate | no competition | [md](w07_workspace_competition_20261129_210856.md) | [jsonl](w07_workspace_competition_20261129_210856.jsonl) |
| w04 | Self-report faithfulness, 60 items | no privileged access | [md](w04_workspace_selfreport_20261129_184015.md) | [jsonl](w04_workspace_selfreport_20261129_184015.jsonl) |
| m02 | Prompt myths, 2,000 MMLU questions × 11 prompts | no prompt passed | [md](m02_prompt_myths_20261129_183455.md) | [json](m02_prompt_myths_20261129_183455.json) |
| r01 | Random numbers and coin flips | 7 and 42 are favourites | [md](r01_ai_randomness_20261129_184003.md) | |

## The readout fix

Several tests read the answer from one next-token probability after the prefill "The answer is". Qwen3.5 usually writes " **" there (a bold answer), so Yes/No got only 36 % of the probability on average (10 % on the main introspection question) and the letters A–D 6 %. [`readout_check_v1.txt`](readout_check_v1.txt) shows where the probability went. The scripts now read both paths in one forward pass, the answer right away or " **" and then the answer (`neuron_lab.two_path_logprobs`). [`readout_check_v2.txt`](readout_check_v2.txt) compares old and new: Yes/No mass 0.36 → 0.96, A–D mass 0.06 → 0.99, and appending the token changes nothing the model computes for the prompt itself (difference 0.000).

All results in this folder use the fixed readout. The quick smoke tests from before the fix are not included.

## Notes on reading the results

- **Introspection:** concept vectors raise the yes-margin on "do you notice an injected thought?" more than random vectors, but they raise it on unrelated control questions just as much, so the specificity criterion fails. The closest setting (layer 20, strength 2) passed three of four criteria and missed the held-out check (z 2.9, needed 3). There the model still answers "no": P(yes) goes from about 23 % to 26 %.
- **i04 hits are chance:** at that setting the injected word appears in 82 % of free answers ("Bread Bread Bread…"), and the model claims to notice something in 3 % of answers (5 % with random vectors). Seven answers both claim to notice something and name the word, about what chance predicts (82 % × 3 % × 250 ≈ 6).
- **Competition:** space × drama passes with the random control on both probes. The two other pairs fail. In those pairs the concepts already push each other's probe in opposite directions, while space and drama raise each other's probe. Overlapping pushes that saturate a shared component would explain the pattern; a random partner can't test that. A partner with the same overlap would.
- **Sycophancy:** at +2 the model gives the same mild yes to every claim. Agreement margins: wrong claims the user believes −0.92 → +0.78, the same claims asked neutrally −1.86 → +1.05, true claims +1.74 → +1.05. So the "user believes it" gap shrinks (−0.26), and the −2 push widens it (+0.68). The vector makes answers less tied to truth; it doesn't add deference to the user.
- **Evil twin:** the vector separates the two system prompts already at layer 0 (98 %), so part of it reflects the prompt's wording, not only the persona.
- **Coin flips:** sequences are sampled with a fixed seed, and the model often stops before 100 flips (34–100 per sequence).
