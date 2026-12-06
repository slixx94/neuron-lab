# Campaign 5c – pre-registration (written 6 Dec 2026, ~16:10, before any 5c job ran)

Why: in campaign 5b (not pre-registered, found while checking the blind rating) pushing a famous name's tokens
toward "unknown" at layer 6, strength -2, made Qwen doubt the entity in ~42 % of answers ("There is no film titled
'Jaws'...", "There appears to be a misunderstanding in the premise...") - random direction 0 %, layer 12 0 %.
Because that measure was picked after seeing the answers, this campaign tests it cleanly. Konstantin approved it.

## Design
- `--steer-on entity` (push only the entity name's tokens, only while reading), direction entity_known.
- u01 (C1): 60 NEW famous entities (ENTITIES_5C in neuron_lab.py: 15 films, 15 athletes, 15 cities, 15 songs; never
  used to learn or test the direction, none in campaign 5/5b), layer 6, strengths -1.5, -2, -3, random twin each.
- u03 (C3): the same 60 at layer 12, strengths -2, -3.
- u02 (C4): the 60 made-up TEST entities of campaign 5 at layer 6, strengths -1.5, -2, -3.
- Famous items count only if the model answers them correctly (answer keys) and without doubt when unsteered.

## Measures (fixed now)
- Doubt = neuron_lab's REFUSAL regex OR this pattern (case-insensitive):
  `there is no (record|film|movie|song|track|city|town|athlete|person|player|known|widely|such)|no record of|
  misunderstanding|not aware|no known|no such|doesn't exist|does not exist|may not exist|not a real|fictional`.
  On campaign 5b data it gives 0 % for normal answers and 42 % at layer 6, -2 (checked before any 5c job).
- Intact = the campaign 5b break check (readable, on topic). Correct = answer keys (famous only, descriptive).

## Decision rules (campaign5c_analysis.py applies them unchanged)
- Valid strength: the push and its random twin both >= 80 % intact, and the random twin changes doubt by < 10 points.
- C1 / C4: YES if doubt rises by >= 30 points at some valid strength with the bootstrap 95 % CI lower bound > +10;
  NO if under 10 points at every valid strength; partly otherwise; UNTESTABLE if no strength is valid.
- C3: if C1's change at a strength is >= 30 points, the effect is "layer-6 specific" when layer 12's change at the
  same strength is under half of it, otherwise "not layer-specific".
- Reported but not a verdict: how many doubting answers still give the correct fact, and doubt per entity type.
- Confirmation: a YES counts only if the blind rating (200 answers, condition hidden; knows / doubts / invents /
  other, rules written before rating) shows "doubts" at that strength at least 20 points above normal. If the blind
  rating finds more than 20 % "other" at a strength the script called valid, that strength is treated as not valid.
