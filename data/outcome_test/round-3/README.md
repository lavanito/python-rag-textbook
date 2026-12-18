# Variation test (round 3 of the outcome test)

Fixed on 18 December 2026, before the first run. Questions, required answers and the three results against us: written or approved by the vertical domain expert, 08:12 and 08:14.

## What is tested

Do language models give different answers to the same question from the same data? Do written definitions, rules and data quality ratings make the answers agree more, and make their basis visible?

| File | Contents |
|---|---|
| A | Data and 57 passages (file 1 of round 2) |
| B | The same, plus definitions, rules, formulas and data quality ratings, but **no model results** |
| C | The same as B, plus the NNI model's results (file 2 of round 2) |

File B is file C with the section of model results removed and rule 1 shortened to match (`build_file_b.py`). The rules were frozen on 17 December, before these questions were written.

The test is 4 questions × 3 files × 6 language models × 5 rounds: 360 replies. One model is taken from each of six companies: the main version that fits the spending limit. They are in `plan.json` with the exact wording.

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

## A change after the first run (18 December 2026)

The first run was complete at 12:37: 360 replies, 58.07 dollars, no technical failures. The unchanged replies are in `replies-first-run.jsonl`.

43 of them gave no complete answer: 42 reached the limit of 24,000 tokens and one ended in an error. They were not spread evenly: 29 are from file B, 8 from file A and 6 from file C; 28 are from Gemini 4 Neon, 9 from DeepSeek V4 Pro and 6 from Qwen4 Max. Leaving them out would have made the comparison of files A and B unfair. The limit was our mistake, and it was not applied equally by the providers (some of Grok 4.7's replies are longer than it).

Only these 43 are repeated, with the same wording and a limit of 80,000 tokens (`repeat_cut_off_replies.py`). This was decided from the length of the replies, by model, file and question, before any answer, mark or agreement rate had been looked at.

## Limits, known before the run

- The questions and the rules come from the same expert. The test can show that the rules make answers agree and their basis visible. It cannot show that this basis is the only right one.
- The replies to v-4 differed in round 2, so it was chosen knowing that. It is reported separately. v-1 to v-3 are new and were not tried on any language model before this commit. Figures for them were calculated from the data after they were written, and they were not changed because of those figures.
- On v-1, China is best on every measure checked, so only the worst is scored.
- The models are tested through OpenRouter, not in the companies' own chat apps.
- The test is not of the Governed RAG as built.
- The program and the marking code were written with Claude, whose company's model is one of the six.

`frozen.json` has the SHA-256 of the three files, the plan and both programs.
