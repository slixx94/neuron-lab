# Campaign 8: German case (25 December 2026)

| File | What it is |
|---|---|
| `campaign8_results.txt` | Output of the pre-registered analysis (`case_steering.py report`) |
| `campaign8b_results.txt` | The same for the add-on (`case_steering.py extra_report`) |
| `case_test_*.jsonl` | Main test: one line per answer, with the text, the log-probabilities of the five articles and how it was read |
| `case_extra_*.jsonl` | Add-on: verb-swap push and layers 22 to 24 |
| `case_scan_*.jsonl`, `case_extra_scan_*.jsonl`, `case_strengths_*.json` | Choice of the strength on masculine training sentences |
| `case_done_*.json`, `case_extra_done_*.json` | Written when a run is complete |
| `w8_*.txt` | Logs of the four jobs that did the work |

Layer numbers in the files count from 0: `L7`, `L11`, `L15`, `L19` are layers 8, 12, 16, 20 of 24, and `L21` to `L23` are layers 22 to 24.
Condition names: `L7_masc_dat` = layer 8, direction learned from masculine sentences, pushed towards the dative. `plur` = learned
from plural sentences, `rand` = random direction, `swap` = verb-swap control, `none` = no push.
`case`: `dat` / `acc` = article and noun both in that case, `mixed` = right kind of article but the noun doesn't fit, `other` = the rest.
