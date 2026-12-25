# Campaign 8b - add-on to campaign 8 (pre-registered 25 Dec 2026, while the main run is running)

**Why:** a weakness of the main design, seen in the first log lines of the 2B run. The masculine and the plural direction are nearly the
same in all tested layers (similarity 1.00, 0.99, 0.99, 0.96), because both are built from the same verbs. So T1 and T2 are nearly the same
push there and are not two independent proofs, and a word-only push was unlikely from the start. They differ only in the last three
layers (0.64, 0.45, 0.46), which the main run doesn't test.
**Seen before writing this:** those similarities, and 78 scan answers on masculine TRAIN sentences (strength 1 and 2 switched all of
them, 0.5 some). No answer of the main test was opened. The rules and verdicts of the main run stay as they are.

**1. Is it about case, or does any change of verb do it?** New control "swap push", same length: the difference between two mixed groups of
train verbs, each with 4 dative and 4 accusative verbs (8 different splits). It changes the verb but not the case.
Same sentences and strengths as T1 and T2; the case-push answers come from the main run.
- YES (specific): case push minus swap push meets the YES rule of the main run (A at least +0.5, B at least +10 points, intervals
  above 0) for T1 and T2. NO: the NO rule of the main run. Otherwise inconclusive.
- If a layer is CONFIRMED in the main run but not YES here, the result is reported as "not shown to be about case".

**2. Late layers (22, 23, 24 of 24):** T1 and T2 again, where the two directions really differ. Strength by the same rule, on 16 masculine
train sentences. Same YES/NO rules, 98.75 % intervals, same check that the push works at home; the random push may switch at most 10 % of
these sentences. Expected, not certain: the push turns into a word push (NO) in the last layers.

Sentences: the 200 verb sentences with masculine or plural nouns that need the accusative. Both models. At most 0.5 h per model, after the main
run, inside the 7.5 h Konstantin approved. Script: case_extra.py. It was tested on a tiny model and on invented answers.
