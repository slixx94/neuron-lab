# Extra control checks (26 December 2026)

Two small checks made during a review of the project. They are **exploratory**: no rules were written down first, and the groups are small.
They ran on a CPU (bfloat16), not on the PC that ran the campaigns. Copy the scripts next to `neuron_lab.py` to run them again;
`familiarity_controls.py` also needs `campaign5c_analysis.py` and the 2B's entity file from `neuron_lab.py entities check`.

| File | Question | Result |
|---|---|---|
| `removal_controls.*` (0.8B, 8 German questions) | Campaign 5 removed the German/English direction and a random one. The random one carries under 0.1 % of the variation between sentences, so it is a weak control. Does removing directions that carry more also stop German? | German in 8 of 8 answers under each of 11 other removals, 0 of 8 without the language direction. One control (`PC1`) carries as much variation as the language direction (10 %). |
| `familiarity_controls.*` (2B, 16 made-up names, layer 6) | Campaign 6 compared the push with one random direction. Do other random pushes of the same length also cause doubt? | Doubt in 3 of 16 answers without a push, 12 with the push at -1.5 (11 at -1), 0 to 4 with 8 random pushes. The four built from the same data (`shaped`) also damaged 4 to 7 of the 16 answers. |

A first version of the removal check built its controls partly from German sentences. Those directions overlapped with the language direction
(up to 0.97) and two of them removed German as well. The version here builds them from English sentences only.
