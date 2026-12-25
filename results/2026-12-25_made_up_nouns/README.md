# Campaign 8c: made-up nouns (25 December 2026)

| File | What it is |
|---|---|
| `campaign8c_results.txt` | Output of the pre-registered analysis (`case_steering.py nouns_report`) |
| `case_nouns_*.jsonl` | One line per answer, with the text and the log-probabilities of the five articles |
| `case_nouns_done_*.json` | Written when a run is complete |
| `w8c_*.txt` | Logs of the two jobs that did the work |

Layer numbers in the files count from 0: `L11` and `L19` are layers 12 and 20 of 24. Layer 12 decides, layer 20 is only reported.
Condition names: `L11_masc_dat` = layer 12, campaign 8's masculine direction, pushed towards the dative. `rand` = random direction,
`swap` = verb-swap control, `none` = no push. Sentences were pushed only if they were right without a push.

The `case` column still uses the reading rule of campaign 8. The analysis of 8c ignores it and reads `text` again with its own rule
(`read` in `case_nouns.py`), where "den" + a plural without the extra -n counts as the right article.
