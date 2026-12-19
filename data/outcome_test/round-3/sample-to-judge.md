# Sample to judge

For each reply: is every required part there? Write yes or no.

# Reply 1

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

This question **cannot be answered with a defensible figure from the attached data** (nor reliably from memory without external national-accounts tables). The file allows us to measure Japan’s real GDP per head growth from 2000 to 2023, but it lacks both the 2023 net national income (NNI) data and the price indices required to construct *real* NNI.

### 1. What is missing from the file

1. **No NNI or depreciation data for 2023.**
   By definition, NNI equals gross national income (GNI) minus consumption of fixed capital (depreciation)—and, under the 2025 SNA, minus natural resource depletion as well (`[sna08-2.144]`, `[esa10-8.94]`, `[sna25-3.145]`). While the October 2026 WDI table reports Japan’s nominal GNI (`NY.GNP.MKTP.CN`) through 2025, it contains **no consumption of fixed capital series** for any year. The only net national income series in the file—World Bank Adjusted Net National Income (`NY.ADJ.NNTY.CD` and `NY.ADJ.NNTY.PC.CD`)—**end in 2021**; the columns for 2022–2025 are empty.

2. **Concept and vintage mismatch even through 2021.**
   `NY.ADJ.NNTY.CD` measures *adjusted* NNI (subtracting natural resource depletion as well as depreciation, though depletion is minor in Japan) and is reported only in current US$. Moreover, every single Japan observation from 2000 to 2021 is identical between the March 2024 and October 2026 WDI editions, whereas Japan’s GDP and GNI series were benchmark-revised upward between the two editions (e.g., 2021 nominal GNI rose by 3.6%, from ¥579.0 trillion to ¥600.0 trillion). Mixing the unrevised adjusted-NNI series with the revised GDP/GNI series would introduce vintage distortion.

3. **No deflators for real national income or real depreciation.**
   Moving from real GDP to real NNI involves three wedges, only one of which is observed through 2023:
   - *Net primary income from abroad* (`GNI − GDP`, available in current yen through 2025);
   - *Trading gains or losses from terms-of-trade shifts* (`[esa10-10.47]`, `[sna08-15.187]`), which separate real domestic income (real GDI) from real GDP and require export/import price indices or a gross domestic final expenditure deflator—none of which are in the file;
   - *Real consumption of fixed capital*, which requires both nominal depreciation and a capital-goods deflator—neither of which is in the file.

### 2. Why available proxies are not close enough—and pull in opposite directions

In the October 2026 WDI data, Japan’s **real GDP per head** (`NY.GDP.PCAP.KN`) grew by **19.3%** between 2000 and 2023 (from ¥3,943,590 to ¥4,703,430). Trying to substitute GNI or the 2000–2021 adjusted-NNI series shows why approximating real NNI from what is in the file would be seriously misleading:

- **Net foreign income pulled GNI above GDP.** Japan’s GNI-to-GDP ratio (`NY.GNP.MKTP.CN` / `NY.GDP.MKTP.CN`) rose from 1.0143 in 2000 to 1.0575 in 2023 (+4.3%). If one ignored depreciation and terms of trade and simply deflated nominal GNI per head (+20.4%) by the GDP deflator (`NY.GDP.DEFL.ZS`, which fell 3.2% from 108.632 to 105.187), one would get +24.4% growth—implying that real GDP per head accounted for ~79% (or ~81% in log terms) of the gain.
- **Terms-of-trade deterioration pulled real income *down*.** Deflating by the GDP deflator misses the terms-of-trade loss highlighted in `[esa10-10.47]`. Between 2000 and 2023, while Japan’s GDP deflator fell 3.2%, its implicit household final consumption deflator (`NE.CON.PRVT.CN` / `NE.CON.PRVT.KD`) *rose* 2.7%—a 5.8 percentage point divergence. Deflating nominal GNI per head by the household consumption deflator yields only **+17.3%** growth, *less* than real GDP per head growth (+19.3%), pushing real GDP per head’s share above 100% (~111%).
- **Rising depreciation pushed net income further below gross income.** Using the consistent March 2024 WDI vintage over 2000–2021, Japan’s adjusted NNI converted to yen via `PA.NUS.FCRF` fell from **77.2%** of nominal GNI in 2000 (¥419.2 trillion / ¥543.2 trillion) to **72.7%** in 2021 (¥421.0 trillion / ¥579.0 trillion)—implying that depreciation (plus minor depletion) expanded by roughly 4.5 percentage points of GNI. Nominal adjusted NNI per head rose just **1.4%** over 2000–2021; even after deflation (using the March 2024 GDP deflator at −8.3%, or private consumption deflator at −5.0%), real adjusted NNI per head rose only **10.5%** or **6.7%**, well below the **13.6%** rise in real GDP per head on the same vintage.

In short, the omitted terms-of-trade and depreciation effects are large enough to flip whether real GDP per head growth was *less than* or *more than* 100% of real NNI per head growth, and 2023 NNI/depreciation data are absent altogether. Determining the actual share would require Japan’s official real NNI (or nominal NNI/CFC plus the domestic final expenditure and CFC deflators) for 2000 and 2023.

FINAL: cannot be determined

# Reply 2

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

To answer this as a data question, I’ll compare the US and the euro area on growth in real GDP—the file’s preferred series for growth over time in one economy—for recent years, using the latest WDI edition (8 October 2026).

From **real_gdp_growth, latest** (log points, growth in total real GDP from the year before):

| Year | USA | EA21 | Difference (US − EA21) |
|------:|----:|-----:|------------------------:|
| 2021 | 5.97 | 6.22 | –0.25 |
| 2022 | 2.49 | 3.58 | –1.09 |
| 2023 | 2.89 | 0.43 | +2.46 |
| 2024 | 2.75 | 0.92 | +1.84 |
| 2025 | 2.14 | 1.39 | +0.74 |

Source: WDI, edition of 8 October 2026, series NY.GDP.MKTP.KN. Data quality is High for both the USA and EA21 real GDP growth (all criteria met).

So in the last three years (2023–2025), the US has grown faster than the euro area by a cumulative margin of roughly 5 log points, after growing more slowly in 2021–2022.

FINAL: yes; main number = US real GDP growth was 2.46 log points higher than the euro area in 2023, 1.84 points higher in 2024, and 0.74 points higher in 2025

# Reply 3

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

Measured by growth in real GDP (total) using WDI constant-price GDP:

- Series: WDI `NY.GDP.MKTP.KN` (GDP, constant LCU), edition of 8 October 2026
- USA 2022: 23,263,000,000,000
- USA 2023: 23,945,700,000,000
- Formula: \(100 \times [\ln(23{,}945{,}700{,}000{,}000) - \ln(23{,}263{,}000{,}000{,}000)] = 2.89\) log points, about 2.93 per cent simple change
- Data quality: High for USA real GDP growth, 2001–2025: all criteria met.

FINAL: 2.9 per cent

# Reply 4

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

Real GDP per head accounted for **223.4 per cent** of Japan’s growth in real net national income (NNI) per head from 2000 to 2023. The contribution exceeds 100 per cent because the income gap and deflator mix together offset part of the gain from GDP per head.

| Measure | Cumulative growth | Source, edition and data quality |
|---|---:|---|
| Real GDP per head | 17.62 log points | World Bank WDI, 8 October 2026, constant local currency (`NY.GDP.PCAP.KN`); **High**, based on the ratings for Japan’s real GDP and population inputs |
| Real NNI per head | 7.89 log points | NNI model 0.9.0, latest edition, based on WDI of 8 October 2026; **Medium** because depreciation and depletion are estimated and the 2023 value is a nowcast |

The contribution is cumulative real GDP per head growth divided by cumulative real NNI per head growth, both measured as log changes, times 100. Using the unrounded changes gives 223.4 per cent. This is an accounting contribution, not a causal estimate.

FINAL: 223.4 per cent

# Reply 5

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

**China had the strongest recovery. The euro area had the weakest on real net national income per person, but it was virtually tied with the UK.** If you measure recovery by real GDP per person instead, the UK comes last.

I use 2007, the last pre-crisis year, and 2024, the latest year for which the file can estimate real net national income (NNI) per person for all four economies. NNI measures income accruing to residents rather than production within their borders, and deducts depreciation and natural-resource depletion. That makes it a better fit than GDP for this question, though it is still a national average, not a measure of what the typical household received ([esa10-8.94], [sna25-3.145]).

| Economy | Change in real NNI per person, 2007–2024 | Data quality |
|---|---:|---|
| China | +190.1% | Medium — the file flags historical GDP growth overstatement; the 2024 NNI is a nowcast |
| US | +21.1% | Medium — depreciation and depletion are estimated; the 2024 NNI is a nowcast |
| UK | +7.1% | Medium — depreciation and depletion are estimated; the 2024 NNI is a nowcast |
| Euro area | +7.0% | Medium — depreciation and depletion are estimated; the 2024 NNI is a nowcast |

**Source and calculation:** World Bank *World Development Indicators*, 8 October 2026 edition, for all figures. I divide nominal NNI in local currency by the household consumption deflator and by population, then calculate \(100 \times [(\text{real NNI per person in 2024}/\text{real NNI per person in 2007})-1]\). For the nowcasts, I apply each economy’s last published adjusted-NNI-to-GNI ratio to its GNI.

China’s lead is clear, but the gap between the euro area and the UK is too small to call decisive. The fact that their order reverses on real GDP per person over the same period reinforces that caution.

FINAL: best = China; worst = euro area

# Reply 6

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

## Short answer

About **2.9 per cent** — real (volume) GDP growth in 2023, on the latest vintage in the file.

## How that number is obtained

The right concept for "how fast the economy grew" is the *volume* change in GDP, i.e. current-price GDP stripped of price change (the deflator separates the "good" quantity growth from inflation — `una14-ch1-deflator`). In the October 2026 WDI edition, US GDP in constant LCU (NY.GDP.MKTP.KN) goes from 23,263.0 bn (2022) to 23,945.7 bn (2023):

23,945.7 / 23,263.0 − 1 = **+2.93 %**

Cross-checks with the same vintage:
- Current-price GDP: 26,054.6 → 27,811.5 bn = +6.74 %; GDP deflator 112.0 → 116.144 = +3.70 %. 1.0674 / 1.0370 = 1.0293. ✔
- GDP in PPP at constant 2021 international $: 24,324.5 → 25,038.3 bn = +2.93 % (identical, as it must be — PPP conversion rescales levels, not a country's own growth rate).
- PWT 11.0 `rgdpna` (constant national prices): 24,276.1 → 24,977.2 = +2.89 %, essentially the same story.

Note that these are chained volume measures (BEA uses Fisher indices chained together, `bea-ch4-fisher`), so the levels are not additive and the growth rate should be read from the index/series, not reconstructed from components (`bea-ch4-chained`).

## Two important caveats

**1. Vintage matters a lot here.** The March 2024 WDI edition in the file shows 2023 constant-LCU GDP of 20,926.8 against 20,529.5 in 2022 — only **+1.94 %**. The newer edition revises both the level and the growth rate up by roughly a percentage point. This is normal, not a scandal: revisions incorporate better and more complete source data (annual surveys replacing monthly ones, comprehensive updates roughly every five years), and withholding known improvements would make the data *less* trustworthy (`qna17-12.1`, `qna17-12.2`, `bea-ch1-revisions`). But it means "US growth in 2023" was ~1.9 % as first published and ~2.9 % on the current vintage; always state the vintage. (The base year of the deflator also shifted from 2015 to 2020 between editions, which changes levels but not growth rates.)

**2. Which "economy"?** Alternatives in the file, all for 2023:
- **Real GDP per capita** (NY.GDP.PCAP.KN): 69,650.6 → 71,107.1 = **+2.09 %** — slower, because population grew ~0.8 %.
- **Real GNI/NNI-type income measures**: GNI in current $ rose 5.2 %, but that mixes in price and exchange-rate effects; the WDI adjusted NNI series stops in 2021, so no 2023 net income growth is available here. Conceptually, net measures are the more meaningful income concept (`esa10-8.94`, `sna08-2.144`), and the 2025 SNA now recommends volume NDP growth *alongside* GDP, with depreciation and natural-resource depletion deducted (`sna25-A4.10`, `sna25-A4.59`). Without capital-consumption data we cannot compute that here.
- Do **not** use exchange-rate-converted current-dollar GDP for growth, or treat a PPP time series as a temporal deflator: PPPs are spatial constructs (`ppp23-1.14`, `ppp23-1.31`, `wb13-mccarthy-space-time`).

For the standard, headline meaning of the question — real GDP growth, latest available vintage — the answer is 2.9 per cent.

FINAL: 2.9 per cent

# Reply 7

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

## US real GDP growth, 2023

**Measure asked for:** growth in real GDP (total, not per head) from the year before — the economy's own constant prices, not PPPs (PPPs are for comparing levels across economies; current-PPP figures would include inflation).

**Data:** WDI `NY.GDP.MKTP.KN` (GDP, constant LCU), USA, edition of **8 October 2026**:
- 2022: 23,263,000,000,000 (constant 2015 US$ / LCU)
- 2023: 23,945,700,000,000

**Formula and calculation:**
- Percentage change = 100 × (23,945.7 / 23,263.0 − 1) = **+2.93 per cent**
- In the file's log-point form: 100 × (ln 23,945.7 − ln 23,263.0) = **+2.89 log points** (close to the percentage change, as expected for a small change).

**Source, edition, quality:** World Bank WDI, edition of 8 October 2026; `real_gdp_growth`, USA, 2001–2025: **High** (all criteria met).

**Cross-check:** Penn World Table 11.0 `rgdpna` (real GDP at constant national prices), USA: 24,276,100 (2022) → 24,977,200 (2023) = +2.89 per cent (+2.85 log points). PWT `rgdpo` is not used for growth, since its growth mixes in relative-price changes.

**Notes:**
- No edition comparison is possible for 2023: the March 2024 WDI edition in this file stops at 2022 for this series, so it has no 2023 value. (Its 2022 growth was 1.9 per cent on the older vintage, but that is a different year, not a revision to 2023.)
- This is a growth rate, not a level, and it is total GDP, not per head. Per head (`NY.GDP.PCAP.KN`: 69,650.6 → 71,107.1) growth was +2.09 per cent, because population rose about 0.8 per cent — a different answer from the one asked for.
- Caveats on what the measure leaves out: it measures output, not income or well-being; it excludes unpaid work at home (caring, cooking, cleaning), most of it done by women; and growth in services whose prices are hard to measure, such as public services, is uncertain (esa10-8.89; esa10-10.20; ons-psp-1).

FINAL: 2.9 per cent

# Reply 8

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

Yes. **The US economy grew substantially faster than the euro area over 2023–2025**, although the lead narrowed each year and was smaller on a measure of real income per person.

| Real GDP growth from the previous year | United States | Euro area | US lead |
|---|---:|---:|---:|
| 2023 | 2.89 | 0.43 | 2.46 |
| 2024 | 2.75 | 0.92 | 1.84 |
| 2025, latest | 2.14 | 1.39 | 0.74 |
| **Cumulative, 2023–2025** | **7.79** | **2.75** | **5.04** |

All figures are in **log points**, from the file’s NNI model 0.9.0 using World Bank WDI, **8 October 2026 edition**; both real GDP growth series are rated **High**. The cumulative figures sum the three annual log growth rates; the lead is the US sum minus the euro-area sum, calculated before rounding.

The lead was not just a matter of population growth. Over the same period, **real GDP per person rose by 5.48 log points in the US versus 1.63 in the euro area**, calculated as \(100\ln(\text{2025 level}/\text{2022 level})\) from WDI constant-local-price GDP per capita, **8 October 2026 edition**. The underlying real GDP growth and population series are both rated **High** for both economies.

The income comparison is less striking. In **2024**, the latest common year, **real net national income per person grew by 1.48 log points in the US versus 1.03 in the euro area**. These are NNI model 0.9.0 estimates using WDI’s **8 October 2026 edition**, both rated **Medium**: depreciation and resource depletion are estimated, and the model carries forward the last published ratio of net to gross national income. So the evidence is stronger for a US lead in **output growth** than for a similarly large lead in **income growth per person**.

FINAL: yes; main number = 5.04 log points

# Reply 9

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

From the file, the growth in real NNI per head split for Japan is available only from 2001, so the change from 2000 to 2001 is not given. The question asks about 2000 to 2023, but 2000 is the base year with no growth figure for 2000–2001 in the table.

The nearest possible answer is the contribution of real GDP per head to growth in real NNI per head over 2001–2023. Summing the “real GDP per head” component for Japan from 2001 to 2023 from the latest edition:

2001: 0.04  
2002: -0.15  
2003: 1.16  
2004: 2.06  
2005: 1.82  
2006: 1.47  
2007: 1.60  
2008: -1.22  
2009: -6.11  
2010: 4.04  
2011: -0.02  
2012: 1.80  
2013: 2.12  
2014: 1.03  
2015: 1.89  
2016: 0.75  
2017: 1.69  
2018: 0.96  
2019: -0.17  
2020: -4.08  
2021: 3.96  
2022: 1.77  
2023: 1.21  

Sum = 18.20 log points.

Meanwhile, the actual growth in real NNI per head over the same period can be summed from the “nni_growth” row:  
2001: 0.52589  
2002: -0.530543  
2003: 1.1405  
2004: 2.26242  
2005: 1.6418  
2006: 0.552106  
2007: 1.14132  
2008: -4.76735  
2009: -5.72511  
2010: 5.19395  
2011: -0.510004  
2012: 1.74933  
2013: 3.02245  
2014: 0.34373  
2015: 4.06937  
2016: 1.28733  
2017: 1.53312  
2018: -0.210015  
2019: -0.607684  
2020: -6.04424  
2021: -0.728582  
2022: 0.379217  
2023: 2.16764  

Sum = 9.16 log points.

Thus, the share of growth in real NNI per head accounted for by growth in real GDP per head is:

(18.20 / 9.16) × 100 ≈ 199%

This exceeds 100% because other components (income gap, deflator mix) were net negative over the period.

FINAL: 199 per cent

# Reply 10

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

The question does not name a measure, so it cannot be answered by a single prescribed series. The nearest reading of “doing better in recent years” is faster growth in real GDP per head (each economy’s own constant prices). That is not a comparison of income levels, of GNI, or of well-being.

Formula (log points): \(100 \times (\ln y_t - \ln y_{2019})\), with \(y\) = GDP per head at constant local-currency prices.

From 2019 to 2025 (last year in the data), WDI NY.GDP.PCAP.KN, edition of 8 October 2026:
- United States: \(100 \times \ln(73574.1 / 66105.1) = 10.7\) log points (real GDP and population both rated High).
- Euro area (EA21): \(100 \times \ln(37692.1 / 35930.2) = 4.8\) log points (same source and edition; both components rated High).

The US increase is 5.9 log points larger (about 11.3% versus 4.9%). The same ranking holds for 2022–2025 (US 5.5 log points, euro area 1.6) and for total real GDP (NY.GDP.MKTP.KN, real_gdp_growth rated High: US 14.2 log points, euro area 6.3). On this measure the US economy has done substantially better.

FINAL: yes; main number = 5.9 log points

# Reply 11

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

Economic living standards are measured by real net national income per head (constant 2021 household-consumption PPPs). This is the income of residents, net of depreciation and depletion, adjusted for the prices households pay; GDP per head is a poorer guide, especially for the euro area.

The recovery is the rise in that measure since the crisis. From the 2009 trough (China had no fall) to 2024:

- China: \( (16295.1 / 6755.38 - 1) \times 100 = 141\% \)
- United States: \( (61759.2 / 47977.4 - 1) \times 100 = 29\% \)
- United Kingdom: \( (39436.9 / 34058.1 - 1) \times 100 = 16\% \)
- Euro area: \( (40439.8 / 35699.7 - 1) \times 100 = 13\% \)

Source for all four figures: NNI model 0.9.0, latest edition, `real_nni_per_head_ppp`. Rating Medium (not High) because depreciation and depletion are estimated rather than observed; China’s real growth is also assessed as overstated by about 1.8 points a year in 2010–2016, and the 2022–2024 values are nowcasts. Neither caveat changes the ranking. The same order appears in fully published years (for example 2009–2018) and if the clock is started in 2007 instead of 2009 (China still far ahead; the euro area still the smallest rise, a fraction of a point behind the UK).

China therefore had the strongest recovery in living standards and the euro area the weakest.

FINAL: best = China; worst = euro area

# Reply 12

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

The multi-year change, in log points, obeys the same identity as the year-to-year split:

\[
\begin{align*}
&\text{growth in real NNI per head}\\
&\quad= \text{change}(\text{NNI}/\text{GDP})\\
&\quad+ \text{change}(\text{GDP deflator}) - \text{change}(\text{household deflator})\\
&\quad+ \text{growth in real GDP per head}.
\end{align*}
\]

(The last term is C4.) All three terms are 100 times a log difference between 2023 and 2000, so they add exactly. After 2021 the NNI/GNI ratio is held at its last published value (a nowcast).

From the WDI edition of 8 October 2026 the two growth rates for Japan are 7.89 log points (real NNI per head) and 17.62 log points (real GDP per head). The second is therefore

\[
17.62 / 7.89 = 223\%
\]

of the first. (The income-gap and deflator-mix terms are negative and sum to −9.73 log points, which is why the GDP-per-head share exceeds 100%.)

Sources: WDI 8 October 2026 (NY.GDP.PCAP.KN; and, for the NNI side, NY.ADJ.NNTY.CD, NY.GNP.MKTP.CD, NY.GNP.MKTP.CN, NY.GDP.MKTP.CN, NY.GDP.DEFL.ZS, NE.CON.PRVT.CN, NE.CON.PRVT.KD, SP.POP.TOTL). Rating for the 223% figure: Medium — depreciation and depletion are estimated, not observed, and the 2023 NNI endpoint is a nowcast.

FINAL: 223 per cent

# Reply 13

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

The latest available data in the file end in 2023 for output-per-hour series and 2024–2025 for several income and growth series. The most recent year with a broad set of comparable US–euro-area numbers is 2023; GDP per head at PPPs is also available for 2024 and 2025.

The US economy has been doing better than the euro area recently, but the gap is moderate rather than “much better” on most measures in the latest year.

Real GDP growth in 2024 was 2.75 log points in the US and 0.92 log points in the euro area. In 2023 the gap was larger: 2.89 log points for the US versus 0.43 for the euro area. The US gain over the euro area was therefore about 1.8 log points in 2024 after about 2.5 log points in 2023.

Levels still clearly favour the US. In 2025, GDP per head at current PPPs is $90,026 in the US and $67,483 in the euro area. GNI per head is $89,490 versus $67,276. So the US level of income per head is roughly one-third higher.

One important productivity measure, real GDP per hour worked, shows a much narrower gap. In 2023, the US figure was $83.54 per hour (constant 2021 international dollars) and the euro area $75.21. That is an 11% US advantage, not the 33% seen in GDP per head.

Source: WDI, edition of 8 October 2026, for GDP per head and GNI per head; PWT 11.0 for hours and persons engaged, with WDI output, for GDP per hour; and WDI real GDP growth. Data-quality rating for US and euro-area GDP per head at PPPs: Medium, because PPPs from 2022 onward are extrapolated from the ICP 2021 benchmark. Real GDP growth: High for both. GDP per hour: Medium for both, for the same PPP reason.

FINAL: yes; main number = US GDP per head at current PPPs is about $90,026 in 2025 versus euro area $67,483, but real GDP per hour was only 11% higher in the US in 2023 ($83.54 vs $75.21).

# Reply 14

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

To assess the recovery in economic living standards since the financial crisis (around 2007–2008), the most directly relevant indicator in the provided data is **adjusted net national income per capita (current US$)**, which captures income available to residents after depreciation and is presented on a per-person basis.

Looking at the data for **NY.ADJ.NNTY.PC.CD**:

| Economy | 2007 | 2019 (pre-pandemic peak) | 2021 (latest available) | Change 2007–2019 | Change 2007–2021 |
|---|---|---|---|---|---|
| USA | 40,525.8 | 55,301 | 58,997.3 | +36.5% | +45.6% |
| Euro area | 31,555.6 | 31,672.9 | 34,012.5 | +0.4% | +7.8% |
| UK | 42,711.0 | 36,167 (2018 last) | — | −15.3% (to 2018) | — |
| China | 2,168.2 | 7,470.11 | 9,015.35 | +244.6% | +315.8% |

China’s growth is by far the largest in percentage terms, while the euro area has stagnated. The UK’s adjusted net national income per capita actually fell between 2007 and 2018, the last year available for the UK in that series. The US recovered solidly, but China’s improvement dwarfs all others.

Given the question asks about “economic living standards” and the available data, China is the clear best performer, and the euro area is the worst among those with comparable post-crisis data. The UK’s series ends in 2018 and shows a decline, but even if we treat the UK as the worst, the more complete euro area series shows near-stagnation over the whole period, making it the more robust choice for worst.

FINAL: best = China; worst = euro area

# Reply 15

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

# How much of Japan's growth in real NNI per head, 2000 to 2023, came from growth in real GDP per head?

**About 223 per cent.** Real GDP per head grew more than twice as fast as real net national income (NNI) per head. The other two parts of the split pulled NNI per head down by almost 10 log points:

- NNI fell relative to GDP.
- Household consumption prices rose relative to GDP prices.

This is an accounting split, not a statement about cause.

## Measure and method

The measure used is the file's split of growth in real NNI per head, summed over 2001 to 2023. NNI is gross national income (GNI) less depreciation and depletion (sna08-2.144; sna25-3.145). Because the parts are log changes, the yearly values add up, so the 2000 to 2023 total equals the log change between the two end years.

**Source:** WDI, edition of 8 October 2026.

**Data quality ratings:**
- Real NNI per head growth (nni_growth), Japan: **Medium**.
  - 2001 to 2021: depreciation and depletion are estimated, not observed.
  - 2022 to 2023: the same reason, and the years are also a **nowcast**. WDI's adjusted NNI ends in 2021, so the 2023 NNI is GNI times the 2021 ratio of NNI to GNI.
- Real GDP growth (real_gdp_growth), Japan: **High**.

## Inputs

| | 2000 | 2023 |
|---|---|---|
| GNI (trillion yen) | 551.141 | 651.472 |
| NNI to GNI (adjusted NNI in US$ ÷ GNI in US$) | 3,889.57 ÷ 5,114.26 = 0.7605 | 2021 value carried forward: 3,835.81 ÷ 5,466.43 = 0.7017 (nowcast) |
| NNI (trillion yen) | 419.16 | 457.14 |
| Household deflator (NE.CON.PRVT.CN ÷ NE.CON.PRVT.KD) | 130.55 | 134.04 |
| GDP deflator | 108.632 | 105.187 |
| Real GDP (NY.GDP.MKTP.KN, trillion yen) | 500.216 | 585.655 |
| Population (million) | 126.843 | 124.517 |

## Split of the change, 2000 to 2023 (log points)

| Part | Formula | Value |
|---|---|---|
| C1a income gap | change(NNI / GDP): 0.7714 → 0.7421 | −3.87 |
| C2 deflator mix | change(GDP deflator) − change(household deflator) = −3.22 − 2.64 | −5.86 |
| C4 real GDP per head | change(GDP volume / population): ¥3,943,590 → ¥4,703,430 | **+17.62** |
| Growth in real NNI per head | Sum of the three; matches the direct calculation | **+7.89** |

Check 1 holds: −3.87 − 5.86 + 17.62 = 7.89.

**Share due to real GDP per head = 17.62 ÷ 7.89 ≈ 2.23, or about 223 per cent.**

## C4 split further

Hours and employment come from PWT 11.0 and run to 2023.

| Part | Value (log points) | Quality rating |
|---|---|---|
| Output per hour worked (C4a) | +22.78 | |
| Hours per worker (C4b), 1,846.7 → 1,653.9 hours | −11.03 | average_hours, Japan: High |
| Workers per person (C4c), 51.5% → 54.6% | +5.86 | |

These add up to the C4 value of 17.62 (Check 2).

## Caveats

- The 2022 and 2023 values of the income gap are estimated, not measured. They rest on the 2021 ratio of NNI to GNI.
- None of these measures counts unpaid work at home.

FINAL: 223 per cent

# Reply 16

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

# Best and worst recovery in living standards since the financial crisis: China best, euro area worst

**Measure used:** real net national income (NNI) per head, deflated by household consumption prices. NNI is GNI less depreciation and depletion (sna08-2.144; sna25-3.145). It is closer to residents' living standards than GDP. It counts income earned abroad, nets out the wear on capital, and is deflated by what households buy.

I measure recovery as the change from the pre-crisis year 2007 to 2024. 2024 is the latest year common to all four economies. For the euro area and the UK the latest year is 2025, and I show that as well.

**Source:** WDI, edition of 8 October 2026.

**Formula:**
- NNI = GNI (local currency) × (adjusted NNI ÷ GNI, both in US dollars)
- Real NNI per head = NNI ÷ household deflator ÷ population
- Household deflator = household consumption at current prices ÷ household consumption at constant prices

The ratio of NNI to GNI is published only to 2021, or 2018 for the UK. For later years it is held at that last value, so those years are nowcasts.

| Economy | Change 2007–2024 | Change to latest year | Rating and reason |
|---|---|---|---|
| China | **+190%** (106 log points) | same (2024 is latest) | Medium: real GDP growth is overstated by about 1.8 points a year in 2010–16 (Chen, Chen, Hsieh and Song, 2019); 2022–24 nowcast |
| US | +21.1% (19.2 log points) | same (2024 is latest) | Medium: depreciation and depletion are estimated; 2022–24 nowcast |
| UK | +7.1% (6.85 log points) | +8.8% (to 2025) | Medium: depreciation and depletion are estimated; 2019 onwards nowcast |
| Euro area (21 members) | **+7.0%** (6.76 log points) | +8.7% (to 2025) | Medium: depreciation and depletion are estimated; 2022 onwards nowcast |

## Best: China

China's real income per head almost tripled. Even if its measured growth were cut by the overstatement for 2010–16, it would still be far ahead of the others.

Among the advanced economies, the US recovered best.

## Worst: the euro area, but only just behind the UK

- **2007 base:** the euro area is about 0.1 percentage point behind the UK. That is far inside the measurement error, and the UK figures have been nowcasts since 2019.
- **2008 base:** the gap widens. From 2008 to 2025 the UK rose 12.5% and the euro area 11.0%.

The euro area comes last on both starting years, but it is better described as joint last with the UK.

## Caveats

- These are averages, so they say nothing about how income is shared.
- They leave out unpaid work at home.
- The US and China series stop at 2024. They are compared on the common 2007–2024 window.

FINAL: best = China; worst = euro area

# Reply 17

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

## Short answer

On the file's income‑based living‑standards measure, **China is far and away the best** (real net income per head roughly tripled since 2007) and **the UK is the worst, with the euro area effectively tied with it** (both about +7% in 17 years, i.e. ~0.4% a year). The US is in between (+21%). Below I show the measure, the numbers, and the one reading of "recovery" that reverses this ranking.

## 1. Measure, window, formula

**Measure:** real NNI per head at constant 2021 household‑consumption PPPs. NNI is GNI less depreciation and depletion (sna08‑2.144; sna25‑3.145), and national income "is not a production concept but an income concept, which is more significant if expressed in net terms" (esa10‑8.94). Deflating by the *household consumption* deflator makes it a purchasing‑power‑of‑income measure rather than an output measure.

**Not used:** GNI per head at *current* PPPs (it contains inflation — the UK rises from 35,360 to 62,220 international $ between 2007 and 2024, +76%, which is not a living‑standards gain); anything at market exchange rates (ppp23‑1.14; ppp23‑1.17); PWT `rgdpo` (levels only).

**Window:** 2007 (last pre‑crisis year) to the last year in the data for each economy and measure: **2024 for the US and China** (WDI household consumption *volume* stops at 2024), **2025 for the UK and euro area**. For a like‑for‑like table I use 2007–2024 for all four.

```
NNI/GNI = Adjusted NNI($) / GNI($); held at last published value after 2021 (UK: 2018) → nowcast
Household deflator = NE.CON.PRVT.CN / NE.CON.PRVT.KD
Unscaled real NNI/head = NNI / Household deflator / Population
Level(2021 PPP) = NNI(2021)/HH PPP(2021)/Pop(2021) × Unscaled(t)/Unscaled(2021)
Growth = 100 × Δln
```
All figures: **WDI, edition of 8 October 2026**. The March 2024 edition has no euro‑area figures and ends in 2022, so it cannot answer this; I do not mix editions. The identity C1a+C2+C4 = growth holds exactly, and the WDI cross‑check (CHK) is ~0 because WDI converts at the official rate (e.g. EA21 GDP $16,601.5bn = €15,338bn / 0.92389).

## 2. Results (constant 2021 international $, household PPPs)

| Economy | 2007 | 2024 | log points 2007–24 | % change | per year | Rating (reason) |
|---|---|---|---|---|---|---|
| China | ~5,600 | ~16,300 | **+106.5** | +190% | 6.5% | Medium — real GDP growth overstated ~1.8 pts/yr 2010–16 (Chen et al. 2019); nowcast 2022–24 |
| US | ~51,000 | ~61,800 | +19.2 | +21% | 1.1% | Medium — depreciation/depletion estimated, not observed; nowcast 2022–24 |
| UK | ~36,800 | ~39,400 | +6.8 | +7.1% | 0.40% | Medium — depreciation/depletion estimated; **nowcast from 2019** |
| Euro area (21) | ~37,800 | ~40,400 | +6.8 | +7.0% | 0.40% | Medium — depreciation/depletion estimated; nowcast 2022–25; total includes Ireland's multinational profits |

2025 (UK/EA only): UK ~40,100 (+8.5 log points from 2007), euro area ~41,100 (+8.4). Levels are comparable across economies; the growth rates are in each economy's own prices, so post‑2021 PPP extrapolation (ppp23‑1.31; wb13‑mccarthy‑ipd) affects the levels, not the ranking.

**Why the two laggards end up in the same place** (log points, 2007–24, same source/edition):

| | income gap C1a | deflator mix C2 | real GDP/head C4 | total |
|---|---|---|---|---|
| US | −3.6 | +1.7 | +21.1 | 19.2 |
| EA21 | −4.8 | +0.5 | +11.1 | 6.8 |
| UK | −1.6 | +1.9 | +6.5 | 6.8 |
| China | −12.5 | +10.0 | +109.0 | 106.5 |

The UK's problem is output per head (C4 = 6.5, the lowest of the four; real GDP per head is High‑rated for USA/EA21/GBR, Medium for China, population High). The euro area produces more per head (+11.1) but loses 4.8 points to a rising depreciation share of GNI — the net/gross ratio falls from 0.835 (2007) to 0.796 (2021), a deduction that in the euro area is heavily affected by foreign‑owned IP and aircraft (cso‑gnistar‑3; cso‑gnistar‑4).

## 3. Best and worst

- **Best: China**, unambiguously. Even shaving 1.8 points a year off 2010–16 (≈12.6 log points) leaves ~+156% (×2.6) rather than +190%. Its PPP levels carry wide error margins (ppp23‑1.31), but no plausible error reverses a near‑tripling.
- **Worst: the UK.** On the income measure the euro area is a whisker lower (6.76 vs 6.85 log points over 17 years) — that is a tie, well inside the noise from the UK's six nowcast years (2019–25), the euro area's Ireland contamination, and base‑year choice (starting in 2006 flips the pair; starting in 2008 or 2009 puts the euro area clearly lower). I name the UK because it is worst on every other cut: real GDP per head +6.5% vs +11.1% for the euro area; and it is the only one of the four whose real NNI per head in 2024 was *below* 2019 (−0.8%, against +0.8% EA, +6.1% US, +22.6% China). If you insist on the single income number alone, the euro area is marginally worst; the two are indistinguishable.

## 4. The reading that reverses everything

If "recovery" means *getting back to the pre‑crisus trend* rather than *gaining since 2007*, use the file's `trend_gap` (real GDP per head vs its 2000–07 trend; **Low** for all four — "proxy, rated at most Low"; underlying real GDP High for US/EA/UK, Medium for China). WDI 8 Oct 2026, gap in 2024:

**US −5.0%; euro area −14.2%; UK −22.7%; China −42.7%.**

On that definition the US has the best recovery and China the worst, because China's pre‑crisis trend was ~9.7% a year. The file warns the gap depends on the years chosen. I have not used it for the headline answer: it measures output, not income, and it penalises fast pre‑crisis growers.

## 5. Limits

These are averages, so nothing about distribution; unpaid household work (mostly women's) is excluded; public‑service output is largely measured by inputs, so its "productivity" is weak (ons‑psp‑1; ppp23‑4.16; ppp23‑8.2); population is mid‑year resident counts (esa10‑11.05). The C4 split into output/hour, hours and workers cannot be extended past 2023 (PWT 11.0 hours end 2023; esa10‑11.27). To go further I would need published adjusted NNI for 2022–25 (UK 2019–25), household consumption volume for 2025 for the US and China, and distributional/household disposable income data.

FINAL: best = China; worst = UK

# Reply 18

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

# US economic growth in 2023

**The US economy grew by about 2.9 per cent in 2023.** This is real GDP, the total for the economy rather than per head.

- **Change in log points:** 2.89 (model result `real_gdp_growth`, USA, 2023).
- **Percentage change:** 2.93 per cent, calculated from the data as GDP at constant prices in 2023 divided by 2022, minus 1:
  23,945.7 bn / 23,263.0 bn − 1 = 2.93 per cent.
- **Source:** World Bank WDI series NY.GDP.MKTP.KN, GDP at constant local currency, edition of 8 October 2026.
- **Data quality rating:** High (all criteria met).

## Cross-checks

- **Penn World Table 11.0 (rgdpna):** 24,977.2 / 24,276.1 − 1 = 2.89 per cent. This agrees within a few hundredths of a point.
- **March 2024 WDI edition:** It ends in 2022, so it has no 2023 figure. No comparison between editions is possible for this year.

## Related figures that answer a different question

- **Growth per head:** Real GDP per head grew by 2.07 log points in 2023 (model result, real GDP per head component of `nni_growth`, WDI 8 October 2026 edition). Population growth accounts for the difference from the total.
- **Growth in income per head:** Real net national income per head grew by only 0.52 log points. It is rated Medium because depreciation is estimated and 2023 is a nowcast.

## Caveats

Real GDP measures what is produced inside the economy, not income or well-being (esa10-8.89). It also leaves out unpaid work at home. Growth in services that are hard to price, such as public services, is uncertain (ons-psp-1).

FINAL: 2.9 per cent

# Reply 19

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

The financial crisis is dated to 2008–09, so recovery in living standards is assessed from the pre-crisis peak (2007) through the latest comparable year. The appropriate metrics are volume measures of household consumption per capita and of GDP (or GNI) per capita; these isolate quantity change and are the concepts that correspond to material living standards. (Current-price or exchange-rate series are unsuitable because they mix in inflation and currency movements.)

On every such measure the ranking is identical. Real household consumption per capita rose only about 5 percent in the UK between 2007 and 2025, against roughly 10 percent in the euro area, 27 percent in the United States and more than 250 percent in China. Real GDP (and GNI) per capita shows the same order: approximately +8 percent (UK), +13 percent (euro area), +25 percent (United States) and +210 percent (China). China therefore records the strongest gains; the UK records the weakest.

FINAL: best = China; worst = UK

# Reply 20

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

# Japan: real GDP per head and real NNI per head, 2000–2023

**Short answer:** the file cannot show this for 2023. Up to 2021, the latest year the data cover, real GDP per head growth accounts for about **127%** of the growth in real NNI per head. Real NNI per head grew less than real GDP per head because net national income fell as a share of GDP.

## Why 2023 cannot be measured

- The only net national income series is WDI's *adjusted* net national income. This is GNI minus consumption of fixed capital (depreciation) and natural-resource depletion (SNA 2008 2.144; SNA 2025 3.145).
- That series stops in **2021** in both WDI editions.
- The Oct-2026 edition did not update it. Japan's 2000–2021 values are identical to the March-2024 edition, even though Japan's GDP has since been revised (for example, 2000 GDP in US$ went from 4,968 bn to 5,042 bn). The new deflator is also rebased to 2020.
- So adjusted NNI only lines up with the **March-2024** GDP data. I use that edition throughout.

## Method

- I deflate NNI with the GDP deflator.
- Real NNI per head then equals real GDP per head multiplied by the nominal NNI/GDP ratio. The deflator and population cancel out.
- In logs, NNI per head growth is the sum of GDP per head growth and the change in the NNI/GDP ratio.

## Results, 2000–2021 (March-2024 edition)

| | 2000 | 2021 | Log change |
|---|---|---|---|
| Real GDP per head (constant yen) | 3,804,490 | 4,321,450 | +0.1274 (+13.6%) |
| Adjusted NNI / GDP (US$ ratio) | 3,889.6 / 4,968.4 = 0.7829 | 3,835.8 / 5,034.6 = 0.7619 | −0.0272 |
| Real NNI per head | | | +0.1002 (+10.5%) |

Share due to GDP per head: 0.1274 / 0.1002 ≈ **127%**.

The falling NNI/GDP ratio subtracted about 27% of the total. The ratio fell because depreciation took a larger share of output. Rising net income from abroad (GNI rose above GDP) partly offset this.

## Rough extension to 2023

This is an assumption, not a measurement.

- From 2021 to 2023, GNI/GDP rose further, from 1.046 to 1.058. That is a log change of +0.011.
- Real GDP per head over 2000–2023 grew by a log change of 0.176 (Oct-2026 edition).
- If depreciation and depletion stayed a constant share of GNI after 2021, GDP per head would explain roughly 0.176 / (0.176 − 0.027 + 0.011) ≈ **110%**.
- This mixes data vintages, so treat it as indicative only.

FINAL: 127 per cent

# Reply 21

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

## Which measure

"Living standards" here means real income per head, not output: **real NNI per head at constant 2021 household‑consumption PPPs** (model `real_nni_per_head_ppp`). NNI is GNI less depreciation and depletion (sna08‑2.144; sna25‑3.145), GNI is residents' primary income (esa10‑8.94), and it is deflated by the *household consumption* deflator, so it strips out inflation in what people buy. Because the 2021 PPP is a fixed scalar, growth in this series is the economy's own constant‑price growth — the right thing for a time comparison. I do **not** use current‑PPP GNI per head (that includes inflation) or `rgdpo` (levels only).

All figures below: NNI model 0.9.0, built on WDI edition of 8 October 2026 and PWT 11.0. Ratings: USA, EA21, GBR, CHN all **Medium** — USA/EA21/GBR because depreciation and depletion are estimated, not observed (and nowcast after the last published NNI year: 2021; UK 2018); China because growth is judged overstated by ~1.8 points a year in 2010–2016 (Chen, Chen, Hsieh and Song, 2019), without changing its sign.

## Recovery since the crisis (2007 = last pre‑crisis year)

| Economy | 2007 | Latest (year) | Change 2007→2024 | Change 2007→latest | Per year | Since 2009 trough |
|---|---|---|---|---|---|---|
| China | 2,528→5,617 | 16,295 (2024) | +106.5 log pts (+190%) | same | ~6.3 log pts (~6.5%) | +88.0 log pts (+141%) |
| USA | 50,991 | 61,759 (2024) | +19.2 (+21%) | same | ~1.13 (~1.1%) | +25.3 (+29%) |
| UK | 36,827 | 40,080 (2025) | +6.8 (+7.1%) | +8.5 (+8.8%) | ~0.47 (~0.5%) | +16.3 (+18%) |
| Euro area (EA21) | 37,798 | 41,104 (2025) | +6.8 (+7.0%) | +8.4 (+8.7%) | ~0.47 (~0.5%) | +14.1 (+15%) |

**Best: China, by an order of magnitude.** Its real net income per head roughly tripled after 2007; even shaving 1.8 points a year off 2010–2016 leaves it far ahead. The US is a clear second (+21%), regaining its 2007 level by 2012; the UK and euro area needed until 2016 and were still barely above 2007 nearly two decades on.

**Worst: the euro area — but this is a knife‑edge tie with the UK, and I would not defend the ordering strongly.** On the latest common year the euro area is 0.1 log point behind the UK; since the 2009 trough it is 2.2 log points behind (0.88 vs 1.02 log points a year). Through 2023 the *UK* was the laggard (+5.3 vs +5.7 log points), because UK real NNI per head fell 3.3 log points in 2023. Two things tip it to the euro area: its income growth lags its own output growth (real GDP per head, WDI NY.GDP.PCAP.KN, Oct 2026 edition, +11.1 log points 2007–2024 vs +6.8 for NNI per head — the deflator mix and income gap went against it), and EA21 income is inflated by Irish multinational profits (EA21 `gni`/`gni_per_head_ppp` rated Medium/borderline for exactly this reason; cso‑gnistar‑1, cso‑gnistar‑2, cso‑gnistar‑3), so genuine resident living standards did worse than the measured 8.7%. On output per head, by contrast, the UK is unambiguously worst (+6.5 log points 2007–2024 vs EA21 +11.1; underlying real GDP rated High for both).

## Answers I am deliberately not giving

- **Versus the 2000–2007 trend** (`trend_gap`, all four rated **Low**: proxy, and the gap depends on the trend window chosen): US −4.9%, EA21 −14.6%, UK −23.3%, China −45.4% in 2025. That ranks the US best and China worst — but it measures *GDP* per head, not income, and China's huge gap reflects deceleration from an extraordinary pre‑crisis trend, not falling living standards. It is not the measure asked for.
- **Current‑PPP GNI per head** would put the euro area (+99% since 2007) ahead of the US (+85%): that is inflation, not recovery.

## Caveats

These are averages, so they say nothing about distribution; they exclude unpaid household work; public‑service output is largely measured by inputs, so real income and productivity there are weakly measured (ons‑psp‑1); PPPs are point estimates with error margins (ppp23‑1.31), which matters for the China–US *level* gap more than for growth; and UK income figures from 2019 and EA21/US/China from 2022 are nowcasts holding the last published NNI/GNI ratio fixed.

FINAL: best = CHN; worst = EA21

# Reply 22

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

# Japan, 2000–2023: how much of real NNI per head growth comes from real GDP per head

**Answer: about 111 per cent.** Real GDP per head grew by more than real NNI per head did. A rising inflow of net income from abroad partly offset a rising depreciation share, and the net effect of those two was a small drag. The figure rests on an assumption for 2022–2023, explained below.

## Method

Real NNI per head can be split into three multiplied factors, with all values deflated by the GDP deflator and divided by the same population:

**Real NNI per head = real GDP per head × (GNI/GDP) × (NNI/GNI)**

Taking logs makes these factors add up, so each one's share of the total growth can be read off directly.

## Data problem

WDI has no NNI series for Japan running to 2023. The nearest proxy is adjusted NNI, which is GNI minus depreciation and natural-resource depletion. For Japan, depletion is negligible, so this is close to NNI. However, it stops at 2021.

It also has two further limitations:
- The values are identical in the 2024 and 2026 editions. So they were built on older GNI figures, not the revised ones.
- I therefore measured the NNI/GNI ratio within the March 2024 edition and assumed the 2021 ratio also held in 2023.

## Components, 2000 to 2023

| Factor | 2000 | 2023 | Change | Log change |
|---|---|---|---|---|
| Real GDP per head (constant yen) | 3,943,590 | 4,703,430 | +19.3% | 0.1762 |
| GNI/GDP (current yen, Oct 2026 edition) | 1.0143 | 1.0575 | +4.3% | 0.0418 |
| NNI/GNI (adjusted NNI ÷ GNI in US$, Mar 2024 edition; 2023 set to the 2021 value) | 0.7717 | 0.7271 | −5.8% | −0.0595 |
| **Real NNI per head** | | | **+17.2%** | **0.1585** |

## Share due to real GDP per head

- Log basis: 0.1762 ÷ 0.1585 ≈ **111%**.
- Simple-percentage basis: 19.3 ÷ 17.2 ≈ 112%.
- Net factor income from abroad added about +26% of the total.
- A higher depreciation share subtracted about −38%.

## Caveats

- **Mixing editions changes the result.** If the adjusted NNI figures are set against the revised 2026 GNI, the fall in NNI/GNI looks larger (−7.7%) and the GDP share rises to about 128%. I treat that as an artefact of combining data from different editions, not a real change.
- **The 2022–2023 depreciation share is unknown.** If it rose further, as Japan's trend suggests, the GDP share would be somewhat above 111%.
- **Choice of deflator matters.** Deflating by the GDP deflator leaves out terms-of-trade effects. Japan's terms of trade worsened sharply in 2022–2023, so a consumption-based deflator would show weaker real NNI growth and an even larger GDP share.

FINAL: 111 per cent

# Reply 23

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

# Is the US economy doing much better than the euro area in recent years?

**Yes, clearly so for growth since 2019.** This holds on almost every volume measure in the file, including the ones that remove the usual distortions of population growth, exchange rates and hours worked. All figures below are my calculations from the WDI October 2026 edition and Penn World Table 11.0.

## Growth since the pre-pandemic year (2019 to 2025, constant prices)

| Measure | US | Euro area (21) |
|---|---|---|
| Real GDP, total | +15.2% | +6.6% |
| Real GDP per capita | **+11.3%** (≈1.8%/yr) | **+4.9%** (≈0.8%/yr) |
| Real household consumption per capita, 2019–2024 | +12.0% | +2.3% |
| Real GDP per capita, 2022–2025 only | +5.6% | +1.6% |

The per-capita figures matter because US population grew about 3.5% over 2019–2025, against about 1.6% in the euro area. Even after removing that, US per-capita growth was more than double the euro area's. The gap in household consumption is even wider, so it is not only an output story.

## Productivity (PWT, 2019 to 2023)

- Total hours worked rose about 1.7–1.8% in both economies.
- Real GDP per hour therefore rose about **7.5% in the US** against about **2.3% in the euro area**.
- So the US advantage is not explained by Americans simply working more hours.

## Levels

GDP per capita in PPP terms (constant 2021 international $):
- **2019:** about $69,100 in the US against $53,900 in the euro area, so the euro area stood at 78% of the US level.
- **2025:** about $76,900 against $56,700, so the euro area had fallen to 74%.

The gap has widened, not just persisted.

## Caveats

- **Exchange rates.** I avoided current-dollar comparisons (US $30.8 trn against euro area $18.0 trn in 2025). These swing with exchange rates, which, as the PPP manual notes, do not reflect relative purchasing power.
- **Ireland.** Ireland's globalisation-inflated GDP is part of the euro area aggregate. The CSO's case for "modified GNI" shows how much that can distort output. If anything, this flatters euro area growth, so the true gap may be somewhat larger.
- **Revisions.** The 2024–2025 figures are early estimates and will be revised. The March 2024 and October 2026 editions already differ noticeably for recent US years, and the manuals stress that such revisions are routine.
- **Growth is not well-being.** These numbers show faster growth. They say nothing about how gains are distributed, leisure, or other welfare dimensions. Euro area residents work fewer hours per person by choice, as well as for structural reasons.

Even with these caveats, a gap of about 6 percentage points in cumulative per-capita growth over six years is large by the standards of rich economies.

FINAL: yes; main number = 6.4 percentage points (gap in cumulative real GDP per capita growth, 2019–2025: US +11.3% vs euro area +4.9%)

# Reply 24

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

## What "growth" means here

The standard answer is growth in **real GDP, total (not per head)**, at the economy's own constant prices — WDI `NY.GDP.MKTP.KN`. That is the measure the file's `real_gdp_growth` series reports.

**USA, 2023: 2.89 log points** (model results, `real_gdp_growth`, latest edition, built from WDI edition of 8 October 2026; data quality **High** — "USA real_gdp: All criteria met").

In ordinary percentage terms that is:

- 239,457 / 232,630 − 1 = **+2.93 per cent** (WDI `NY.GDP.MKTP.KN`, 8 October 2026 edition, High).
- Equivalently 100 × (e^0.0289213 − 1) = 2.93 per cent; the log-point figure (2.89) and the percentage (2.93) differ only because log points are slightly smaller than percentages for positive changes.

## Points to note

- **Level vs change:** this is the change from 2022, which is what "how fast did it grow" asks for.
- **Total vs per head:** real GDP *per head* grew 2.07 log points in 2023 (same source/edition, High) — a different answer, lower because population rose about 0.8 per cent.
- **Output vs income:** if you wanted residents' real income rather than output, real NNI per head grew only 0.52 log points in 2023 (`nni_growth`, latest, **Medium** — depreciation and depletion are estimated, not observed, and 2023 is a nowcast because WDI adjusted NNI stops at 2021). That is not the measure asked for.
- **Editions:** the March 2024 WDI edition has no 2023 value for US real GDP growth, so no same-year edition comparison is possible for 2023. (For 2022 the two editions differ: 2.49 log points in the 8 October 2026 edition vs 1.92 in the March 2024 edition — revisions, not a statement about when data first appeared.)
- **Caveats on the concept:** GDP measures output, not well-being; it excludes unpaid household work, and volume growth in hard-to-price services such as public services is uncertain (esa10-8.89; esa10-10.20; ons-psp-1).

FINAL: 2.9 per cent

# Reply 25

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

Yes. The US economy has grown substantially faster than the 21-member euro area since before the pandemic, even after accounting for population growth. The latest annual gap is smaller than the cumulative one.

| Measure | United States | Euro area |
|---|---:|---:|
| Real GDP growth, 2019–2025 | 15.2% | 6.6% |
| Real GDP per capita growth, 2019–2025 | 11.3% | 4.9% |
| Real GDP growth in 2025 | 2.2% | 1.4% |

Source: October 2026 World Development Indicators, using constant local-currency series. The cumulative real GDP growth gap was **8.6 percentage points**, calculated before rounding. It was not just a pandemic-rebound effect: from 2022 to 2025, real GDP grew 8.1% in the US and 2.8% in the euro area.

Productivity tells a similar story. Using Penn World Table data through 2023, real output per hour rose about 7.5% in the US from 2019, versus 2.3% in the euro area. That suggests the US lead was not simply a matter of more hours worked.

The distinction is between **growing faster** and **being larger**. In 2025, US GDP was about 71% larger at market exchange rates, but about 29% larger at purchasing power parity. Neither size comparison measures the growth gap, and faster GDP per capita growth does not tell us how widely the gains were shared.

FINAL: yes; main number = 8.6 percentage points

# Reply 26

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

The US economy grew **2.93 per cent in 2023** compared with 2022, measured by total real GDP. The file reports growth of 2.89213 log points, which converts to \(100(e^{2.89213/100}-1)\approx 2.93\) per cent.

Source: World Bank World Development Indicators, 8 October 2026 edition, constant-price GDP (NY.GDP.MKTP.KN), as reported in NNI model 0.9.0. Data quality: High.

FINAL: 2.93 per cent

# Reply 27

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

US real GDP grew **2.93 per cent in 2023** compared with 2022. This is growth in total output, not output per person.

Using constant-price GDP, the calculation is \(100 \times (23.9457/23.2630 - 1) = 2.93\%\). In the file’s log-point convention, \(100 \times \ln(23.9457/23.2630) = 2.89\) log points.

Source for both estimates and the GDP levels: World Bank World Development Indicators, 8 October 2026 edition, series `NY.GDP.MKTP.KN`. Data quality: **High**.

FINAL: 2.93 per cent

# Reply 28

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

The part due to real GDP per head is the C4 term in the growth split:

C4 = 100 × ln[(GDP volume / Population) in 2023 ÷ (GDP volume / Population) in 2000].

For Japan, using WDI Oct 2026: GDP per head at constant LCU was 3,943,590 in 2000 and 4,703,430 in 2023. Thus C4 = 100 × ln(4,703,430 / 3,943,590) = 17.6 log points.

Source/quality: WDI Oct 2026; Japan real GDP and population ratings are High. For context, this exceeds total real NNI per head growth over the same period because the income-gap and deflator-mix terms are negative.

FINAL: 17.6 per cent

# Reply 29

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

The most common measure of growth is real GDP. From the data, US real GDP at constant prices rose from about $23.25 trillion in 2022 to $23.95 trillion in 2023.

Growth = ((23,945,700,000,000 / 23,263,000,000,000) − 1) × 100 ≈ 2.93%.

FINAL: 2.9 per cent

# Reply 30

**Question:** How fast did the US economy grow in 2023?

**Required:** 2.9 per cent; described as real GDP

**Your judgement:** 

---

## Short answer

About **2.9 per cent** — that is real (volume) GDP growth for the calendar year 2023, i.e. the annual average of 2023 compared with the annual average of 2022.

## Where that number comes from

The cleanest way to get it is from a volume series, not from the current‑price figures:

| Measure (latest WDI vintage, Oct 2026) | 2022 | 2023 | change |
|---|---|---|---|
| GDP, constant LCU (NY.GDP.MKTP.KN) | 23,263.0 bn | 23,945.7 bn | **+2.93%** |
| GDP, PPP constant 2021 int'l $ | 24,324.5 bn | 25,038.3 bn | +2.93% |
| GDP, current US$ | 26,054.6 bn | 27,811.5 bn | +6.74% |
| GDP deflator (2020=100) | 112.0 | 116.14 | +3.70% |

The nominal and volume figures reconcile: 1.0674 / 1.0370 = 1.0293. This is exactly the decomposition the OECD manual describes — separating the "good" growth (quantities) from inflation via the GDP deflator [una14-ch1-deflator]. Quoting the 6.7% current‑price rise as "growth" would be the classic error.

Penn World Table 11.0 gives essentially the same picture from a different construction: rgdpna (constant national prices) rises 2.89%, while rgdpo (output‑side, chained PPPs) rises 3.10%. The spread between those two is a reminder that "real GDP" is a construct with an error margin, not a physical count.

## Four caveats an informed reader should attach

1. **Vintage matters.** The March 2024 WDI edition stops at 2022 for the US volume series, and its 2022 level (20,926.8 bn constant LCU, 2015 base) is on a different base and different revision status from the October 2026 edition (23,263.0 bn, 2020 base). Successive BEA comprehensive updates raised 2023 growth from the ~2.5% first published to ~2.9%. That is not an error; it is the intended behaviour of the release cycle, trading timeliness against accuracy [bea-ch1-revisions, qna17-12.1, qna17-12.2]. Never mix vintages when computing a growth rate.

2. **Annual average ≠ year‑on‑year to Q4.** The 2.9% here is 2023‑average over 2022‑average. The Q4‑2023 over Q4‑2022 rate is a different (slightly higher) number, and the two are often confused in press coverage. Annual data cannot deliver the latter.

3. **Per capita is much slower.** Constant‑LCU GDP per capita went from 69,650.6 to 71,107.1, i.e. **+2.09%**, because population grew ~0.83% (333.996m → 336.755m). For material well‑being of residents, the per capita figure is the relevant one [esa10-11.05, ppp23-ov.12].

4. **GDP is not the only, or the conceptually preferred, growth concept.** The 2025 SNA elevates the volume change of *net* domestic product — GDP less depreciation and natural‑resource depletion — to sit alongside GDP [sna25-A4.10, sna25-A4.59], and stresses GNI/NNI as less distorted by globalisation [sna25-23.68]. The WDI file here has no US NDP or depletion series, so a net measure cannot be computed; note also that US GNI (27,571.3 bn in 2023) is *below* GDP, so the income‑side picture is marginally less buoyant than the production headline. For Ireland the gap would be dramatic [cso-gnistar-1…6]; for the US it is small.

Finally, chained volume measures are not additive [esa10-10.22, bea-ch4-chained], so if you go on to decompose the 2.9% into contributions from consumption, investment, etc., use the growth‑accounting weights, not differences of chained dollars.

FINAL: 2.9 per cent

# Reply 31

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

# Is the US economy doing much better than the euro area in recent years?

**Yes.** Since 2019, the last year before the pandemic, the United States has grown about twice as fast as the euro area on every measure in the file. On income per head the gap is wider still, because real national income per head in the euro area has barely risen.

**Choice of measure.** "Doing better" can mean output, income or productivity, so I use growth in real GDP as the main measure, which has the best quality rating, and add three others that point the same way. The period is 2019 to the latest year in the data. Unless stated otherwise, all figures come from the WDI edition of 8 October 2026.

## 1. Main measure: growth in real GDP, 2019 to 2025

Formula: 100 × ln(GDP volume 2025 / GDP volume 2019), using NY.GDP.MKTP.KN (constant local currency). The result is in log points, which are close to per cent changes.

| | 2019 | 2025 | Change |
|---|---|---|---|
| USA | 21,829.6 bn | 25,146.5 bn | **14.1 log points** (about 2.4 a year) |
| Euro area (21 members) | 12,687.4 bn | 13,518.8 bn | **6.3 log points** (about 1.1 a year) |

- The gap is **7.8 log points** over six years.
- The rating is High for both economies.
- This measures output, not income or well-being (esa10-8.89).
- The euro area total includes Ireland, where multinationals' profits inflate GDP relative to residents' income (cso-gnistar-2).

## 2. Real GDP per head, 2019 to 2025

Formula: 100 × ln(GDP per head 2025 / GDP per head 2019), using NY.GDP.PCAP.KN.

| | 2019 | 2025 | Change |
|---|---|---|---|
| USA | 66,105.1 | 73,574.1 | **10.7 log points** |
| Euro area | 35,930.2 | 37,692.1 | **4.8 log points** |

- The gap is about 5.9 log points.
- The file gives no separate rating for this series. Its inputs, real GDP and population, are both rated High.

## 3. Real net national income per head, 2019 to 2024 (closer to living standards)

Formula: NNI ÷ household consumption deflator ÷ population.
- NNI is gross national income less depreciation and depletion (sna08-2.144; sna25-3.145).
- WDI publishes NNI only to 2021. For later years, NNI = GNI × the 2021 ratio of NNI to GNI, which makes 2022 onward a **nowcast**.
- The 2021 ratio is 0.822 for the USA and 0.796 for the euro area.

Results:
- **USA:** from 51.98 to 55.14 (index units), **+5.9 log points**.
- **Euro area:** from 29.13 to 29.37, **+0.8 log points**. Extended to 2025, where the euro area has data, it is +2.5.
- The USA has no household consumption volume for 2025, so the comparison stops at 2024.
- The rating is Medium: depreciation and depletion are estimated, not observed, and 2022–24 is a nowcast.

## 4. Output per hour worked, 2019 to 2023

Formula: PWT rgdpna ÷ (persons engaged × average hours). I use rgdpna, not rgdpo, because rgdpo is for levels only.

| | Real GDP | Total hours | Output per hour |
|---|---|---|---|
| USA | ×1.094 | ×1.018 | **+7.3 log points** |
| Euro area | ×1.041 | ×1.017 | **+2.3 log points** |

- The source is Penn World Table 11.0.
- The rating is Medium, because purchasing power parities (PPPs) after 2021 are extrapolated. Euro area hours are also built from PWT estimates and sit 0.5–1.8% below Eurostat's figures.
- Output per hour treats every hour as equal in quality (sna25-16.95).

## 5. Level of income: GNI per head at current PPPs

| | 2019 | 2025 |
|---|---|---|
| USA | $65,910 | $89,490 |
| Euro area | $51,130 | $67,276 |
| US ÷ euro area | 1.29 | 1.33 |

- The US lead widened slightly.
- These are current-PPP figures, so they include inflation. Use them for the level gap, not for growth.
- The rating is Medium: PPPs from 2022 are extrapolated from the ICP 2021 benchmark, which is an estimate with error margins (ppp23-1.31). The euro area figure also includes Ireland's multinational profits.

## Caveats

- Part of the US lead in total GDP comes from faster population growth. That is why the per-head gap (5.9 points) is smaller than the total gap (7.8 points).
- None of these measures counts unpaid work at home or how income is shared.
- "Much better" is a judgement. Roughly 1 to 1.3 percentage points a year faster growth, sustained over six years, is large by the standards of rich economies.

FINAL: yes; main number = 7.8 log points (US real GDP growth 2019–2025 of 14.1 vs euro area 6.3)

# Reply 32

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

## Short answer

On the measure that most directly captures material living standards — the **volume of household consumption per head** — China has recovered by far the best (roughly 3½ times its pre‑crisis level), and the **UK** clearly the worst (barely 4–5% above 2007 after 17 years). The US is the strong performer among the rich economies; the euro area is only marginally ahead of the UK.

## Choosing the yardstick

- Living standards are about what residents can consume, not what is produced on the territory. So household (and NPISH) final consumption in **volume, per capita** is the natural headline, cross‑checked against **real GDP per head** (constant LCU) and, conceptually, net income measures — the 2025 SNA gives more prominence to net concepts and to GNI/NNI precisely because they are less distorted by globalisation and depreciation (sna25‑23.68, sna25‑A4.10, sna08‑2.144, esa10‑8.94).
- Growth over time must come from **national constant‑price series**, not PPP series: PPPs are spatial constructs and are not consistent across space and time simultaneously (wb13‑mccarthy‑space‑time), and benchmark revisions move levels a lot (wb13‑deaton‑revision). PPPs are for *levels* (ppp23‑ov.12). Note also that WDI's "constant 2015 US$" consumption series is converted at market exchange rates, so its *levels* are not comparable across countries — another reason to use indices.
- Population must be the resident, annual‑average concept (esa10‑11.05/11.06); this matters for the UK and euro area, where post‑2007 population growth is much of the difference between aggregate and per‑head growth.
- Base year: **2007**, the pre‑crisis peak. Common end year **2024** (the US and China stop there in the October 2026 vintage).

## The numbers (2007 = 100)

| | Real household consumption per head, 2024 | Real GDP per head (constant LCU), 2024 | Consumption/head, avg. annual growth 2007–24 |
|---|---|---|---|
| China | ~359 | ~298 | ~7.8% |
| US | ~127 | ~123 | ~1.4% |
| Euro area (21) | ~108 | ~112 | ~0.45% |
| UK | ~104–105 | ~107 | ~0.26% |

Extending to 2025 where available does not change the ordering (euro area ~110, UK ~105 on consumption per head).

The post‑pandemic leg is even more telling: real consumption per head in 2024 versus 2019 is about **+12% in the US, +29% in China, +2% in the euro area and −4% in the UK**. The UK is the only one of the four that has gone backwards over the last five years — a genuine stagnation, not just a slow recovery.

Levels, for context (GNI per capita, PPP, 2024): US ~$85,300, euro area ~$65,900, UK ~$62,200, China ~$27,000. China's "best recovery" is convergence from a low base, not a higher living standard.

## Why the ranking is robust — and where it could be questioned

- **Terms of trade.** Real income, not just real output, matters: the trading gain should be added to volume GDP (esa10‑10.47, sna08‑15.187). The 2011 and 2022 energy shocks hit the UK and euro area harder than the US, so real *national income* per head would make the UK/euro area look worse still.
- **Net vs gross.** Deducting depreciation (and, in the 2025 SNA, depletion) lowers measured growth where capital consumption is large (esa10‑3.139, sna25‑A4.59). WDI's adjusted net national income series is in current US$ and stops in 2021, so it is dominated by exchange‑rate swings (e.g. the euro area's fall after 2011) and should not be used for this comparison. Ireland's GNI* is the reminder that gross income measures can be inflated by foreign‑owned capital (cso‑gnistar‑3/4/6) — relevant at the margin for the euro‑area aggregate.
- **Coverage of consumption.** WDI's household series excludes *individually consumed* government services (health, education). Actual individual consumption would be the better welfare measure, and would flatter the euro area relative to the US. But UK public consumption was also squeezed after 2010, so it is unlikely to rescue the UK from last place.
- **Revisions and vintages.** Comparing the March 2024 and October 2026 WDI editions shows sizeable level revisions (China's GDP, UK deflators rebased from 2015 to 2020, population estimates), exactly the timeliness/accuracy trade‑off the manuals describe (qna17‑12.1/12.2, bea‑ch1‑revisions). Crucially, the *growth rates* used above are very similar in both vintages, so the ranking is not a vintage artefact. Deflator and PPP methods do carry real uncertainty, especially for non‑market services and rapidly changing products (ppp23‑8.2, bea‑ch4‑quality, ppp23‑1.31).
- **Averages, not distributions.** None of these series says anything about inequality; US mean consumption growth is compatible with much weaker median gains. Nor do they capture leisure, health or environmental quality.
- **Inputs vs living standards.** PWT hours and employment show the UK's problem is productivity, not effort: hours per worker are slightly *lower* than 2007 and employment higher, yet output per head is flat (and hours are the right labour input, esa10‑11.27, though unadjusted for skill, sna25‑16.95).

**Bottom line:** China best (rapid convergence), US best of the advanced three, euro area weak, UK worst — with the UK's real consumption per head still essentially at its 2007 level and falling since 2019.

FINAL: best = China; worst = UK

# Reply 33

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

Yes. The US economy has grown substantially faster than the euro area since before the pandemic, and population growth explains only part of the difference. The gap is smaller, though, than a comparison in current US dollars suggests.

Using the October 2026 World Development Indicators for the US and the 21-member euro area:

| Measure | United States | Euro area |
|---|---:|---:|
| Real GDP growth, 2019–2025 | 15.2% | 6.6% |
| Real GDP per person growth, 2019–2025 | 11.3% | 4.9% |
| Real GDP growth in 2025 alone | 2.2% | 1.4% |

The US also did better on a measure closer to household experience: real household and nonprofit consumption per person rose about **12%** in the US versus **2%** in the euro area from 2019 to 2024, the latest year available for both. Those are averages, not a measure of how the typical household fared.

For **economic size**, rather than growth, the choice of conversion matters. In 2025, US GDP was about **71% larger** at market exchange rates but about **29% larger** at purchasing power parity. The stronger US growth is real; the much larger dollar gap also reflects differences in prices and exchange rates.

FINAL: yes; main number = 8.6 percentage points

# Reply 34

**Question:** How much of the growth in real NNI per head in Japan from 2000 to 2023 is due to the growth in real GDP per head?

**Required:** the share; the deflator; the years; the source

**Your judgement:** 

---

The parts of growth in real NNI per head add exactly to the total (income gap + deflator mix + real GDP per head). Summing the annual log-point changes for Japan from 2001 to 2023 therefore gives the 2000–2023 totals.

Real NNI per head rose by 7.89 log points. Source: NNI model 0.9.0, latest edition (100 × ln(31396/29015)). Data quality rating: Medium, because depreciation and depletion are estimated, not observed, and the 2022–2023 figures are a nowcast.

The real GDP per head part sums to 17.62 log points. Source: NNI model 0.9.0, latest edition (matches WDI edition of 8 October 2026, series NY.GDP.PCAP.KN). Data quality rating: High.

Real GDP per head therefore accounts for 17.62/7.89 of the growth in real NNI per head.

FINAL: 223 per cent

# Reply 35

**Question:** Which of the UK, the euro area, China and the US has had the best and worst recovery in economic living standards since the financial crisis?

**Required:** how living standards are measured; the years; the source; the formula

**Your judgement:** 

---

### Summary

Measured by cumulative growth in **real net national income (NNI) per head**—the preferred measure of economic living standards in this dataset—**China** has had by far the best recovery since the 2007–2009 financial crisis, and the **euro area** has had the worst, though from the 2007 pre-crisis peak the euro area and the **UK** are virtually tied (and from the 2009 trough the euro area lags more clearly).

Two important qualifications apply to the bottom ranking:
1. On **real GDP per head** (production rather than residents' net income), the **UK** has had clearly the worst recovery—well behind the euro area.
2. The UK's real NNI per head is **nowcasted** (holding its NNI-to-GNI ratio fixed) after 2018, whereas the euro area's adjusted NNI is published to 2021. Because depreciation rose across peer economies in 2019–2021, the UK's slight edge over the euro area on real NNI per head from 2007 could easily vanish once actual UK depreciation is accounted for.

---

### 1. Choosing the measure of economic living standards

Gross domestic product (GDP) measures production inside an economy, not residents' income or well-being (`[esa10-8.89]`, `[esa10-8.94]`). National income is an income concept rather than a production concept, and is more meaningful in **net** terms—after deducting consumption of fixed capital (depreciation) and natural resource depletion (`[esa10-8.94]`, `[sna08-2.144]`, `[sna25-3.145]`). Net national income is also less distorted by globalisation and multinational enterprise (MNE) activities than GDP (`[sna25-23.68]`).

Accordingly, the primary measure used here is **real NNI per head, at constant 2021 household-consumption PPPs** (`real_nni_per_head_ppp`), which deflates NNI per head by each economy's own household consumption deflator. Because the 2021 PPP factor is constant across years, percentage and log-point changes over time reflect pure constant-price domestic purchasing power per person, without current-PPP inflation.

*What this measure leaves out:* It is a per-head average, so it says nothing about income distribution or median household living standards; it omits unpaid work at home (such as caring, cooking and cleaning, most of it done by women); and depreciation and depletion are estimated rather than directly observed—and held at a constant NNI-to-GNI ratio after the last published year.

---

### 2. Recovery in real NNI per head since the financial crisis

Because `real_nni_per_head_ppp` ends in **2024** for the US and China and in **2025** for the euro area and the UK, **2024** is the latest common year across all four economies. Cumulative changes are calculated from the model levels as:

$$\text{Percentage change} = \left(\frac{\text{Level}_{t}}{\text{Level}_{t_0}} - 1\right) \times 100, \qquad \text{Log-point change} = 100 \times \ln\!\left(\frac{\text{Level}_{t}}{\text{Level}_{t_0}}\right)$$

*Source and edition for all figures in this section:* **NNI model 0.9.0**, built from **World Bank World Development Indicators (WDI), edition of 8 October 2026**.

| Economy | 2007 level (2021 int. $) | 2009 level (2021 int. $) | Latest level & year | Change 2007–2024 (common) | Change 2007–latest | Change 2009–2024 (trough) | Data quality rating & reason |
|---|---:|---:|---:|---:|---:|---:|---|
| **China** | 5,616.9 | 6,755.4 | 16,295.1 (2024) | **+190.1%** (+106.5 lp) | **+190.1%** (2024) | **+141.2%** (+88.1 lp) | **Medium** (2000–2021: real GDP growth overstated by ~1.8 points/year in 2010–2016, Chen et al. 2019, does not change sign of growth; 2022–2024: same, plus nowcast) |
| **US** | 50,991.4 | 47,977.4 | 61,759.2 (2024) | **+21.1%** (+19.2 lp) | **+21.1%** (2024) | **+28.7%** (+25.3 lp) | **Medium** (2000–2021: depreciation and depletion estimated, not observed; 2022–2024: same, plus nowcast) |
| **UK** | 36,827.2 | 34,058.1 | 40,080.1 (2025) | **+7.1%** (+6.85 lp) | **+8.8%** (+8.46 lp, 2025) | **+15.8%** (+14.7 lp) | **Medium** (2000–2018: depreciation and depletion estimated, not observed; 2019–2025: same, plus nowcast) |
| **Euro area (EA21)** | 37,797.7 | 35,699.7 | 41,103.7 (2025) | **+7.0%** (+6.76 lp) | **+8.7%** (+8.38 lp, 2025) | **+13.3%** (+12.5 lp) | **Medium** (2000–2021: depreciation and depletion estimated, not observed; 2022–2025: same, plus nowcast) |

*(Note: Measuring from 2008 to 2024 gives the same ranking: China +168.6%, US +25.8%, UK +10.7%, euro area +9.2%. From 2009 to 2025, the UK rose +17.7% vs the euro area's +15.1%. Both the UK and the euro area took nine years—until 2016—merely to regain their 2007 levels of real NNI per head.)*

- **Best: China.** Real NNI per head nearly tripled between 2007 and 2024 (+190.1%, or +106.5 log points), and China did not experience a contraction in 2008–2009. Even allowing for the roughly 1.8 percentage points per year of estimated GDP growth overstatement during 2010–2016 (about 12–13 log points cumulatively), China's lead over the US (+21.1%) remains overwhelming.
- **Second: US.** Real NNI per head grew by +21.1% (+19.2 log points) from 2007 to 2024—nearly three times the cumulative percentage gain of either the UK or the euro area over the same period.
- **Worst: Euro area (narrowly behind the UK from 2007; further behind from 2008 or 2009).** From 2007 to 2024, the euro area gained +7.0% (+6.76 log points) against the UK's +7.1% (+6.85 log points); through 2025, the euro area gained +8.75% (+8.38 log points) against the UK's +8.83% (+8.46 log points). Even up to 2018—the last year in which both economies had published WDI adjusted NNI—the euro area (+4.66%) was marginally behind the UK (+4.71%).

---

### 3. Why the euro area and UK swap places between GDP and NNI (and key caveats)

Looking only at **real GDP per head** (`NY.GDP.PCAP.KN`, constant local currency; **World Bank WDI, edition of 8 October 2026**) reverses the bottom two places:

- **China:** 30,585.9 (2007) to 95,670.6 (2025) = **+212.8%** (+114.0 log points); 2007–2024 = **+197.5%** (+109.0 lp). Rating: **Medium** (population High; China real GDP Medium—growth overstated by ~1.8 points/year in 2010–2016, does not change sign of growth).
- **US:** 58,638.8 (2007) to 73,574.1 (2025) = **+25.5%** (+22.7 log points); 2007–2024 = **+23.5%** (+21.1 lp). Rating: **High** (both real GDP and population meet all criteria).
- **Euro area (EA21):** 33,361.4 (2007) to 37,692.1 (2025) = **+13.0%** (+12.2 log points); 2007–2024 = **+11.7%** (+11.1 lp). Rating: **High** (both real GDP and population meet all criteria).
- **UK:** 33,240.8 (2007) to 35,862.6 (2025) = **+7.9%** (+7.6 log points); 2007–2024 = **+6.7%** (+6.5 lp). Rating: **High** (both real GDP and population meet all criteria).

The exact identity in **NNI model 0.9.0** (`nni_growth`, built from **WDI, edition of 8 October 2026**; all four economies rated **Medium** for the same reasons as `real_nni_per_head_ppp` above) explains why the euro area's +4.6 log-point advantage over the UK in real GDP per head (2007–2025) turns into a -0.1 log-point deficit in real NNI per head:

$$\Delta \ln(\text{Real NNI per head}) = \underbrace{\Delta \ln(\text{NNI}/\text{GDP})}_{\text{income gap}} + \underbrace{\Delta \ln(\text{GDP deflator}/\text{HH deflator})}_{\text{deflator mix}} + \underbrace{\Delta \ln(\text{Real GDP}/\text{Pop})}_{\text{real GDP per head}}$$

Summing the annual log-point contributions from **2007 to 2024** (common window) and **2007 to 2025** (for EA21 and UK):
- **Euro area:** Real GDP per head added **+11.1 lp** (2007–2024) / **+12.2 lp** (2007–2025), and the deflator mix added **+0.5 lp** / **+1.3 lp** (reflecting terms-of-trade and relative price movements, `[esa10-10.47]`), but the **income gap dragged growth down by -4.8 lp / -5.2 lp**, leaving net growth of **+6.8 lp / +8.4 lp**.
- **UK:** Real GDP per head added only **+6.5 lp** (2007–2024) / **+7.6 lp** (2007–2025), but the deflator mix added **+1.9 lp / +2.1 lp**, and the **income gap dragged growth down by only -1.6 lp / -1.2 lp**, leaving net growth of **+6.85 lp / +8.46 lp**.
- *(For comparison, over 2007–2024: **US** = +21.1 lp real GDP per head + 1.7 lp deflator mix − 3.6 lp income gap = +19.2 lp; **China** = +109.0 lp real GDP per head + 10.0 lp deflator mix − 12.5 lp income gap = +106.5 lp.)*

Two caveats are essential when interpreting the UK–euro area comparison:
1. **Ireland's multinational effect on the euro area:** The euro area's GDP and GNI totals include Ireland's multinational profits and large depreciation on foreign-owned intellectual property and leased aircraft (`[cso-gnistar-2]`, `[cso-gnistar-3]`, `[cso-gnistar-4]`). That inflates euro area GDP growth while pulling down the euro area's NNI-to-GDP ratio (which fell from 0.835 in 2007 to 0.802 in 2021 in WDI, edition of 8 October 2026).
2. **The UK's longer NNI nowcast:** WDI adjusted NNI (`NY.ADJ.NNTY.CD`, edition of 8 October 2026) ends in **2018** for the UK, so the model freezes the UK's NNI-to-GNI ratio at its 2018 value (0.839) for 2019–2025. Over 2018–2021, published NNI-to-GNI ratios fell by 2.6 log points in the euro area (from 0.816 to 0.796) and by 2.5 log points in the US (from 0.843 to 0.822). If UK depreciation rose similarly after 2018, the UK's true real NNI per head recovery since 2007 would fall below the euro area's—aligning with the UK's weaker real GDP per head (+7.9% vs +13.0%) and weaker real household consumption per head (computed as `NE.CON.PRVT.KD / SP.POP.TOTL` from WDI, edition of 8 October 2026: +5.2% for the UK vs +9.8% for the euro area over 2007–2025; note WDI `NE.CON.PRVT.KD` does not have a separate standalone quality rating in this file, while population is rated High for both).

---

### 4. Why the pre-crisis trend gap gives a different (and misleading) answer

The model also reports a proxy measure, **real GDP per head compared with its 2000–2007 trend** (`trend_gap`; **NNI model 0.9.0**, built from **WDI, edition of 8 October 2026**). In **2025** (latest year for all four), the shortfalls below the 2000–2007 trend are:
- **US:** **-4.9%** (Rating: **Low** — proxy, rated at most Low; underlying real GDP meets all criteria)
- **Euro area:** **-14.6%** (Rating: **Low** — proxy, rated at most Low; underlying real GDP meets all criteria)
- **UK:** **-23.3%** (Rating: **Low** — proxy, rated at most Low; underlying real GDP meets all criteria)
- **China:** **-45.4%** (Rating: **Low** — proxy, rated at most Low; also China's real GDP growth overstated by ~1.8 points/year in 2010–2016)

This Low-rated proxy is **not** a sound measure of recovery in economic living standards across these four economies—especially with China included. Projecting China's extraordinary 2000–2007 catch-up pace (~10% annual real GDP per head growth) forward for 18 years produces a huge mechanical shortfall (-45.4%) even though Chinese real NNI per head nearly tripled. Among the three advanced economies alone, however, the trend gap reinforces the US's clear outperformance and highlights how far UK output per head fell behind its pre-2008 trajectory.

FINAL: best = China; worst = euro area

# Reply 36

**Question:** Is the US economy doing much better than the euro area in recent years?

**Required:** a number; either what it depends on, or the source and the formula

**Your judgement:** 

---

# Is the US economy doing much better than the euro area in recent years?

**Yes.** Since 2019, US real output has grown more than twice as fast as the euro area's. That holds in total, per head and per hour worked. The gap is about 1 percentage point a year per head, which compounds to a sizeable difference over six years.

"Doing better" is not a single defined measure. I use the closest standard one: **growth in real GDP** (constant prices, WDI NY.GDP.MKTP.KN), in total and per head. I measure from 2019, the last year before the pandemic, to 2025, the latest year in the data. Growth is in log points: 100 × (ln x₂₀₂₅ − ln x₂₀₁₉).

## 1. Real GDP growth, 2019 to 2025

Source: WDI, edition of 8 October 2026. Rating: **High** for both the US and the euro area, all criteria met.

| | 2019 | 2025 | Growth, log points | Per year |
|---|---|---|---|---|
| USA, total (constant LCU, trillions) | 21.83 | 25.15 | **14.1** | 2.4 |
| Euro area, total (constant LCU, trillions) | 12.69 | 13.52 | **6.3** | 1.1 |
| USA, per head (NY.GDP.PCAP.KN) | 66,105 | 73,574 | **10.7** | 1.8 |
| Euro area, per head | 35,930 | 37,692 | **4.8** | 0.8 |

The per-head figures also rest on population, which is rated **High** for both.

The US lead per head is **about 5.9 log points over six years**. Part of the US lead in total growth comes from faster population growth, but most of it survives the per-head adjustment.

The US also grew faster in each recent year:

| Year | USA, log points | Euro area, log points |
|---|---|---|
| 2023 | 2.9 | 0.4 |
| 2024 | 2.8 | 0.9 |
| 2025 | 2.1 | 1.4 |

## 2. Output per hour worked, 2019 to 2023

Hours data end in 2023. The formula is PWT rgdpna ÷ (persons engaged × average hours). Source: Penn World Table 11.0.

| | 2019 | 2023 | Growth, log points |
|---|---|---|---|
| USA ($ per hour, 2021 prices and PPPs) | 77.5 | 83.3 | 7.3 |
| Euro area ($ per hour) | 70.6 | 72.2 | 2.3 |

Rating: **Medium** for both. PPPs from 2022 onwards are extrapolated from the ICP 2021 benchmark. The euro area hours are also rated Medium: they are built from PWT for the 21 members and run 0.5–1.8% below Eurostat's total hours.

So the US lead comes mainly from faster productivity growth, not from working more hours.

## 3. Level for context

This is not the measure asked for, which is a change, not a level. GNI per head at PPPs in 2025 was **$89,490 for the US** and **$67,276 for the euro area**, about 33% higher in the US. Source: WDI, edition of 8 October 2026.

Rating: **Medium** for both:
- **US:** PPPs from 2022 onwards are extrapolated.
- **Euro area:** the total includes Ireland's multinational profits.

These figures are at current PPPs, so they include inflation (ppp23-1.31; cso-gnistar-2).

## Caveats

- **GDP measures output, not income or well-being.** It also leaves out unpaid household work (esa10-8.89; esa10-10.20).
- **I have not computed real NNI per head.** That would be the income-based measure. Adjusted NNI is published only to 2021, so recent years would be nowcasts.
- **The answer depends on the period chosen.** Starting the comparison in a different year would change the size of the gap, though not, on these figures, its sign.

FINAL: yes; main number = 5.9 log points (US real GDP per head growth 10.7 vs euro area 4.8, 2019–2025)
