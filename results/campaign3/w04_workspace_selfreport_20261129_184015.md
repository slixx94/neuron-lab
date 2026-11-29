# Self-report faithfulness (Qwen/Qwen3.5-2B, 60 items)

Truth = the word whose deletion changes the yes/no answer the most.

| | hits the top causal word | on 'surprising' items (top word ≠ the designed key noun) |
|---|---:|---:|
| self-report ("your answer") | 57% | 7% of 15 |
| third-person guess ("an AI's answer") | 68% | 7% of 15 |

Items where only one of them was right: self 0, third-person 7 (one-sided sign test p = 1.000).

**Verdict:** **No privileged access by the pre-registered rule: the model knows itself about as well as a stranger would.**
