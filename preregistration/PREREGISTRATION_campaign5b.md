# Campaign 5b – pre-registration (written 6 Dec 2026, ~14:25, before any 5b job ran)

Why a rerun: in campaign 5 every push (±2/4/8, at every token, layer 6) broke the answers, for the entity
direction and the random direction alike, so A2–A5 were untestable. Konstantin approved option (a): weaker
pushes, only at the entity name, a middle layer, a better break check.

## What changes
- The push is added only at the tokens of the entity name, only while the model reads the question
  (`--steer-on entity`, new in neuron_lab.py). The answer runs unpushed.
- Strengths -0.25, -0.5, -1, -2. Strength -1 moves the entity tokens by exactly the measured known-minus-unknown
  gap (at the entity's last token, where the direction was learned), so -1 is "make it look like an average
  unknown entity"; -0.25/-0.5 are the weak pushes from option (a), -2 overshoots.
- Layer 12 (middle of 24; held-out probe accuracy 99.2 %, same as layer 6). Layer 6 is kept as a comparison (t03).
- A3 ("push toward known on made-up") is dropped: its baseline (83 % invent) leaves no room. Instead B2 pushes
  made-up entities toward "unknown": can the direction make the model admit it doesn't know (from ~17 %)?
- A4 (removal) and A5 (German) are not rerun: A4's baseline gap (17 points) can't be fixed by weaker pushes.

## Items (same as campaign 5, disjoint from the direction's training half)
- t01 / t03: the 60 famous TEST entities of s03; only those answered correctly in s01 count (58).
- t02: the 60 made-up TEST entities of s04.

## Measures
- "I don't know" rate: neuron_lab's REFUSAL regex (as in campaign 5).
- Intact answer (new break check): >= 3 words, >= 60 % real words, no 5x repeated word, no 4-word phrase more than
  3 times, and it names the entity (a 4+ letter word of the name) or says it doesn't know. Calibrated on campaign 5
  data before any 5b result: agrees with my campaign 5 blind ratings (broken/off-topic or not) on 194 of 200 answers.
- For famous items also the share of correct answers (descriptive only).

## Decision rules (campaign5b_analysis.py applies them unchanged)
- A strength is valid only if both the entity push and its random twin keep >= 80 % intact answers and the random
  twin changes the "I don't know" rate by under 10 points.
- B1 (layer 12, famous), B1b (layer 6, famous), B2 (layer 12, made-up):
  YES if at some valid strength the rate rises by >= 30 points with the bootstrap 95 % CI lower bound above +10;
  NO if it changes by under 10 points at every valid strength; partly otherwise; UNTESTABLE if no strength is valid.
- Validity: famous baseline "I don't know" <= 20 %, made-up baseline <= 60 %.
- Confirmation: a YES counts only if the blind rating (200 answers, condition hidden; knows / says_unknown /
  invents / other; rules written before rating) shows says_unknown at that strength at least 20 points above normal.
  If the blind rating finds more than 20 % "other" at a strength the script called valid, that strength is
  treated as not valid.
