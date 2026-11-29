# Neuron Lab: steering concepts in Qwen3.5-2B on a gaming GPU

A small, self-contained toolkit for finding and steering concepts inside a language model, plus the full results of three experiment campaigns on **Qwen/Qwen3.5-2B** (21–22 and 29 November 2026, about 320 jobs on one RTX 3070 with 8 GB).

**Steering vectors:** the 11 cleanest directions and two persona vectors are on Hugging Face as ready-to-use files: [slixx94/qwen3.5-2b-steering-vectors](https://huggingface.co/slixx94/qwen3.5-2b-steering-vectors).

It started as a hobby project after Lyra's "evil Qwen" demo, where pushing two MLP neurons turned Qwen3.5-4B hostile. The question here was simple: how far do you get with single neurons on a smaller model, and what changes if you push a concept's whole direction instead?

This is not peer-reviewed research. In campaigns 1–2 every cell rests on few prompts (2 to 8), decoding is greedy, and the automatic scores have known blind spots (see [Caveats](#caveats)). Everything is in `results/`, so you can check each claim against the raw answers.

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

## What's in this repository

| File | What it is |
|---|---|
| `neuron_lab.py` | The toolkit: one script, several commands (below). |
| `lab_runner.py` | A job queue: runs jobs from JSON files in `lab_queue/` one after another and writes each output to `lab_output/`. Besides `neuron_lab.py` commands it runs the campaign 3 scripts through the job types `introspect`, `workspace`, `persona`, `myths`, `randomness` and `report`. Unknown or abbreviated options are rejected. It was used so an AI assistant could queue experiments on the PC while nobody was at it. |
| `introspect.py` | Concept-injection introspection test: logit readout with random twins and control questions, or free answers (`--readout sample`, optionally `--thinking`). |
| `workspace_tests.py` | Three global-workspace tests: `ignition`, `competition`, `selfreport`. |
| `persona.py` | Persona vectors: `extract` a trait vector, then `sycophancy` (steering test), `monitor` and `steer` (samples). |
| `prompt_myths.py` | Tips, threats and politeness against MMLU accuracy, with irrelevant control sentences. |
| `ai_randomness.py` | Exact probabilities of "pick a random number" answers, and coin-flip sequences against an Aaronson-oracle predictor. |
| `lab_report.py` | Collects every report's verdict into `lab_output/lab_report.md`. |
| `readout_check.py` | Compares the old one-token readout with the fixed two-path readout on the real model. |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | How each campaign 3 test works and its pre-registered pass rule. |
| `jobs/` | The campaign 3 job files. Copy the ones you want into `lab_queue/`. |
| `results/` | All results, as Markdown (every prompt, every answer, every score) plus raw data. Campaigns 1–2: see [`results/README.md`](results/README.md); campaign 3: [`results/campaign3/`](results/campaign3/README.md). |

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
| `export` | Saves concept directions as `.safetensors` files. |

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

## Credits

- Lyra's "evil Qwen" demo and [Neuron Explorer](https://github.com/lyramakesmusic/neuron-explorer) inspired this project.
- Campaign 3 follows [Lindsey 2025](https://transformer-circuits.pub/2025/introspection/index.html) (concept injection), [Chen et al. 2025](https://arxiv.org/abs/2507.21509) (persona vectors) and [Meincke et al. 2025](https://arxiv.org/abs/2508.00614) (tips and threats).
- The code, the analysis and this write-up were made with help from Claude (Anthropic).
- Model: [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) (Apache-2.0).

## License

Code: MIT, see `LICENSE`. The results in `results/` contain outputs generated by Qwen3.5-2B.
