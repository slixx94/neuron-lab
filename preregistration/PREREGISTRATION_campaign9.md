# Campaign 9 - pre-registration (26 Dec 2026, before the first job on the PC)

**Questions**
1. When the model writes "dem" or "den" after a verb, does it use the case direction of campaign 8, and does anything else at that word
   carry the case too?
2. Is that direction about *case*, or only about "this verb takes the dative"? After "auf" and "in" the case depends on the meaning, not on
   the word: "I hop around on the roof" -> "Ich hüpfe auf **dem** Dach", "I hop onto the roof" -> "Ich hüpfe auf **das** Dach".
   Is it the same signal there?

**What campaign 8 already answered.** Pushing by strength 1 is on average the same as moving a sentence to the other side's value. In layers
16 and 20 that already changed the case. So a YES for "only the case position" below is expected there. New are the test of
everything else, the values of single sentence pairs, and question 2.

**Known work:** the swap test follows "Does the Model Use the Feature?" (arXiv 2610.07270), which separates "a push works" from "the model uses it"
by writing in natural values from a partner sentence. No work that does this for German case was found (several searches, not a full review).

## Set-up (case_use.py)
- Prompt, start of the answer and decoding as in campaign 8: translation with the noun's gender given, thinking off, most likely word, no batching.
- **Pairs.** Two sentences with the same subject and noun that need different cases. 120 verb pairs ("Ich winke dem Maler" / "Ich rette den Maler")
  and 120 auf/in pairs. The two answers of an auf/in pair start with exactly the same German words. "in" is used only with feminines and plurals,
  because "in dem" becomes "im". 20 verbs new against campaign 8, 10 movement verbs, new nouns; masculine, feminine, neuter, plural.
- **Swap.** Nothing is pushed by a chosen strength. At the last word before the article, after one layer, the state gets the partner's own value.
  All later words are untouched.

| Name | What is swapped |
|---|---|
| full | the whole state |
| home | only the position along the case direction of its own kind: V for verb pairs, P for auf/in pairs |
| rest | everything except that position |
| away | only the position along the *other* kind's direction |
| push | the other kind's direction, moved as far as in *home* (more than its natural value; reported, no verdict) |
| mix | control, as long as *home*: a direction from the same training data that changes the verb but not the case (8 versions) |

- **V** is the masculine direction of campaign 8, unchanged. **P** is built the same way from 48 auf-pairs with 6 other movement verbs and 8 other
  nouns, all masculine. The control replaces the plain random direction, because it is the harder test (it switched up to 11 % in campaign 8b).
- Layers 12, 16, 20 and 22 of 24, fixed in advance. Second model: Qwen3.5-0.8B with its own directions.

## Rules (campaign9_analysis.py, applied unchanged)
Only pairs count in which both sentences are right without a swap. Both directions of each pair are pooled (dative -> accusative and back);
they are also shown separately. Two measures, always minus the control:
(A) share of sentences written in the partner's case, article AND noun form; (B) how much of the natural gap in log P(dative article) - log P(accusative
article) between the two partners is closed. Intervals: 98.75 % bootstrap over verb groups and nouns (95 % divided over four layers).

| Label | Both A and B must have |
|---|---|
| **YES** | at least 50 %, and the interval above 25 % |
| **NO** | the whole interval below 25 % |
| **PARTLY** | neither of these, but the interval above 0 |
| inconclusive | everything else |

**Verdict 1 (verb pairs, per model)**
- USED, AND NOTHING ELSE AT THIS WORD CARRIES THE CASE: *home* YES and *rest* NO in the same layer, at least one layer.
- USED, BUT NOT ALONE: *home* YES in at least one layer, and *rest* YES or PARTLY in all of those.
- NOT USED: *home* NO in every testable layer. Otherwise inconclusive, or "used, unclear whether alone".

**Verdict 2 (per model, for each layer that is testable for both kinds)**, from *away* on verb pairs and *away* on auf/in pairs:
SHARED if both are YES, SEPARATE if both are NO, PARTLY SHARED if both are YES or PARTLY, otherwise unclear.

## Validity
- A layer is testable for a kind only if *full* writes the partner's case in at least 50 % of the sentences, at least 80 % of these answers are intact,
  and the control switches at most 25 %. (Campaign 8 allowed 10 % for a plain random push. This control is harder, and it is subtracted anyway.)
- A kind is testable only with at least 40 counting pairs and at least half of its pairs.
- No time limit is planned. If the run has to be stopped, finished pairs count; the order is balanced.

## What a result would not show
- "Used" is about one word position, one direction per layer and this prompt. "Nothing else carries it" does not cover earlier words, which later layers can still read.
- SEPARATE would mean that the direction of campaign 8 is about verbs that take the dative, not about case in general. Campaign 8's verdict (more
  than one word) would stand, but its short form "the push changes the case" would need that limit.
- SEPARATE could also come from the different last words (a verb against "auf"). The test can't tell these two apart.
- Definite articles, two small models of one family, greedy decoding. No free text is judged, so there is no blind rating.

## Known before the start
- **Without a swap** (another computer, 75 of the 240 test pairs per model at most): both sentences right in 42 of 43 pairs on the 2B and 62 of 75 on the
  0.8B. Before that, about 45 candidate verbs were tried. Verbs and nouns the models got wrong were replaced.
- **With a swap, training sentences only** (8 sentences per kind and model, only *full* and *mix*): on verb pairs *full* works in every layer (7 or 8 of 8).
  On auf/in pairs it switches 0-1 of 8 in layer 12, 3-4 in layer 16, 6-7 in layer 20 and 8 in layer 22. So the word "auf" gets the case only late, and
  **question 2 can probably be answered only in layers 20 and 22**. The control switched 0 of 8 on the 2B and up to 2 of 8 on the 0.8B (verb pairs).
- **V and P were compared** (training sentences): similarity about 0 to 0.1 in layers 12 and 16, 0.32-0.35 in layer 20 and 0.47-0.49 in layer 22. They are
  far from identical, so a full YES for *away* is unlikely; SEPARATE or PARTLY SHARED is my guess. The masculine and the plural direction of campaign 8 had 0.96-1.00.
  Layer 8 was replaced by layer 22 after seeing this.
- *home*, *rest*, *away* and *push* have not been run on any sentence of a real model.
- The analysis gave the intended verdicts on six invented data sets. Stopping and continuing was tested on a tiny model.

## Running time
About 3 hours for both models at 0.49 s per answer (at most 24,000 answers). A 3D animation is possible afterwards; it needs a few extra minutes of GPU time.
