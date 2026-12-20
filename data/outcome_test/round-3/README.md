# Variation test (round 3 of the outcome test)

The files, questions, models, marking rules and the results that would count against us were fixed on 18 December 2026, before the first run. The table of limits was rewritten after the run and before any result had been seen. Questions, required answers and the three results against us: written or approved by the vertical domain expert, 08:12 and 08:14.

## What is tested

Do language models give different answers to the same question from the same data? Do written definitions, rules and data quality ratings make the answers agree more, and make their basis visible?

| File | Contents |
|---|---|
| A | Data and 57 passages (file 1 of round 2) |
| B | The same, plus definitions, rules, formulas and data quality ratings, but **no model results** |
| C | The same as B, plus the NNI model's results (file 2 of round 2) |

File B is file C with the section of model results removed and rule 1 shortened to match (`build_file_b.py`). The rules were frozen on 17 December, before these questions were written.

The test is 4 questions × 3 files × 6 language models × 5 rounds: 360 replies. One model is taken from each of six companies: the main version that fits the spending limit. They are in `plan.json` with the exact wording.

The tests use data frozen as of 8 October 2026, from published editions of the World Bank WDI and the Penn World Table. They test the methods, so they are not run again when the data is revised.

## How it is run

- `run_variation_test.py` sends each request through OpenRouter as a new conversation, with the same wording, each model's default settings and no web access.
- Requests are in random order within each round. If the spending limit of 75 dollars is reached, the test stops there.
- Every reply is saved in `replies.jsonl`. A request is repeated only after a technical failure.

## How it is marked

- `mark_variation_test.py` reads the answer from each reply's last line and calculates the agreement rate: the share of pairs of replies with the same answer. Replies it cannot read are counted.
- Whether the basis of the answer is stated is checked with word lists. The vertical domain expert judges 36 replies without seeing the model, the file or the code's result, and the code's miss rate and false-alarm rate are reported.

## What would count against us

1. On at least two of questions v-1, v-2 and v-4, the agreement rate with file B is not at least 10 percentage points higher than with file A.
2. On the plain fact (v-3), fewer answers are right with file B than with file A.
3. The basis is stated as often with file A as with file B (a difference of less than 10 percentage points, over v-1, v-2 and v-4).

Any of these is published, and the claim is changed.

## Limits, and whether they were chosen

| Limit | Which | Why, or what was done |
|---|---|---|
| The models had no web access | Our choice | All had the same data, so different answers come from different choices, not from different sources |
| File B has the rules but no results | Our choice | Otherwise an answer could be read from the results instead of worked out with the rules |
| The answers to v-4 were known to differ | Our choice | It is the example shown to readers, so it is tested properly and reported separately. v-1 to v-3 were not tried on any language model before the test was fixed |
| On v-1, only the worst economy is scored | Our choice | China is best on every measure checked, so the best cannot separate the files. This was calculated after the question was written, and the question was not changed |
| The models were reached through OpenRouter, not the companies' own apps | Our choice | Every request has the same wording and settings, and others can repeat it |
| 43 replies were cut off in the first run | Our mistake | The length limit was too low. Only those 43 were asked again, with a higher limit, before any result had been seen (details below) |
| The same expert wrote the rules and the questions | A weakness that remains | The rules were fixed the day before the questions were written. A second expert would be better |
| The programs were written with Claude, and a Claude model is one of the six | A weakness that remains | The programs were fixed before the first run and are public, and the vertical domain expert judges the sample |
| Whether this basis is the only right one | Not what the test is for | The test asks whether written rules make answers agree and show their basis |
| How well the Governed RAG answers as built | Not what the test is for | Each file is given to the model whole, without a search |

### Notes after the results (19 December 2026)

- On v-1 every reply had to name one worst economy, with no option for a tie. With files B and C most replies said that the UK and the euro area are about level (21 and 24 of 30, against 4 of 30 with file A), so the agreement rate counts a tie as disagreement. This is our mistake. The first of the three results still counts against us, because it was fixed beforehand.
- On v-2 all 30 replies with file A said yes, so the agreement rate could not rise. This is also our mistake.

### The 43 replies asked again

The first run ended at 12:37 on 18 December 2026: 360 replies, 58.07 dollars (`replies-first-run.jsonl`). 42 replies reached the limit of 24,000 tokens and one ended in an error. 29 of them are from file B, 8 from file A and 6 from file C; 28 are from Gemini 4 Neon, 9 from DeepSeek V4 Pro and 6 from Qwen4 Max. Leaving them out would have made the comparison of files A and B unfair.

They were asked again with the same wording and a limit of 80,000 tokens (`repeat_cut_off_replies.py`, `replies-repeated.jsonl`). `replies.jsonl` is the first run with those 43 replaced: 360 replies, all with an answer. The whole test cost 77.13 dollars.

`frozen.json` has the SHA-256 of the three files, the plan and both programs.
