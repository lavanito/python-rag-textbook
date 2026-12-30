# Sources for the pictures

Here you will find the edition and full source of every figure in the pictures published with the articles on the Governed RAG. The sources of the quoted passages are in the [list of corpus sources](data/corpus/SOURCES.md).

**Edition of the data:** World Bank, World Development Indicators (WDI), edition of 8 October 2026; Penn World Table (PWT) 11.0. Licences: CC BY 4.0.

## Is the United States doing better than the euro area?

Figures from the stored reply `amb-01` in `app/data/bank_replies.json`.

| Measure | United States | Euro area | Unit | Source | Data quality rating |
|---|---|---|---|---|---|
| Real NNI per head, 2024 | 61759 | 40440 | dollars, at constant 2021 household-consumption PPPs | NNI model, from WDI; PPP series PA.NUS.PRVT.PP | Medium |
| Growth in real GDP, 2024 | 2.8 | 0.9 | log points | WDI, series NY.GDP.MKTP.KN | Medium |
| Real GDP per hour worked, 2023 | 84 | 75 | dollars, at constant 2021 PPPs | WDI, series NY.GDP.MKTP.PP.KD; hours from PWT 11.0 | Medium |

- **Real NNI per head** is gross national income less depreciation and less depletion of natural resources, as the World Bank defines adjusted net national income. Standard net national income does not deduct depletion. The 2024 figures are nowcasts: the ratio of NNI to GNI is held at its last published value.
- **Growth in real GDP: later official revisions, not in this edition.** United States: 2.8 log points is 2.8%; the US Bureau of Economic Analysis revised it to 3.0% on 30 September 2026 ([FRED, series A191RL1A225NBEA](https://fred.stlouisfed.org/series/A191RL1A225NBEA)). Euro area: 0.9 log points is 0.9%; Eurostat gave 1.3% on 18 December 2026 (dataset nama_10_gdp).
- **Recent years:** a figure for 2024 or 2025 is rated Medium at most, because later releases may revise it. Two years is the author's choice.
- **The euro area** is built from its 21 members, because WDI does not publish the series needed for the euro area as a whole.
- **Definitions** cite ESA 2010, paragraph 8.89, and the passages listed with the stored reply.

**Check against outside sources:** [data/figures_check.xlsx](data/figures_check.xlsx) has the raw data and the calculation of each figure, the book's and an outside one (US Bureau of Economic Analysis, Eurostat, OECD), read on 20 December 2026. The United States is ahead on all three measures in both.

**The data is frozen at this edition.** The book, the tests and the pictures all use it, so they agree with each other. The language model tests check the methods, so the language model is not run again when the data is revised. Later revisions are stated here.

The model and its data are at [nni-model](https://github.com/lavanito/nni-model): `nni_model/measures.py`, `nni_model/dqr.py`, `nni_model/data/`.

## Results of the demonstration version (picture "To get to full scale, work in stages")

Results of the demonstration version on 29 December 2026. `tests/test_full_scale_summary.py` counts each one again.

| Result | Source |
|---|---|
| 65 terms, each with one approved name, a definition and its source | `data/knowledge_graph/controlled_vocabulary.csv` |
| 134 questions | `data/question_bank/`: 56 in the question bank and 78 new questions |
| 29 failures found and recorded | [FAILURES.md](FAILURES.md) |
| Over 600 automated tests | `tests/`, run on every change |
| 125 facts in the knowledge graph, each with its evidence recorded | `data/knowledge_graph/abox_facts.csv`; `tests/test_boxes_rdf.py` also tests that a fact without evidence is caught |
| The passage search on a separate database server (Weaviate) | Chapter 16 (16.8): nine tests, run on 17 December 2026 |

## What it takes to add a measure or a country

- **A measure:** eight rows in six files for each of the two measures added on 17 December 2026 ([commit 5b481bf](https://github.com/lavanito/python-rag-textbook/commit/5b481bfb48b453e19df2b7c82b5efe09af9661dd)).
- **Rows are counted, not hours or money (the author's choice).** Hours in a small demonstration would mislead a budget holder about a full-scale version.
- **No seventh country has been added to test the count (a weakness that remains).** The count for a country is read from the six economies already there.
