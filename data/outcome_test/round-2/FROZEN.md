# Outcome test, round 2: frozen files

Frozen on 17 December 2026, before the questions were written. Neither file changes after this commit.

| File | Contents | SHA-256 |
|---|---|---|
| `file-1-data-and-passages.md` | Data and 57 passages | `b903d61b38e664d064c362bfbe30f89386313c0c44400d5a4dbdcd7e4c54ce2e` |
| `file-2-with-definitions-rules-ratings.md` | The same, plus definitions, rules, formulas, model results and data quality ratings | `78a085ef6a2f390122ee9a816eaf8ce16529513f8f341366e11f56651b59fa1e` |

Change since round 1: the euro area series for PPPs, hours and employment were missing from the data, so one question could not be answered from file 1. They were added to the data, which is the same in both files.

`check_files.py` recalculates the 4,082 model results in file 2 from the data in file 1. None differ.

## Questions and answers

The 12 questions (`questions.txt`) were written by the vertical domain expert after both files were frozen. The reference answers and marking rules were also fixed before any run; they were added after marking as `reference-answers.md`. Their SHA-256, recorded before the runs:

`e42d4f140436e47619731941f4798e76822a4a6e49ec9160af2c373478580fbf`
