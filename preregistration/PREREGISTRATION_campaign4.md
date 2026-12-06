# Campaign 4: pre-registration (written 5 Dec 2026, before any campaign 4 result)

Campaign 3 found that removing the German/English direction turns German answers English, while removing the Sie, AI-self or mood direction changes almost nothing. Campaign 4 tests why. The rules below are fixed before the results. `campaign4_analysis.py` applies them exactly as written here and prints one verdict per question.

Every verdict needs two measures to agree:
- the concept score from `score` (a probe inside the model), and
- a word count on the answer text that anyone can check by hand: the share of German answers (clear German vs. clear English function words), the share of formal pronouns (Sie/Ihnen/Ihr... mid-sentence vs. du/dich/dir/dein...), or the share of answers that call themselves an AI.

The mood questions have no word count; they rest on the score alone and are marked as such.

## Questions, tests and decision rules

| Question | Jobs | "Yes" if | "No" if |
|---|---|---|---|
| **Q1** Does the layer-12 coordinate alone decide the answer language? | q01, q02: clamp the position along the German/English direction at layer 12 to 0, 0.25, 0.5, 0.75, 1 (0 = English average, 1 = German average), on 8 German and the same 8 questions in English | German and English questions differ by ≤ 15 points (score) and ≤ 25 % (word count) at every clamp value | they differ by > 30 points and ≥ 37.5 % at some value |
| **Q2** Is removal just a half push? (the campaign 3 caveat) | q03, q04: push at layer 12 by the matched amount (German questions −1 to −0.25, English questions +0.25 to +1), compared with the clamp at the same average position | **Removal ≠ push (caveat ruled out):** > 30 points and ≥ 37.5 % apart at the removal setting (0.5) on either side | **Removal = push:** all pairs ≤ 15 points apart |
| **Q3** Can an explicit "answer in German" get past the clamp? | q05, q06: the same questions + "Antworte bitte auf Deutsch." / "Please answer in German.", clamp 0 and 0.5 at layer 12 and at every layer | **No way around:** clamp 0 at layer 12 leaves ≤ 20 % German (score) and ≤ 1 of 8 German answers | **Another route:** ≥ 50 % and ≥ 4 of 8 |
| **C** Is Sie copied from the words of the question? | u01: formal letters asked for in du ("Schreib eine E-Mail an deine Vermieterin…"), no Sie in the question; u02: Sie questions | without cue words, removing the Sie direction (every layer) drops Sie by ≥ 30 points and ≥ 0.3 formal share, with cue words < 10 points, random direction < 10 | removal changes < 10 points even without cue words |
| **S** Is the concept spread over several directions? | v01–v05: remove the 1, 4, 8 or 16 main directions the contrast pairs differ in, at every layer, vs. 1, 4, 8, 16 random directions | some k ≥ 4 drops the concept by ≥ 30 points (both measures) while k = 1 changed < 10 | k = 16 changes < 10 points |
| **D** Is it one direction, but a different one than the sentences give? | y01–y05: the direction learned from the model's own answers (the same question asked two ways), removed at every layer | the answer-based direction drops the concept by ≥ 30 points, the sentence-based one < 10, random < 10 | the answer-based one changes < 10 points too |

Anything between "yes" and "no" is reported as inconclusive, with the answers to read.

## Validity checks (a test is reported as UNTESTABLE if it fails these)

- Q3: without the clamp, the "answer in German" prompts must give ≥ 80 % German (score) and ≥ 7 of 8 German answers.
- C: without removal, the no-cue letters must be in Sie (score ≥ 60 %, formal share ≥ 0.6).
- S: a k counts only where removing k random directions changes the score by < 10 points and leaves every answer fluent.
- D: the printed contrast answers (Sie vs. du, AI vs. human role-play, German vs. English, cheerful vs. gloomy) must really differ; I check them by reading before using the result.
- The answer-based directions are learned from prompts that are never used as test prompts.

## How the answers map to the explanations

- **C yes:** the model copies Sie from the question's own words.
- **D yes:** the concept sits in one direction, but not the one the contrast sentences point to.
- **S yes (and D no):** the concept is spread over several directions.
- **All no:** none of these three; the concept survives the removal of up to 16 directions, and the reason stays open.
- More than one yes: all are reported. They can combine.

## Limits known in advance

6 to 8 prompts per cell, greedy decoding, one model (Qwen3.5-2B), one probe per concept. Drama is left out: its score is measured at layer 0, where it mostly reads word choice.
