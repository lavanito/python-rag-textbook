# Failure log: 29 failures, how each was detected and what was done

Failures found while building and testing the Governed RAG, 7 November to 28 December 2026. Numbers 1 to 25 were recorded by 16 November, while Chapters 13 and 14 were built. The roles are defined in the [glossary](book/appB_glossary.md). Small errors in wording and counts are corrected without being listed here.

**What they show.** About a quarter were errors in the code. Most, 20 of 29, were found by reading, reviewing or comparing, not by a test.

**Numbers 26 to 29 took 40, 29, 60 and 32 days to detect.** Every automated test passed, because no test compared the label, the rating or the reason with its source, or gave the same question with straight and curly marks.

| How it was detected | Failures |
|---|---|
| Reading the results | 4, 5, 8, 9, 10, 13, 16, 18, 19, 20, 23, 24 |
| A score, a check or a test in code | 11, 12, 14, 15, 17, 21, 22, 25 |
| Reviewing the labels, rules and sources | 1, 3, 6, 7, 28, 29 |
| Comparing one record with another | 26, 27 |
| New questions, written after the rules were fixed | 2 |

Often the author noticed something odd, the AI coding assistant investigated, and the error was found.

In the demonstration version, the author did the work of both domain experts, and no software developer reviewed the code.

## Reading the question (Chapter 13)

| # | Failure | Evidence | What was done |
|---|---|---|---|
| 1 | The AI coding assistant wrote the rules and also the labels they were scored against | 5 of 28 labels were changed on review | The vertical domain expert approves the labels |
| 2 | The rules worked only on the questions they were written for | 21 of 28 known questions read right, 1 of 20 new ones | Scores on known and new questions are reported side by side |
| 3 | Growth was confused with levels | "How much has real NNI per head grown" was read as a question about the level | In Chapter 13, the prompt asks first for level or growth. In the demonstration version, where the question is read using code, 7 of 78 new questions were still read this way on 24 November |
| 4 | Terms used by economists were missing | "Deflator mix" was read as "other" | The terms were added |
| 5 | The name of a measure was misleading | `trend_gap_2007` was chosen because the question said "since 2007" | The measure was renamed |
| 6 | "Not available" was the reply to any question outside four measures | 12 of 28 questions | The reply gives an exact figure, a proxy or the best data to use, and escalates the question to the vertical domain expert |
| 7 | A proxy looked like the real figure | Employment ÷ total population looks like the employment rate | Flagged as a proxy, rated Low at most, with the difference stated |
| 8 | "The last 20 years" gave 21 years of growth | Growth in a year starts from the year before | A span of growth starts one year later |
| 9 | The code stopped on a euro area member with no row of its own | The archive edition | The euro area's last year is used |
| 10 | Too many digits | Ireland's population shown as 5395790.0 | Counts are whole numbers |
| 11 | A reading was scored as wrong although it gave the right figures | For "the latest data", the year was left blank; a blank year fetches the latest figures | A second score was added to count a reading as correct if the same figures are retrieved |
| 12 | Questions about revisions were missed | "Revised up" was read as the latest edition only | Words about revisions mean both editions |
| 13 | Too few digits | Japan's growth in 2024 shown as 1 log point, with parts of 0 and 1 | Rates have one more decimal place than levels |

## Writing the reply (Chapter 13)

| # | Failure | Evidence | What was done |
|---|---|---|---|
| 14 | A total was listed beside its own parts | Real GDP per head next to output per hour, hours and workers | Parts are shown as "of which" |
| 15 | The language model calculated, with the wrong sign | "Increased by 140", when the figure fell from 5710 to 5570 | Every difference is calculated in code |
| 16 | The language model accepted a false premise | Asked why two figures fell, it explained a fall; both had risen | The reply opens with a correction, from code |
| 17 | The language model escalated questions to the vertical domain expert when it should not | 7 of 14 replies | Decided in code |
| 18 | The language model added flags that were not in the data | 7 of 14 replies called a figure "estimated" or "proxy" | Flags come from code |
| 19 | With no year in the question, a year with no data was used | Hours data end in 2023; 2024 was tried | The last year with data is used |

## Checking the explanation (Chapter 14)

| # | Failure | Evidence | What was done |
|---|---|---|---|
| 20 | The language model repeated the figures instead of explaining them | 8 of 21 explanations | Open. The explanation is dropped if it fails the checks |
| 21 | The language model cited the figures as if they were a passage | 2 explanations | Open. The citation check drops them |
| 22 | All citations were put at the end | 6 of 21 explanations | An example of where to put them was added to the instructions |
| 23 | The checks dropped good explanations | "i.e." was read as the end of a sentence | Three of the checks were corrected on 16 November |
| 24 | The AI coding assistant said that work had started when it had not | The repository had not changed | Reported to the horizontal domain expert; the test questions were not opened until the code was fixed |
| 25 | A new threshold changed an earlier answer | A revision of 2.5 log points became "about the same" | Size bands based on past revisions |

## Found later

| # | Failure | Evidence | What was done |
|---|---|---|---|
| 26 | Three labels named a nearby measure, not the one asked for | Written on 7 November, found on 17 December | Every reply was compared with its question; two measures were added |
| 27 | The code rated Ireland's GNI and NNI Medium; the data quality statement rates them Low | The statement was signed off on 21 November; found on 20 December. 153 stored ratings were wrong | The code now follows the statement, and a test checks this rating |
| 28 | The reason for China's real GDP rating gave the figure for nominal GDP growth | Written on 26 October, found on 25 December, when the vertical domain expert read the source. The source gives about 1.8 points for nominal growth and about 2 for real growth | The reason now gives the real figure; no rating changed. Saved replies and test files keep the old wording, as a record |
| 29 | A question typed with a curly apostrophe, as phones often type it, could be read as the wrong type of question | "What was Japan’s GNI per head in 2019?" was read as a question about a definition. Written on 26 November, found on 28 December, when the vertical domain expert asked about curly marks in Chapter 3. Of 34 stored questions with an apostrophe or quotation marks, 17 were read differently with curly ones | The page now changes curly marks to straight ones before the question is read, and a test checks this. The code in Chapters 12 and 13 is kept simple and still has the fault |
