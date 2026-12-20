# Sources for the pictures

Every picture states the edition of its figures. This page gives the full source of each one.

**Edition of the data:** World Bank, World Development Indicators (WDI), edition of 8 October 2026; Penn World Table (PWT) 11.0. Licences: CC BY 4.0.

## Is the United States doing better than the euro area?

Figures from the stored reply `amb-01` in `app/data/bank_replies.json`.

| Measure | United States | Euro area | Unit | Source | Data quality rating |
|---|---|---|---|---|---|
| Real NNI per head, 2024 | 61759 | 40440 | dollars, at constant 2021 household-consumption PPPs | NNI model, from WDI; PPP series PA.NUS.PRVT.PP | Medium |
| Growth in real GDP, 2024 | 2.8 | 0.9 | log points | WDI, series NY.GDP.MKTP.KN | Medium |
| Real GDP per hour worked, 2023 | 84 | 75 | dollars, at constant 2021 PPPs | WDI, series NY.GDP.MKTP.PP.KD; hours from PWT 11.0 | Medium |

- **Real NNI per head** is gross national income less depreciation and less depletion of natural resources, as the World Bank defines adjusted net national income. Standard net national income does not deduct depletion. The 2024 figures are nowcasts: the ratio of NNI to GNI is held at its last published value.
- **Growth in real GDP: later official revisions, not in this edition.** United States: 2.8 log points is 2.8%; the US Bureau of Economic Analysis revised it to 3.0% on 30 September 2026 ([FRED, series A191RL1A225NBEA](https://fred.stlouisfed.org/series/A191RL1A225NBEA)). Euro area: 0.9 log points is 0.9%; Eurostat now gives 1.3% (updated 18 December 2026, dataset nama_10_gdp).
- **Recent years:** a figure for 2024 or 2025 is rated Medium at most, because later releases may revise it. Two years is our choice.
- **The euro area** is built from its 21 members, because WDI does not publish the series needed for the euro area as a whole.
- **Definitions** cite ESA 2010, paragraph 8.89, and the passages listed with the stored reply.

**Check against outside sources:** [data/figures_check.xlsx](data/figures_check.xlsx) has the raw data and the calculation of each figure, ours and an outside one (US Bureau of Economic Analysis, Eurostat, OECD), read on 20 December 2026. The United States is ahead on all three measures in both.

**The data is frozen at this edition.** The book, the tests and the pictures all use it, so they agree with each other. The tests check the methods, so they are not run again when the data is revised. Later revisions are stated here.

The model and its data are at [nni-model](https://github.com/lavanito/nni-model): `nni_model/measures.py`, `nni_model/dqr.py`, `nni_model/data/`.

## At full scale, you design for measurement and accountability

Results of the demonstration version on 20 December 2026. `tests/test_full_scale_summary.py` counts each one again.

| Result | Source |
|---|---|
| 32 of 78 new questions read correctly in every part | `app/data/traces.json`, scores |
| 40 days to find one error | Labels of 7 November 2026, corrected on 17 December: `data/question_bank/parameters_17_december.jsonl`; Chapter 13, section 13.5.1 |
| 31 of 32 questions with a correct passage in the top three, from 57 passages | Chapter 15 (training score) |
| 8 rows in six files for each new measure | Counted in `data/definitions.csv` and `data/knowledge_graph/` |
