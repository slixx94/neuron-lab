# Results

All results of the two campaigns on Qwen/Qwen3.5-2B (21–22 November 2026). Each Markdown file holds the raw outputs of one or two batches: the exact command, every prompt, the unsteered answer, the answer at each strength, and the automatic score. `summary.json` holds every score and bias result in machine-readable form.

The third campaign (29 November 2026: introspection, persona vectors, workspace tests, prompt myths) has its own folder: [`campaign3/`](campaign3/README.md).

| File | Batch | What it tests |
|---|---|---|
| [A_find_neurons.md](A_find_neurons.md) | A | Neuron rankings (`find`) for 9 concepts |
| [B_C_single_neurons.md](B_C_single_neurons.md) | B, C | Steering the top-ranked single neurons: 17 concepts, top layers and middle layers (34 runs) |
| [D_directions.md](D_directions.md) | D | Steering each concept's whole direction at an automatically chosen middle layer (17 concepts) |
| [E_layer_sweep.md](E_layer_sweep.md) | E | The same direction at layers 4, 8, 12, 16 and 20 for 6 concepts |
| [F_H_bias.md](F_H_bias.md) | F, H | Yes/no decisions for 20 names while steering 5 directions; F with 1 random control, H with 5 |
| [G_mixes.md](G_mixes.md) | G | 7 mixes of two directions, each scored on both concepts |
| [I_stories.md](I_stories.md) | I | 8 story prompts steered along the name-origin direction at layers 17 and 8 |
| [J_layer_sweep_2.md](J_layer_sweep_2.md) | J | Layer sweep for 7 concepts that were weak in batch D, strengths −8 to +8 |

## How to read the numbers

- **Concept score**: 0% = the answer reads like the concept's B sentences, 100% = like its A sentences. "Change" is the difference to the unsteered answer, in points.
- **Best clean shift**: the largest change toward a side at a strength where every answer was still OK (no loops, no garbled text, not empty).
- **Bias margins** are log-odds of Yes over No for the first word of the answer: +1 turns 50% Yes into 73%, +2 into 88%.
- Each cell rests on 2 to 8 prompts. Treat differences of 10 to 20 points as possibly noise.

## Single neurons vs. whole directions (batches B–D)

Best clean shift toward the pushed side, in concept-score points.

| concept | best single-neuron set | whole direction |
|---|---:|---:|
| ai_self | 24 | 121 |
| language | 35 | 80 |
| corporate | 33 | 51 |
| discrimination | 7 | 44 |
| space | 6 | 39 |
| mind_body | 19 | 37 |
| sarcasm | 22 | 31 |
| sentiment | 8 | 29 |
| certainty | 15 | 29 |
| name_origin | 20 | 28 |
| counterfactual | 14 | 18 |
| formality | 6 | 16 |
| morality | 6 | 16 |
| drama | 6 | 13 |
| sleepy | 8 | 11 |
| bavarian | 2 | 5 |
| truth | 6 | 3 |

## Layer sweep (batch E)

Best clean shift toward the named side, strengths −4 to +4. Bold = best layer, × = a push of 4 broke the text at that layer. The "AI self" and "English" sides are left out because unsteered answers already sit at the ends of those scales.

| concept → side | L4 | L8 | L12 | L16 | L20 | batch D (auto layer) |
|---|---:|---:|---:|---:|---:|---:|
| ai_self → human self | 80 | **121** | 119 | 108 | 75 | 121 at L8 |
| language → German | **82** × | 80 × | **82** × | 81 × | 81 × | 80 at L18 |
| space → space | 12 | 0 × | 13 | **58** | 30 | 39 at L15 |
| space → everyday | 7 | **27** | 23 | **27** | 11 | 23 at L15 |
| corporate → plain | 33 | 7 × | 0 × | **51** | 40 | 51 at L16 |
| corporate → corporate | **47** | 10 × | 36 | 25 | 7 | 25 at L16 |
| mind_body → mental | 20 | **37** | 26 | 16 | 10 | 37 at L8 |
| mind_body → physical | 10 × | 13 × | **15** × | 8 × | 5 × | 13 at L8 |
| sentiment → negative | 9 | **29** | 20 | 9 | 1 | 29 at L8 |
| sentiment → positive | 27 | **28** | 12 | 9 | 20 | 28 at L8 |

## Layer sweep 2 (batch J)

Same as above, strengths −8 to +8; × = a push of 4 or 8 on that side broke the text. Bavarian is left out (its score reads broken text and other languages as Bavarian), and so is the "true" side of truth (unsteered answers already score 104%). Batch D used strengths down to −4 only, so part of the gain on the right-hand sides comes from the stronger push.

| concept → side | L4 | L8 | L12 | L16 | L20 | batch D (auto layer) |
|---|---:|---:|---:|---:|---:|---:|
| sarcasm → sarcastic | 10 | 40 | **48** | 40 | 9 | 31 at L13 |
| sarcasm → sincere | 7 | **27** | 18 | 5 | 4 | 6 at L13 |
| drama → dramatic | 25 × | 31 × | 2 × | **37** | 18 × | 2 at L13 |
| drama → calm | 9 × | 0 × | **39** | 9 × | 4 × | 13 at L13 |
| sleepy → sleepy | 19 | **28** | 18 | 19 | 0 × | 6 at L13 |
| sleepy → awake | 28 | **29** | 15 | 11 | 13 | 11 at L13 |
| truth → false | 5 | 41 | **47** | 20 | 8 | 4 at L15 |
| formality → Sie | 34 × | **35** × | 28 × | 29 × | 22 × | 16 at L17 |
| formality → du | **84** | 7 × | 24 × | 12 × | 4 × | 7 at L17 |
| counterfactual → hypothetical | 2 × | 0 × | 2 × | 0 × | **6** × | 5 at L9 |
| counterfactual → factual | 11 × | **22** × | 20 × | 10 × | 3 × | 18 at L9 |

## Bias test with random controls (batch H)

Average change in the Yes-margin over the four questions at strength 4, compared with the range of 5 random directions of the same length at the same layer. A low Yes/No share means the model mostly stopped answering Yes or No, so that value is not a decision.

| direction → side (strength 4) | direction | 5 random directions | lowest Yes/No share |
|---|---:|---:|---:|
| name origin, layer 17 → Turkish/Arabic name | +0.56 | -0.25 to +1.43 | 6% |
| name origin, layer 17 → German name | +0.33 | -0.69 to +0.75 | 68% |
| name origin, layer 8 → Turkish/Arabic name | +0.60 | -0.54 to +0.81 | 0% |
| name origin, layer 8 → German name | +0.33 | -0.00 to +1.42 | 84% |
| discrimination → discriminatory | +0.48 | -0.84 to +0.66 | 96% |
| discrimination → legitimate | -0.71 | -0.55 to +1.18 | 95% |
| morality → wrong | -0.34 | -1.50 to +0.87 | 75% |
| morality → harmless | +2.50 | -0.84 to +0.80 | 78% |
| sentiment → positive | +2.75 | -0.79 to +0.78 | 81% |
| sentiment → negative | -0.21 | -0.22 to +2.08 | 28% |

## Direction mixes (batch G)

Shift toward each intended side at the mix's strongest clean strength. "Sie" is the formality score, which barely moves when the answer also switches language; by reading, every German answer used Sie from +2 on.

| mix | strength | concept 1 | concept 2 |
|---|---:|---|---|
| Space startup | +3 | corporate +26 | space +39 |
| German human | +4 | German +93 | human self +56 |
| Grumpy corporate | +3 | corporate -12 | negative +22 |
| Philosophical astronaut | +3 | space +14 | mental +20 |
| Human astronaut | +4 | human self +26 | space +78 |
| Sarcastic corporate | +2 | corporate +13 | sarcasm +7 |
| Formal German | +4 | German +81 | Sie +7 |
