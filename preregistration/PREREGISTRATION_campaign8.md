# Campaign 8 - pre-registration (25 Dec 2026, before the first job on the PC)

**Question:** when a push makes the model write a different German case, did it change the *case*, or only make one *word* more likely?
German separates the two: "den" is accusative in "den Mann" but dative in "den Kindern". A push from accusative to dative, built
only from masculine nouns (den -> dem), must RAISE "den" on plurals (die -> den) if it is about case. If it only trades the word
"den" for "dem", "den" does not rise there.

**Known work:** "Understanding or Memorizing? A Case Study of German Definite Articles in Language Models" (arXiv 2601.09313)
edits the weights of other models, finds partly memorised articles, and leaves plurals out. No pushes on activations, no Qwen.
Checked with two searches and a summary of that paper, not a full literature review.

## Set-up (case_steering.py)
- Prompt: "Translate into German: I help the man. (man = der Mann)", thinking off; the answer already starts with "Ich helfe".
  The next word is the article. Greedy (most likely word), max. 10 tokens, one answer at a time. The German nominative is given so that
  vocabulary mistakes don't count as case mistakes; it is the same for both cases.
- The push is added at ONE token, the last word before the article, after one layer. All later words are unpushed.
- Directions per layer: mean state in dative sentences minus mean state in accusative sentences (8 + 8 train verbs, 12 train nouns).
  One from masculine sentences, one from plural sentences, set to the same length. Random control: 8 random directions of that length.
- Layers fixed in advance: 8, 12, 16, 20 of 24. Strength (0.5, 1 or 2 times the difference) per layer is chosen by the script on
  32 masculine TRAIN sentences only: most switched sentences with at least 90 % intact answers, a tie goes to the weaker push. How a push
  carries over to other genders plays no part in the choice.
- Test: 1,056 new sentences. 20 new verbs x 10 new nouns x 4 groups (masculine, feminine, neuter, plural), plus 256 sentences with
  prepositions, from which no push is built. Conditions: no push; masculine, plural and random push, both ways, in each layer (25 in all).
- Second model: Qwen3.5-0.8B, its own directions and strengths, same sentences and rules.

## Rules (campaign8_analysis.py, applied unchanged)
Two measures, always push minus random push, only on sentences the model gets right without a push:
(A) change of log P(article of the pushed case); (B) share of sentences really written in the pushed case, article AND noun form
("den Kindern", not "den Kinder"). Intervals: 98.75 % bootstrap over verbs and nouns (95 % divided over four layers).

| Test | Sentences |
|---|---|
| **T1** masculine push -> dative | plurals that need accusative: does "den" go up? |
| **T2** plural push -> dative | masculines that need accusative: does "dem" go up? |
| T3 | feminines (die -> der) |
| T4 | the same after prepositions, plural + feminine |
| T5 | backwards: dative -> accusative on plurals (den -> die) |

- **YES:** A at least +0.5 with the interval above 0, and B at least +10 points with the interval above 0.
- **NO:** the whole interval of A below +0.5 and of B below +10 points. Everything else: inconclusive.
- **Main verdict per model:** CONFIRMED if T1 and T2 are both YES in the same layer, in at least one layer. DEBUNKED if both are NO in
  every testable layer. Otherwise inconclusive. T3-T5 are reported with their own verdicts and don't change the main one.

## Validity
- A layer is testable only if the masculine push works at home on new sentences (den -> dem in at least 25 points more sentences than
  the random push, interval above 0, at least 80 % intact answers) and the random push switches at most 10 % of all sentences.
- A test needs at least 80 % correct sentences without a push, and at least 20 of them.
- Time limit 3.6 h of test generation per model. Sentences are in a balanced random order; only finished ones count.

## What a result would not show
- CONFIRMED means: the push carries over between word forms. It can still be a "this verb takes the dative" signal that the grammar then
  reads, rather than case itself. T4 speaks to that only partly.
- One prompt format, definite articles, two small models of one family. No free text.
- No free text is judged, so there is no blind rating. "Written" is an exact word match and every answer is saved for checking by hand.

## Known before the start
- Unpushed trials on another computer, including some test sentences: without the noun hint both models made vocabulary mistakes, so the
  hint was added and two verbs were replaced (gehören, assistieren -> applaudieren, gefallen). After that 39 of 41 (2B) and 69 of 74
  (0.8B) were right.
- Pushed trial on the 0.8B only, 3 masculine TRAIN sentences: every strength from 1 to 4 switched den -> dem in all four layers. So the
  strengths were lowered from 1, 2, 4 to 0.5, 1, 2. No pushed plural, feminine, neuter or test sentence has been run on a real model.
- The analysis gave the right verdict on three invented data sets (case push, word push, no effect).
- 3D animation: not part of this run; Konstantin was told it is an option.

## Change of the time limit only (25 Dec 2026, 06:25, before any 0.8B answer on the PC)
With the PC busy an answer takes about 0.53 s instead of 0.44 s. To stay inside the 7.5 h Konstantin approved, the 0.8B gets 2.7 h
instead of 3.6 h of test generation, about 730 of the 1,056 sentences at that speed. The 2B keeps 3.6 h (about 980 sentences). The rules don't change.
