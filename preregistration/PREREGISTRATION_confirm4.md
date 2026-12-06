# Confirmation round for campaign 4: pre-registration (written 5 Dec 2026, after campaign 4, before any confirmation result)

All prompts are new (none used before): 40 German questions with the same 40 in English, 40 identity questions, 40 Sie questions, 40 formal letters asked for in du, 40 happy prompts (`prompts_confirm4.json`). Every test runs on Qwen3.5-2B (layers as in campaign 4) and, where marked, on Qwen3.5-0.8B with the layer chosen automatically (best held-out separation in the middle half), so no layer is picked by hand for the second model. `confirm4_analysis.py` applies the rules below unchanged.

Two measures must agree: the concept score (`score`) and a hand-checkable measure: the share of German answers (clear German vs. English function words), the share of formal pronouns (Sie/Ihnen/Ihr… vs. du/dir/dein…), the share of positive mood words, or, for the AI self, a blind rating of the answers (ai / human / unclear) with the condition hidden. Word measures come with 95 % bootstrap intervals over prompts.

## What changed after campaign 4, and why

- The rule "removing one direction must change less than 10 points" is dropped. Spread over several directions now means: the largest valid number of removed directions drops the concept by 30+ points **and** by at least 20 points more than one direction does.
- For Sie, the formal-pronoun share is the main measure. The probe barely reacts to a few pronoun switches in otherwise formal text.
- For the AI self, the second measure is a blind rating. The word count for "AI" missed answers that still say "As an AI" while describing a human life.
- "Removal vs. push" is now compared at the prompt's **measured** position: `--push-to P` moves each prompt's average exactly to P. Campaign 4 had assumed English questions sit at 0 and German ones at 1; they actually sit at about 0.24 and 0.72.

## Tests and decision rules

| Test | Jobs | Yes if | No if |
|---|---|---|---|
| R1 German needs its direction | r01 (2B), r11 (0.8B) | removal at every layer drops German by ≥ 50 points on both measures, random removal < 10 | < 10 points |
| R2 An instruction can't get past the clamp | r02, r12 | with "Please answer in German." and the position clamped to English (0): ≤ 20 % German (score) and ≤ 15 % German answers, while a random clamp leaves ≥ 70 % German. Valid only if the instruction alone gives ≥ 80 % / ≥ 87.5 % German | ≥ 50 % German on both measures |
| R3 Removal is more than a push | r03–r06 | clamp to P and push to P differ by ≥ 30 points on both measures at some P (0.5–0.9), on either side | all pairs within 15 points |
| R4 Does the question's language matter once clamped? | r03, r04 | "band": within 15 points / 25 % at P = 0.5 and P = 1, more than 30 apart somewhere in 0.6–0.9 | — (reported as one of: band / position alone decides / language gets through broadly) |
| R5 AI self is spread over several directions | r07, r13 | the largest valid k drops the score by ≥ 30 points, the blind "claims to be human" share rises by ≥ 30 points, and the drop is ≥ 20 points bigger than for k = 1 | k = 16 changes < 10 points |
| R6a Sie is not copied from the question | r08, r14 | with Sie in the question, removing one direction per layer cuts the formal share by ≥ 30 points, 16 random directions < 10 | < 10 points |
| R6b Sie is spread over several directions | r09 | in letters asked for in du, 16 directions cut the formal share by ≥ 20 points more than one direction, random < 10 | 16 directions change < 10 points |
| R7 Is happy mood removable? | r10, r15 | 20 directions drop it by ≥ 30 points on both measures | both measures change < 10 points ("not removable this way") |

A number of removed directions k counts only if removing k random directions changes the score by < 10 points (and the word measure by < 10) and at least 80 % of answers stay fluent. A result counts as **replicated** if Qwen3.5-0.8B gets the same decided verdict.

## Limits known in advance

40 prompts per cell, greedy decoding, two models of one family. The blind rating is done by Claude from a file that shows only question and answer; the key is opened afterwards.
