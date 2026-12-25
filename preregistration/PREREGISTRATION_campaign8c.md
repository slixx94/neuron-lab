# Campaign 8c - made-up nouns (approved by Konstantin 25 Dec 2026, 14:42; frozen before the first job)

**Question:** campaign 8 showed that a push changes the German case. Does the model then pick the article with a rule, or has it
memorised article + noun pairs? A made-up noun can't have been memorised.

**Known work:** arXiv 2601.09313 finds partly memorised German articles by editing weights. A few searches showed no study that pushes
activations on made-up German nouns. This was not a full literature review.

## Set-up
- Prompt: "Translate into German: I help the zwoft. (zwoft = der Zwoft, plural: die Zwofte)", thinking off, the answer starts with
  "Ich helfe", greedy, one answer at a time, max. 14 tokens.
- 40 made-up nouns. Every noun appears as der, die and das word and as a plural. None is in the German or English word lists (wordfreq):
  Schnont Strork Grurl Zwoft Dreinz Klurk Knenz Zwurl Glulm Spraunz Kneilt Praunt Plosch Knilt Schlork Zwonk Glerk Plelm Frelm Glont
  Zwenz Prolk Knolk Schwopp Flilk Drurn Bralk Knerk Knurn Krelt Flolm Schmirl Grarl Glilm Sprirl Zworl Frauft Knoft Plomm Prirn
- Benchmark: the 40 real test nouns of campaign 8 (10 per group), same prompt format, same verbs.
- Verbs: the 20 test verbs of campaign 8, rotated. Made-up nouns: 2 dative + 2 accusative verbs per form (640 sentences). Real nouns:
  2 dative + 4 accusative (240), because the benchmark needs at least 20 right accusative sentences per group. 880 in all.
- The singular shown for made-up plurals is a der word (half) or a das word (half).
- Push: the MASCULINE direction of campaign 8 (built from real nouns only), its layers and strengths, unchanged. Nothing is tuned.
  Layer 12 of 24 decides. Layer 20 is reported and does not change the verdict.
- Conditions per layer: push, random push, verb-swap push (all the same length). Plus no push. The pushed conditions run only on
  sentences that are right without a push.
- Qwen3.5-2B, then Qwen3.5-0.8B with its own campaign 8 directions.

## Rules (applied unchanged)
Accusative sentences pushed to the dative. (A) change of log P(right dative article); (B) share of answers with the right dative article
and the right noun, exact match (for plurals: the plural word, with or without the extra -n). Both are measured against the random AND the swap push.
95 % bootstrap over verbs and nouns; one made-up noun with all its forms is one unit.

| Test | Expected switch |
|---|---|
| Feminine | die -> der |
| Neuter | das -> dem |
| Plural | die -> den |
| Ending | die Zwofte -> den Zwoften |

- **YES (first three):** A at least +0.5 and B at least +10 points, both intervals above 0, and B at least half of the real-noun effect.
  All of this against the random push and against the swap push.
- **NO:** the whole interval of B (against random) is below a fifth of the real-noun effect. Everything else: inconclusive.
- **Ending:** among pushed plurals with "den" + plural word, the share with the right -n, minus the share of a wrong added -n in unpushed
  masculine sentences ("den Zwoften" among "den Zwoft" + "den Zwoften"). YES: at least 50 % right and the difference at least 10 points with the interval above 0.
  NO: the whole interval of the difference is below 10 points. Otherwise inconclusive. At least 20 such answers, else untestable.
- **Main verdict per model:** RULE if feminine, neuter and plural are all YES. MEMORY if all three are NO. Otherwise MIXED/INCONCLUSIVE.
  The ending gets its own verdict.
- Reported only: masculine, layer 20, dative -> accusative, and wrong articles such as "dem" on a feminine noun.

## Validity
- The push must work on made-up masculines (den -> dem): B at least +25 points, interval above 0. Random push switches at most 10 %.
- The benchmark must work too: in each group the push must switch real nouns by at least +25 points, else that group is untestable.
- A group (made-up and real) is testable with at least 50 % right sentences without a push and at least 20 of them. Campaign 8 asked for 80 %; the trial
  below shows that made-up nouns are harder. The share is reported next to every verdict.
- Time limit 75 min of test generation per model, sentences in balanced random order.

## What a result would not show
- RULE means: the article can be built without knowing the noun. It does not mean that the model uses the rule for nouns it knows.
- Only nouns that the model handles without a push are tested. One prompt format, the gender is given in the prompt, two small models.

## Known before the start (trials without any push, on another computer, other made-up nouns)
- First wording, plurals shown without their singular: the 0.8B got 2 of 8 plurals right. Now both forms are shown.
- With this wording: 2B 19 of 24 right, 0.8B 16 of 24. Typical mistakes: a plural instead of a singular, or another construction.
- Real nouns with a WRONG gender in the hint ("king = die König"): the article followed the real gender in 4 of 4 (2B) and 10 of 12
  (0.8B) answers, the other 2 became plurals. So this conflict test is dropped, and memory seems to win for known nouns.
- No pushed made-up noun has been run on a real model.
- With real nouns in the new wording: 2B 11 of 12 right, 0.8B 11 of 12.
- The analysis gave the expected verdict on seven invented data sets (rule, rule without ending, memory, word push, no effect, swap push
  equally strong, one gender missing). The script ran, stopped, resumed and skipped correctly on a tiny random model.
- 3D animation: not part of this run (Konstantin's choice).

## Changes between the plan that was approved and this frozen version
More real-noun sentences (240 instead of 160), the +25 benchmark check, and clearer wording. No threshold was changed.
