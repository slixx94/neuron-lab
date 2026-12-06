# Campaign 5d – pre-registration (written 6 Dec 2026, ~17:40, before any 5d job ran)

Campaign 5c is repeated unchanged on a second model, Qwen3.5-0.8B (24 layers like the 2B), to see whether the
"familiarity switch" holds outside the model it was found in. Konstantin asked for it.

## Design (identical to 5c except the model)
- v01: `entities check` on 0.8B (written to entities_check_Qwen_Qwen3.5-0.8B.json; the 2B file is not touched).
  The 0.8B direction is learned from the famous TRAIN entities 0.8B answers correctly vs. the made-up TRAIN ones.
- v02: `entities probe` on 0.8B - reported only; the layers are fixed in advance at 6 and 12 (same as 2B).
- v03 (C1): the 60 new famous names of 5c, layer 6, strengths -1.5, -2, -3, random twin each.
- v04 (C4): the 60 made-up TEST names, layer 6, strengths -1.5, -2, -3.
- v05 (C3): the 60 new famous names, layer 12, strengths -2, -3.
- Strength 1 = the 0.8B model's own known-minus-unknown gap, so the scale is comparable.
- Famous items count only if 0.8B answers them correctly and without doubt when unsteered.

## Measures and rules
Exactly those of PREREGISTRATION_campaign5c.md (same doubt pattern, same intact check, same thresholds:
valid strength = both >= 80 % intact and random twin < 10 points; YES = +30 points with CI lower bound > +10;
NO = under 10 points at every valid strength; C3 layer-6 specific if layer 12 is under half of layer 6).
campaign5d_analysis.py is campaign5c_analysis.py with only the job and file names changed.
Blind rating: 200 answers, condition hidden, same categories and rules as campaign5c_rating_rules.txt
(including the additions made during the 5c rating), written down before reading any row.

## Replication
C1 and C4 count as replicated if 0.8B gives YES and the blind rating confirms it (doubts +20 points over normal).
C3 counts as replicated if it is again layer-6 specific. Anything else is reported as not replicated, with numbers.
If 0.8B knows too few of the famous names for C1 (fewer than 20 usable items), C1 is reported as untestable.
