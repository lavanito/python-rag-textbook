# Results of the variation test

Four questions were put to six AI models, five times each, with the same public data. This was done both without and with our written rules (such as the formula for real NNI per head).

We expected more agreement on the answers to two of three questions, but only on one was there more agreement. Agreement is hard to expect when the true answer is a near tie, or when the question leaves the choice of years open. The fourth question, on US growth in 2023, was there to check that the rules did no harm.

- **"How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?"** Without the rules, there was no number in 10 of the 30 answers, and the numbers in the other 20 were between 14% and 151%. With the rules, the number was about 223% in 29 of the 30. It is more than 100% because GDP per head grew more than twice as fast as NNI per head.
- **"Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?"** China was named as the best in almost every answer. Without the rules, the UK was named as the worst in 27 of the 30 answers. With the rules, the euro area was named as the worst in 23 of the 30 (UK and euro area's numbers were close).
- **"Is the US economy doing much better than the euro area in recent years?"** The answer was yes in all 30 without the rules, and in 29 of the 30 with them. The years compared differed more with the rules, because there was no rule for "recent years".
- **"How fast did the US economy grow in 2023?"** The correct answer is 2.9%. It was given in 28 of the 30 answers without the rules, and in all 30 with them.
- **Data quality ratings** were shown in 114 of the 120 answers with the rules, but only in 13 were they near the start.

We also expected the source, years and formula to be shown more often with the rules. This could not be settled: our word lists and the expert's judgement of 36 answers did not agree.

A third set of answers, with our own results supplied as well, is in the files. The method and its limits are in `README.md`.

The tests use data frozen as of 8 October 2026, from published editions of the World Bank WDI and the Penn World Table. They test the methods, so they are not run again when the data is revised. The files supplied to the models rate growth in 2024 and 2025 High; since 20 December 2026 it is rated Medium.
