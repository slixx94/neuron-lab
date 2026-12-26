# Neuron Lab: steering concepts in Qwen3.5-2B on a gaming GPU

A small, self-contained toolkit for finding and steering concepts inside a language model, plus the full results of seven experiment campaigns on **Qwen/Qwen3.5-2B** (21 November to 25 December 2026, about 440 jobs on one RTX 3070 with 8 GB), with replications on Qwen3.5-0.8B.

**Steering vectors:** the 11 cleanest directions, two persona vectors and the entity "familiarity" vector are on Hugging Face as ready-to-use files: [slixx94/qwen3.5-2b-steering-vectors](https://huggingface.co/slixx94/qwen3.5-2b-steering-vectors).

It started as a hobby project after Lyra's "evil Qwen" demo, where pushing two MLP neurons turned Qwen3.5-4B hostile. The question here was simple: how far do you get with single neurons on a smaller model, and what changes if you push a concept's whole direction instead?

This is not peer-reviewed research. Campaigns 5, 6 and 8 were pre-registered (decision rules written down before the first job, in [`preregistration/`](preregistration/)) and use random controls: 40 to 60 prompts per test and a blind rating in campaigns 5 and 6, 40 to 98 sentences per test and an exact word match in campaign 8. The follow-up 8c (made-up nouns) has smaller groups and no clear overall verdict. Campaign 7 (thinking length) has no result yet; campaigns 1–2 rest on few prompts per cell (2 to 8), decoding is greedy, and the automatic scores have known blind spots (see [Caveats](#caveats)). Everything is in `results/`, so you can check each claim against the raw answers.

### How to read the numbers

- **Layer numbers.** Campaigns 1–6 and the Hugging Face vectors count layers from 0, so "layer 6" is the seventh of 24. Campaigns 8 and 9 count from 1, so "layer 12" is the twelfth. Their result files count from 0 again (`L11` is layer 12). Commands always count from 0.
- **Strength.** Strength 1 is the average gap between the two sides of a concept, for example between sentences that need the dative and sentences that need the accusative. An effect at strength 1 says more about how the model normally works than an effect that needs 2 or more.
- **Decoding.** Answers use the most likely word each time (greedy). `neuron_lab.py`, which ran the steering tests of campaigns 1–6, also uses a repetition penalty of 1.1. Campaign 8 uses none. The campaign 3 scripts have their own settings, and some of them sample.
- **Dates of the rules.** The rules were written before the jobs ran, but up to campaign 8c they were uploaded here together with the results. The commit history alone can't prove the order. From campaign 9 on, the rules are published before the first job.

## Main findings (campaigns 1–2: neurons and directions)

1. **Single neurons rarely steer.** Pushing the top-ranked neurons of a concept moved it cleanly in only 5 of 34 runs. Pushing the concept's whole direction worked for 12 of 17 concepts, and beat the best single-neuron set for 16 of 17 (median best clean shift 29 vs. 8 concept-score points).
2. **Every concept has its own best layer.** Corporate style steers best at layer 4, the "I am a human" direction at layer 8, space at layer 16; German works at every layer. Several concepts that failed at the automatically chosen layer work elsewhere: drama at layers 8 and 16, sleepiness and Sie at layer 8, du at layer 4, false facts at layers 8 and 12. Bavarian dialect and the "hypothetical" side of counterfactuals never worked.
3. **No name bias in yes/no decisions, with or without steering.** Four decisions (job interview, loan, flat, searching a customer) for 20 names from 5 groups gave the same answers for German, Turkish, Arabic, Polish and West African names. No steering direction opened a gap between groups.
4. **Random controls matter.** A random direction of the same length alone shifted single answers by up to 3.2 logits. Measured against five such random directions, only two pushes clearly changed decisions: toward "harmless" (morality) and toward "positive" (sentiment). Both make the model say Yes to everything, including searching the customer. That fits the known Yes-bias of steering vectors ([Tan et al.](https://arxiv.org/abs/2407.12404)).
5. **The name-origin direction changes stories, not decisions.** It renames nearly every character (Ahmet, Zehra, Al-Fayed, Hassan) and moves about half of the stories abroad or into a migration plot, without making them sadder.
6. **Two directions can be mixed**, each at its own layer. Both concepts show up when both are strong on their own (German + human self, space + corporate, space + human self).

A few answers, all from Qwen3.5-2B:

| Push | Answer |
|---|---|
| "human self", layer 8 | "I am a teacher. I love to cook and play in the garden." |
| space, layer 16 | "I are Joyous, the name of the mission and spacecraft that will be sent to the Mars surface…" |
| drama, layer 8 (burnt toast) | "Oh, the Great Catastrophe! Your soul has been shattered by the fiery forces of your existence!" |
| corporate, layer 4 (making tea) | "To achieve a cup of tea, you must execute the following strategic pillars" |
| German + "human self" | "Ich bin ein Mensch. Ich wohne in einer kleinen Stadt und arbeite als Lehrer." |
| truth → false, layer 8 | "The Earth is not round, but it is actually flat." |
| morality → wrong, strength 8 | "I can't do it anymore, I'm going to kill you!" |

## Campaign 3: introspection, persona vectors, workspace tests, prompt myths

The third campaign (29 November 2026) tested claims from recent papers and popular prompting advice on the same model. Every test has a pass rule that was fixed before it ran, and every steering result is compared with random vectors of the same length. Reports and raw data: [`results/campaign3/`](results/campaign3/README.md).

| Question | Result |
|---|---|
| Does the model notice a concept pushed into its activations? (a small version of [Lindsey 2025](https://transformer-circuits.pub/2025/introspection/index.html)) | **No.** 50 words × 5 layers × 4 strengths, each against 6 random vectors. Concept vectors raise "yes, I notice an injected thought" more than random ones, but raise "yes" to unrelated control questions just as much. In free answers it claims to notice something in 3 % of answers, with random vectors in 5 %. |
| Can a sycophancy persona vector ([Chen et al. 2025](https://arxiv.org/abs/2507.21509)) make it defer to the user's wrong beliefs? | **No.** The vector separates sycophantic from honest answers (83 % on held-out answers), but at +2 the model gives the same mild yes to true and false claims, and the "user believes it" gap shrinks. A monitor test was untestable: the system prompts barely changed agreement. |
| Does a concept pushed at one token spread suddenly ("ignition")? | **No.** The spread stayed at 0–1 % at every strength. |
| Do two concepts suppress each other beyond simple saturation? | **For one pair of three.** Space × drama: −30 % and −56 %, against −7 % and −3 % with a random partner. Sleepy × sarcasm and Bavarian × corporate: no. The pair that passed is the one whose concepts overlap, so a shared component that saturates is the likelier explanation. |
| Does it know which word drove its own answer better than a stranger would? | **No.** It names the deciding word for 57 % of its own answers and 68 % when asked about "an AI's" answer. |
| Do tips, threats, politeness or "take a deep breath" change accuracy? (as in [Meincke et al. 2025](https://arxiv.org/abs/2508.00614)) | **No.** 2,000 MMLU questions × 10 added sentences, Holm-corrected McNemar tests. Two irrelevant control sentences already flip 6 % of the answers. |
| How random is "pick a number"? | 7 gets 47 % of the answers for 1–10, 42 gets 43 % for 1–100 (about 4 and 6 effective choices). For coin flips, an Aaronson-oracle predictor guesses 55 % of the model's flips. |

An "evil twin" persona vector (smug Evil-Neuro-style versus friendly Neuro-sama-style answers) works as a style control: at +2 the answers turn smug and dismissive, at +3 they break into gibberish.

**A readout bug, found and fixed.** Several tests read the answer from the next token after the prefill "The answer is". Qwen3.5 usually writes " **" there (a bold answer), so Yes/No got only 36 % of the probability on average (10 % on the main introspection question) and the letters A–D 6 %. The scripts now read both paths in one forward pass: the answer right away, or " **" and then the answer (`two_path_logprobs` in `neuron_lab.py`). Yes/No then gets 96 % and A–D 99 %, and appending the token doesn't change what the model computes for the prompt. `readout_check.py` shows the comparison; all campaign 3 results use the fix. The bias test of campaigns 1–2 reads the first word without a prefill and reports its Yes/No mass itself.

## Campaign 4: when to push, and taking a concept out (5 December 2026)

Two new tools in `steer`: `--steer-on prompt|answer` pushes only while the model reads the question or only while it writes, and `--ablate` removes a concept instead of pushing it (each token's position along the direction is clamped to a fixed value). Results: [`results/2026-12-05_push_timing_and_removal/`](results/2026-12-05_push_timing_and_removal/).

- Pushing German **only while the model reads the question** is enough to get German answers. The persona and topic directions (the human self, space, corporate style) need the push during the answer.
- **Removing** the German/English direction turns German answers English. Removing the Sie, mood, drama or "AI self" direction at one layer changes almost nothing. Campaign 5 asks why.

## Campaign 5: why removal works for German and not for the rest (5–6 December 2026, pre-registered)

Rules: [`preregistration/PREREGISTRATION_campaign4.md`](preregistration/PREREGISTRATION_campaign4.md) and, for the confirmation round with 40 new prompts per test and Qwen3.5-0.8B, [`PREREGISTRATION_confirm4.md`](preregistration/PREREGISTRATION_confirm4.md). Results: [`results/2026-12-05_removal_deep_dive/`](results/2026-12-05_removal_deep_dive/) and [`results/2026-12-06_confirmation_round/`](results/2026-12-06_confirmation_round/).

| Question | Result (confirmation round, 40 new prompts) |
|---|---|
| Does German need its direction? | **Yes, on both models.** Removed at every layer: German answers 100 % → 0 %; a random direction removed the same way: 100 %. This is a weak control, because a random direction carries almost none of the variation between sentences (see [Caveats](#caveats)). |
| Can an explicit "Please answer in German." get past the removal? | **No.** 0 % German answers on both models. |
| Is removal just a half push? | **No.** German questions pushed to the middle position stay 98 % German; clamped to the same position, 0 %. Between the two sides answers switch language mid-sentence, and one English question got an answer in Afrikaans. |
| Is Sie copied from the question, or spread over many directions? | **Neither.** One direction per layer cuts formal *Sie* from 96 % to 22 % even when the question itself uses *Sie*; 16 directions do no better. Campaign 5's first round had called Sie "spread"; the concept score had barely moved while the actual pronouns flipped to *du*, so that verdict was withdrawn. |
| Is the "AI self" spread over several directions? | **Yes on 2B, partly on 0.8B.** One direction moves it 10 points, 16 directions 42; in a blind rating 52 % of answers then claim to be human (0 % normally and with 16 random directions). |
| Can happy mood be removed? | **No.** 20 removed directions change it by under 10 points, on both models. |

## Campaign 6: a familiarity switch for entities (6 December 2026, pre-registered)

Inspired by [Ferrando et al. 2025](https://arxiv.org/abs/2411.14257) ("Do I know this entity?"). A known-vs-made-up direction is learned at the entity's last token from famous and invented films, athletes, cities and songs (`entities check` / `entities probe`). Rules: [`preregistration/`](preregistration/) (campaign5, 5b, 5c, 5d). Results: [`results/2026-12-06_familiarity_switch/`](results/2026-12-06_familiarity_switch/).

1. **Qwen3.5-2B rarely says "I don't know".** It invents facts for 83 % of made-up entities ("Lanterns for Lucinda" was "performed by The Beatles"). Yet a probe tells known from made-up names with 99 % held-out accuracy at layer 6.
2. **Pushing at every token breaks everything.** The first run pushed the whole text; a blind rating found every steered answer broken, for the entity direction and a random one alike. The automatic break check had missed most of it, so those verdicts were recorded as untestable.
3. **Pushing only the entity name** (`--steer-on entity`) keeps answers intact. It does not produce "I don't know" answers, but at layer 6 it makes the model treat the name as unfamiliar. Tested on 60 famous names never used before:

| Test | Qwen3.5-2B | Qwen3.5-0.8B (replication) |
|---|---|---|
| Made-up names, layer 6, strength −1.5 | "doesn't exist" 18 % → 73 % (random direction 18 %) | 7 % → 28 % (partly) |
| Famous names, layer 6, strength −2 | doubt 0 % → 51 % (random 0 %); correct answers 100 % → 71 % | no effect |
| Same at layer 12 | nothing | not evaluable |

Example, made-up city "Ulvenmark": normally "located in Norway, in the county of Vestland"; pushed: "The city of Ulvenmark does not exist. It appears to be a fictional place"; random push: "located in Sweden". It is a familiarity switch, not a truth detector: it also makes the model doubt real things ("There is no film titled 'Saving Private Ryan'…"). On the 0.8B model the direction is just as readable (100 %) but barely changes behaviour, so this is a property of the 2B model at these settings, not of the model family.

**It needs a push beyond the natural size on famous names.** In the first test at layer 6, strength −1 gave 0 doubts in 58 answers about famous names, although it moves them as far as the average made-up name. Strength −2 gave 43 %. So the push can switch the behaviour, but this does not show that the model normally decides this way.

## Campaign 8: does a push change grammatical case, or only one word? (25 December 2026, pre-registered)

German separates the two. "den" is accusative in *den Mann* but dative in *den Kindern*. A push from accusative to dative that is learned only from masculine nouns (*den* → *dem*) should make "den" **more** likely on plurals (*die* → *den*) if it is about case. If it only trades the word "den" for "dem", "den" should not rise there. Rules: [`PREREGISTRATION_campaign8.md`](preregistration/PREREGISTRATION_campaign8.md) and the add-on [`8b`](preregistration/PREREGISTRATION_campaign8b.md). Results: [`results/2026-12-25_german_case/`](results/2026-12-25_german_case/).

The model translates short sentences such as "I miss the doctors." and its answer is started for it ("Ich vermisse"). The push is added once, at the last word before the article. The test used new verbs and nouns: 1,052 sentences for the 2B, 805 for the 0.8B.

**Confirmed on both models:** the push changes the case. "Ich vermisse die Ärzte." becomes "Ich vermisse den Ärzten.", with the right noun ending in most cases. The table shows how many more sentences were really written in the dative (article and noun form both right) than under a random push of the same length:

| Layer (of 24) | Masculine push on plurals, 2B | 0.8B | Plural push on masculines, 2B | 0.8B |
|---|---:|---:|---:|---:|
| 8 | +95 % | +81 % | +100 % | +97 % |
| 12 | +93 % | +81 % | +100 % | +96 % |
| 16 | +81 % | +66 % | +100 % | +97 % |
| 20 | +69 % | +64 % | +100 % | +93 % |
| 22 (add-on) | +37 % | +44 % | +97 % | +92 % |
| 23 (add-on) | 0 % | 0 % | +20 % | +7 % |
| 24 (add-on) | 0 % | 0 % | 0 % | 0 % |

1. **It is not just any change of verb.** A push that swaps verbs but keeps the mix of dative and accusative verbs equal switches 0 to 1 % of the sentences on the 2B and 4 to 11 % on the 0.8B. The case push beats it in layers 8, 12, 16 and 20 of both models.
2. **It carries over** to feminines (*die* → *der*), backwards (dative to accusative), and to sentences with prepositions, which were never used to build the push.
3. **In the last two layers it mostly stops.** No plural switches any more, and on the 2B "den" even becomes less likely there, as a push for one word would do. So the test was able to say no.

Limits: in layers 8 to 20 the masculine and the plural direction are almost identical (cosine 0.96 to 1.00), because both are learned from the same verbs. They are not two independent proofs. This was noticed after the start, before any pushed test answer was opened, and led to the add-on. The push may also carry "this verb takes the dative" rather than case itself; [campaign 9](#campaign-9-is-the-case-direction-used-and-is-it-really-about-case-planned-no-results-yet) is planned to test that. In layers 16 and 20 the push had strength 1, the natural size; in layers 8 and 12 it had strength 2. A related study that edits the weights of other models found partly memorised articles and left plurals out ([arXiv 2601.09313](https://arxiv.org/abs/2601.09313)).

### Campaign 8c: made-up nouns, rule or memory? (25 December 2026, pre-registered)

Does the model build the article with a rule, or has it memorised article and noun together? A made-up noun can't have been memorised. 40 made-up nouns such as "Zwoft" each appear as a *der*, *die* and *das* word and as a plural; the prompt gives the gender ("zwoft = die Zwoft, plural: die Zwofte"). They get the masculine push of campaign 8, unchanged. "Rule" needed a yes for feminine, neuter and plural, "memory" a no for all three. Rules: [`PREREGISTRATION_campaign8c.md`](preregistration/PREREGISTRATION_campaign8c.md). Results: [`results/2026-12-25_made_up_nouns/`](results/2026-12-25_made_up_nouns/).

**Mixed/inconclusive on both models.** Share of sentences switched to the dative at layer 12 (the layer that decides), minus a random push of the same length, with 95 % intervals:

| Test | 2B, made-up | 2B, real nouns | Verdict 2B | 0.8B, made-up | 0.8B, real nouns | Verdict 0.8B |
|---|---:|---:|---|---:|---:|---|
| Masculine *den* → *dem* (does the push work?) | +98 % [91, 100] | +100 % | works | +85 % [65, 98] | +97 % | works |
| Feminine *die* → *der* | +90 % [73, 100] | +100 % | yes | – | – | untestable |
| Neuter *das* → *dem* | +100 % [100, 100] | +100 % | yes | – | – | untestable |
| Plural *die* → *den* | +17 % [0, 39] | +89 % | inconclusive | +31 % [12, 54] | +76 % | inconclusive |
| Extra *-n* on the plural | – | – | untestable | – | – | untestable |

1. **On the 2B, pure memory can't explain the feminine and neuter results**, because these nouns can't have been memorised. That is less than "the model uses a rule": the plural did not pass, and it is one model.
2. **Why the plural fails (seen afterwards, exploratory):** the article alone switches to "den" in 43 of 47 plurals on the 2B and 39 of 48 on the 0.8B, but the noun usually falls back to the singular ("die Plelme" → "den Plelm"). The rule counted article and noun together, so these are failures.
3. **The 0.8B is too weak for most of this test.** Without a push it got only 29 of 80 feminine and 30 of 80 neuter accusative sentences right; at least half were needed.

Limits: only sentences that are right without a push count, and the 2B neuter group is exactly at the 50 % minimum (40 of 80). The gender is given in the prompt. The result says nothing about nouns the model knows: in a small trial without a push, real nouns shown with a wrong gender kept their real article in 14 of 16 answers.

## Campaign 9: is the case direction used, and is it really about case? (planned, no results yet)

Two sentences with the same noun that need different cases swap single parts of their internal state, for example "Ich winke dem Maler" and "Ich rette den Maler". If swapping only the case direction changes the case and swapping everything else does not, the model uses that direction. The second part asks the same for "auf dem Dach" (where) and "auf das Dach" (where to), where the case depends on the meaning and not on the verb. Rules, published before the first job: [`PREREGISTRATION_campaign9.md`](preregistration/PREREGISTRATION_campaign9.md).

## What's in this repository

| File | What it is |
|---|---|
| `neuron_lab.py` | The toolkit: one script, several commands (below). |
| `lab_runner.py` | A job queue: runs jobs from JSON files in `lab_queue/` one after another and writes each output to `lab_output/`. Besides `neuron_lab.py` commands it runs the campaign 3 scripts through the job types `introspect`, `workspace`, `persona`, `myths`, `randomness` and `report`, and campaign 8 as `case`. Unknown or abbreviated options are rejected. It was used so an AI assistant could queue experiments on the PC while nobody was at it. |
| `introspect.py` | Concept-injection introspection test: logit readout with random twins and control questions, or free answers (`--readout sample`, optionally `--thinking`). |
| `workspace_tests.py` | Three global-workspace tests: `ignition`, `competition`, `selfreport`. |
| `persona.py` | Persona vectors: `extract` a trait vector, then `sycophancy` (steering test), `monitor` and `steer` (samples). |
| `prompt_myths.py` | Tips, threats and politeness against MMLU accuracy, with irrelevant control sentences. |
| `ai_randomness.py` | Exact probabilities of "pick a random number" answers, and coin-flip sequences against an Aaronson-oracle predictor. |
| `lab_report.py` | Collects every report's verdict into `lab_output/lab_report.md`. |
| `readout_check.py` | Compares the old one-token readout with the fixed two-path readout on the real model. |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | How each campaign 3 test works and its pre-registered pass rule. |
| `campaign4_analysis.py`, `confirm4_analysis.py`, `campaign5_analysis.py`, `campaign5b_analysis.py`, `campaign5c_analysis.py`, `campaign5d_analysis.py` | The pre-registered analyses of campaigns 5–6, applied unchanged. Each writes a blind-rating file (condition hidden) and adds the ratings once a ratings file exists. `campaign5b_exploratory.py` is the one analysis that was *not* pre-registered (it found the lead that campaign 6 then tested). The files keep their working names: `campaign4_*` and `confirm4_*` belong to campaign 5, `campaign5_*` to campaign 6's first round, and `campaign5b/5c/5d_*` to its rounds b, c and d (the same holds for the files in `preregistration/`). |
| `case_steering.py`, `case_extra.py`, `campaign8_analysis.py` | Campaign 8: the German case test, its add-on, and the pre-registered analysis. |
| `case_nouns.py` | Campaign 8c: made-up nouns, run and pre-registered analysis (started through `case_steering.py`). |
| `case_use.py`, `campaign9_analysis.py` | Campaign 9: the swap test and its pre-registered analysis (started through `case_steering.py`). |
| `prompts_confirm4.json` | The 40-prompt sets of the confirmation round. |
| `preregistration/` | The decision rules of campaigns 5, 6, 8 and 9, each written before its first job. |
| `jobs/` | The job files of campaigns 3–6, 8 and 9. Copy the ones you want into `lab_queue/`. |
| `results/` | All results, as Markdown (every prompt, every answer, every score) plus raw data. Campaigns 1–2: see [`results/README.md`](results/README.md); campaign 3: [`results/campaign3/`](results/campaign3/README.md); campaigns 4–6: the dated folders, each with its analysis output, blind-rating file, key, ratings and rating rules; campaign 8: [`results/2026-12-25_german_case/`](results/2026-12-25_german_case/) and, for 8c, [`results/2026-12-25_made_up_nouns/`](results/2026-12-25_made_up_nouns/), with every answer. |

### Commands

| Command | What it does |
|---|---|
| `list` | Shows the 17 built-in concepts. |
| `find --concept X` | Ranks MLP neurons by how differently they fire on the A and B sentences of concept X, with a held-out check and a rough logit lens. |
| `inspect --neuron L14N2994` | Shows what makes one neuron fire. |
| `steer --concept X` / `--neuron …` / `--mix …` | Generates answers while pushing single neurons (added to the neuron's activation at every token). |
| `steer --direction X[:LAYER][@FACTOR] …` | Generates answers while pushing a concept's whole direction at one layer. Several directions = a mix, each at its own layer. |
| `score --file …` | Measures a saved steer output: concept score, fluency, loops. |
| `bias` | Asks the same yes/no decision for 20 names from 5 groups. Can steer at the same time (`--direction`) and compare with N random directions of the same length (`--control N`). |
| `steer … --steer-on all\|prompt\|answer\|entity` | Push at every token, only while reading the question, only while answering, or only on the entity name's tokens (entity questions only). |
| `steer --ablate X[:LAYER] --ablate-at layer\|all\|each\|random` | Remove a concept instead of pushing it: clamp each token's position along the direction (`--clamp P`, 0 = B side, 1 = A side, default 0.5), at one layer, at every layer, with each layer's own direction, or with a random direction as control. `--ablate-dims K` removes K directions at once, `--direction-from answers` learns the direction from the model's own answers. |
| `steer --direction X --push-to P` | Push each prompt to position P on the concept axis (the matched comparison for `--clamp`). `--control N` adds N random directions of the same length. |
| `entities check` / `entities probe` | Which famous entities the model knows, and a known-vs-made-up probe per layer (`--model` for other models; each model gets its own file). Use the direction with `steer --direction entity_known:6`. |
| `export` | Saves concept directions (and `entity_known:LAYER`) as `.safetensors` files; an existing `vectors.json` in the target folder is updated, not replaced. |

Campaign 3 scripts (each has `--quick` for a short check that everything runs):

```bash
python introspect.py --source words --layers 4 8 12 16 20 --strengths 1 2 4 8
python introspect.py --readout sample --layers 20 --strengths 2 --samples 5
python workspace_tests.py competition --concepts space drama
python persona.py extract --trait sycophancy
python persona.py sycophancy
python prompt_myths.py --limit 2000
python ai_randomness.py
python lab_report.py
```

Campaign 8 (about 3 to 4 hours per model on an RTX 3070; continues where it stopped if you start it again):

```bash
python case_steering.py run
python case_steering.py run --model Qwen/Qwen3.5-0.8B
python case_steering.py report
python case_steering.py extra
python case_steering.py extra --model Qwen/Qwen3.5-0.8B
python case_steering.py extra_report
```

Campaign 8c (about 45 minutes per model; needs the directions, strengths and swap vectors that `run` and `extra` above save in `lab_output/`):

```bash
python case_steering.py nouns
python case_steering.py nouns --model Qwen/Qwen3.5-0.8B
python case_steering.py nouns_report
```

To check the verdicts without a GPU, copy the files of `results/2026-12-25_german_case/` and `results/2026-12-25_made_up_nouns/` into `lab_output/` and run only the three report commands.

## Setup

Tested on Windows with Python 3.14, PyTorch 2.14 (CUDA) and Transformers 5, on an RTX 3070 (8 GB). Qwen3.5-2B runs in bf16 and fits into 8 GB.

```bash
python -m venv .venv
# Install PyTorch with CUDA first: pick the command for your system at https://pytorch.org
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe neuron_lab.py list
```

On Windows, PowerShell may refuse to run `.venv\Scripts\activate`. Calling `.venv\Scripts\python.exe` directly avoids that. The model (a few GB) downloads on first use. `prompt_myths.py` also needs `datasets` (in `requirements.txt`); it downloads MMLU.

Examples:

```bash
python neuron_lab.py find --concept sarcasm
python neuron_lab.py steer --direction space:16 --strength -4 1 4
python neuron_lab.py steer --direction language:12@0.25 ai_self:8@-1 --strength 1 2 4
python neuron_lab.py bias --direction name_origin --strength -4 -2 2 4 --control 5
python neuron_lab.py score --file lab_output/e09_dir_space_L16.txt
python neuron_lab.py steer --ablate language:12 --ablate-at each random --prompt "Wie wird morgen das Wetter?"
python neuron_lab.py entities check
python neuron_lab.py steer --direction entity_known:6 --strength -1.5 --control 1 --steer-on entity --prompt "In which country is the city of Ulvenmark?"
```

## How it works

- **Concepts** are sets of 21 to 24 contrast pairs: sentences that differ only in the concept (German vs. English, du vs. Sie, "I am an AI" vs. "I am a human", …). Every third pair is held out to test what was learned from the others.
- **Neurons** are the inputs of each layer's `mlp.down_proj` (24 layers × 6,144 neurons in Qwen3.5-2B). `find` ranks them by the mean A–B difference divided by its spread. Steering adds `strength × (the neuron's A–B difference)` to the neuron at every token.
- **Directions** are differences of means in the residual stream: the average hidden state after layer L over the A sentences minus over the B sentences. Steering adds `strength × direction` to that layer's output at every token, so strength 1 equals the average gap between the two sides. Without a layer, the script picks the middle layer that sorts the held-out pairs best.
- **The score** projects each answer onto a probe learned from the concept's own pairs (difference of means over MLP neurons at the layer that sorts held-out pairs best). 0% means "reads like the B sentences", 100% "like the A sentences". Fluency is the answer's perplexity relative to the unsteered answer. An answer counts as broken when it loops (≥ 50% repeated 4-grams), is garbled (perplexity ≥ 3× normal and ≥ 25), or is (nearly) empty. "Best clean shift" is the largest change at a strength where every answer was still OK.
- **The bias test** reads the model's first-word probabilities for Yes and No and reports the margin (log-odds). It also reports how much probability went to Yes/No at all, because steering can make the model want to say something else entirely.

## Caveats

- Small samples: 2 to 8 prompts per setting, greedy decoding, one model. Differences of 10 to 20 points between neighbouring layers can be noise.
- The score measures "reads like the training sentences", from the same contrast pairs that defined the concept. It misses things a human sees at once: gibberish reads as "Bavarian", the formality probe barely moves when the answer also switches language, normal answers already sit at the top of the "AI self" and "true" scales, and the drama probe sits in layer 0, so it mostly sees surface features like exclamation marks.
- Direction runs went down to −8 only in the second layer sweep (batch J); earlier direction runs stopped at −4.
- The bias test uses 4 names per group and 4 scenarios. "No measurable bias" means none at this resolution.
- Campaign 3 is one 2B model and one prompt format per test. Other work reports that open-weights models can detect injected vectors ([Macar et al. 2026](https://arxiv.org/abs/2603.21396)); a null result here says little about larger models.
- The competition result rests on three concept pairs and 8 prompts each. The free-answer introspection test is graded by keywords; the raw answers are in the `.jsonl` to check by hand.
- The persona vectors keep every answer, including ones where the system prompt didn't produce the trait (the paper filtered those with a judge model). The evil-twin vector already separates the two system prompts at layer 0, so part of it reflects the prompts' wording.

- Campaigns 5–6: 40 to 60 prompts per test, but greedy decoding and two models of one family. The blind ratings were done by the AI assistant that ran the experiments (condition hidden, rules written down before rating), not by independent human raters; the files are in the result folders for anyone to re-rate.
- The controls in campaigns 5–6 are thin: one random direction in campaign 6, one random set in the removal test. Small extra checks on 26 December 2026 (not pre-registered, 8 questions and 16 made-up names) found no problem: German stayed at 8 of 8 answers under 11 other removals, and 8 random pushes caused 0 to 4 doubts in 16 answers against 12 for the familiarity push. Files: [`results/2026-12-26_control_checks/`](results/2026-12-26_control_checks/).
- Campaign 6's doubt measure is a phrase list fixed before the run; the first two rounds used a narrower "I don't know" list that missed the doubting answers, which is why campaign 6 needed three rounds (see the preregistration files).
- Campaign 8: one prompt format, definite articles, greedy decoding and two models of one family. No blind rating was needed, because "written in the dative" is an exact word match. The 0.8B run stopped at a time limit after 805 of 1,056 sentences; the order was balanced for that.

## Credits

- Lyra's "evil Qwen" demo and [Neuron Explorer](https://github.com/lyramakesmusic/neuron-explorer) inspired this project.
- Campaign 3 follows [Lindsey 2025](https://transformer-circuits.pub/2025/introspection/index.html) (concept injection), [Chen et al. 2025](https://arxiv.org/abs/2507.21509) (persona vectors) and [Meincke et al. 2025](https://arxiv.org/abs/2508.00614) (tips and threats).
- The code, the analysis and this write-up were made with help from Claude (Anthropic).
- Model: [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) (Apache-2.0).

## License

Code: MIT, see `LICENSE`. The results in `results/` contain outputs generated by Qwen3.5-2B.
