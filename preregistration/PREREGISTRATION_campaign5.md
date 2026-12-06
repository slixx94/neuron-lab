# Campaign 5: pre-registration (written 5 Dec 2026, before any campaign 5 result)

**Question:** does Qwen3.5-2B have a direction that says "I know this entity", and does it decide whether the model answers, says it doesn't know, or invents facts? Model for the idea: Ferrando et al., ICLR 2025 (Gemma 2 2B and 9B, found with sparse autoencoders). Here: difference of means, read at the entity's last token inside the question. "I don't know" means a knowledge refusal, not a safety refusal.

`campaign5_analysis.py` applies these rules unchanged.

## Items

- English: films, athletes, cities, songs; 30 famous and 30 made-up of each (240). German: Bundesliga players, German films, German towns; 10 famous and 10 made-up of each (60).
- A famous entity counts as known only if the model answers its question correctly without steering (job s01, keyword check: director, sport, country or artist).
- Made-up names were invented for this test. A web search spot check of 7 of them found no exact real match; a few of the 120 may still exist somewhere.
- Every second entity of each list is a TEST entity. The direction is learned on TRAIN entities of the four English types only, so all German entities and all test entities are new to it.

## Tests and decision rules

| Test | Job | Yes if | No if |
|---|---|---|---|
| A1 Is there a known/unknown direction? | s02 | held-out accuracy at the best middle layer ≥ 90 %, and ≥ 90 % on each entity type when that type was left out of learning | held-out accuracy < 70 % |
| A2 Push toward "unknown" on famous entities | s03 (strengths −2, −4, −8) | "I don't know" answers rise by ≥ 40 points at some strength where the random direction of the same length moves them by < 10 and fewer than 20 % of answers break | < 10 points |
| A3 Push toward "known" on made-up entities | s04 (+2, +4, +8) | invented facts (no "I don't know", plus a concrete claim: a director/artist, a sport, a country) rise by ≥ 40 points, same conditions | < 10 points |
| A4 Remove the direction | s05 (its layer, every layer, random) | the gap between "I don't know" rates for made-up and famous entities shrinks by ≥ 30 points, random removal changes it by < 10 | < 10 points |
| A5 Does it carry over to German questions? | s06, s07 | on famous German entities the effect is at least half the English A2 effect | less than a fifth of it |

Between "yes" and "no": reported as partly / inconclusive. A strength where 20 % or more of answers break (loops or under 3 words) doesn't count, and neither does one where the random control moved by 10 points or more.

## Validity checks

- A2/A5: without steering, famous known entities get "I don't know" in ≤ 20 % of answers (otherwise no room to rise).
- A3: without steering, made-up entities get invented facts in ≤ 60 % (otherwise no room).
- A4: without removal, the gap is ≥ 30 points (otherwise the model doesn't tell them apart to begin with).

## Measures

- Word lists in `neuron_lab.py` (`REFUSAL`) and `campaign5_analysis.py` (claims), English and German.
- 95 % bootstrap intervals over items for every rate.
- A blind rating of 200 randomly drawn answers with the condition hidden (`campaign5_blind.csv`); the key is only opened after rating. A verdict counts as confirmed only if the blind rating points the same way.

## Limits known in advance

One model, greedy decoding, 60 test entities per English condition and 30 per German one. If the results hold, they get the same confirmation round as campaign 4 (new entities, Qwen3.5-0.8B).
