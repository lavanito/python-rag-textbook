<!-- The 48 replies of round 2, as saved by the vertical domain expert on 17 December 2026 and converted from Word to Markdown. Not edited.
     File 1: data and passages only. File 2: with definitions, rules, data quality ratings and model results as well.
     Claude Opus: medium, incognito, no web search. Gemini Neon: thinking level low. The marks are in marks.csv. -->

# Gemini Neon File 1 Thinking level low

1.  **14.4% (in exact log-change terms)** of the US--euro area growth gap in real GDP per head from 2000 to 2023 is due to hours worked per worker.

    -   Using WDI (October 2026) real GDP in constant 2021 PPP international dollars (NY.GDP.MKTP.PP.KD / SP.POP.TOTL), real GDP per head grew by **+35.1%** (+30.06 log points) in the USA versus **+24.5%** (+21.94 log points) in the euro area (EA21)---a gap of **+8.13 log points** (or +10.54 percentage points).

    -   Average annual hours worked per worker (avh, PWT 11.0) fell in both economies, but slightly less in the USA (**-5.2%**, or -5.37 log points, from 1,887.6 to 1,788.9 hours) than in the euro area (**-6.3%**, or -6.54 log points, from 1,636.3 to 1,532.6 hours)---a difference of **+1.17 log points** (+1.11 percentage points).

    -   In exact additive log terms, $+ 1.17/ + 8.13 = \mathbf{14.4\%}$ (or 10.5% in simple percentage-point terms).

2.  **More than 100% (124.8% in log-change terms)** of China\'s lead over India in real NNI per head growth is due to faster real GDP per head growth, **measured from 2000 to 2021**---the latest year available, as WDI Adjusted NNI (NY.ADJ.NNTY.CD) is not reported for 2022--2023.

    -   Constructing real NNI per head in constant 2021 PPP international dollars as $\text{Real~GDP~per~head~(PPP)} \times \left( \text{NNI}/\text{GDP} \right)$:

        -   **China (2000--2021):** Real GDP per head grew **+412.6%** (+163.44 log points), while the NNI/GDP ratio fell from 0.823 to 0.700 (**-15.0%**, or -16.30 log points), yielding real NNI per head growth of **+335.5%** (+147.14 log points).

        -   **India (2000--2021):** Real GDP per head grew **+159.7%** (+95.44 log points), while the NNI/GDP ratio edged down from 0.876 to 0.852 (**-2.8%**, or -2.79 log points), yielding real NNI per head growth of **+152.6%** (+92.65 log points).

    -   China\'s lead in real NNI per head growth was **+54.49 log points** (+183.0 pp), while its lead in real GDP per head growth was **+68.00 log points** (+252.9 pp). Thus, real GDP per head accounts for **124.8%** ($68.00/54.49$) of the gap, with China\'s sharper decline in NNI/GDP offsetting **-24.8%** (-13.51 log points).

3.  **More than 100% (151.3% in log-change terms)** of Japan\'s real NNI per head growth is due to real GDP per head growth, **measured from 2000 to 2021** (NNI data are unavailable for 2022--2023).

    -   From 2000 to 2021, Japan\'s real GDP per head (NY.GDP.PCAP.KN) grew **+15.8%** (+14.65 log points).

    -   Over the same period, Japan\'s NNI/GDP ratio (NY.ADJ.NNTY.CD / NY.GDP.MKTP.CD) fell from 0.771 to 0.734 (**-4.8%**, or -4.97 log points), leaving real NNI per head growth at **+10.2%** (+9.68 log points).

    -   Real GDP per head therefore contributed **151.3%** ($14.65/9.68$) of the net gain, while the shrinking NNI/GDP ratio dragged it down by **-51.3%**.

4.  Below are the rankings for the change in workers per person (emp / Pop, 2000--2023) and real NNI per head growth (2000 to latest available: **2021** for all economies except the **UK, which ends in 2018**):

  ------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Economy**            **Workers/Person Change (2000--2023)**   **Workers/Person Rank**   **Real NNI/Head Growth (2000--latest)**   **Real NNI/Head Rank**
  ---------------------- ---------------------------------------- ------------------------- ----------------------------------------- ------------------------
  **India**              +7.91 pp (+20.4%)                        1                         +152.6% (to 2021)                         2

  **Euro area (EA21)**   +4.45 pp (+10.1%)                        2                         +14.7% (to 2021)                          5

  **Japan**              +3.11 pp (+6.0%)                         3                         +10.2% (to 2021)                          6

  **United Kingdom**     +2.45 pp (+5.3%)                         4                         +16.4% (to 2018)                          4

  **United States**      +0.56 pp (+1.1%)                         5                         +24.9% (to 2021)                          3

  **China**              -4.07 pp (-7.1%)                         6                         +335.5% (to 2021)                         1
  ------------------------------------------------------------------------------------------------------------------------------------------------------------

5.  From the earliest to the latest available UK NNI data (**2000 to 2018**), UK real NNI per head grew by **+16.4%** (**+15.18 log points**). Using the exact multiplicative identity $\frac{\text{Real~NNI}}{\text{Pop}} = \frac{\text{Real~GDP}}{\text{Hours}} \times \frac{\text{Workers}}{\text{Pop}} \times \frac{\text{Hours}}{\text{Worker}} \times \frac{\text{NNI}}{\text{GDP}}$, the accounting drivers ranked from largest positive contributor to largest drag are:

    1.  **Hourly labor productivity (real GDP per hour worked):** **+15.98 log points** (+17.3%), or **+105.2%** of total growth.

    2.  **Workers per resident person (**emp / Pop**):** **+5.00 log points** (+5.1%, from 46.6% to 49.0%), or **+32.9%** of total growth.

    3.  **Average annual hours worked per worker (**avh**):** **-1.98 log points** (-2.0%, from 1,567.9 to 1,537.1 hours), or **-13.1%** of total growth.

    4.  **Relative gap between NNI and GDP (**NNI / GDP**):** **-3.81 log points** (-3.7%, from 0.860 to 0.828), or **-25.1%** of total growth.

6.  **2 years** (or **3 years** if 2020, when India contracted, is included) across 2010--2025 using WDI October 2026 NY.GDP.PCAP.KN:

    -   **2011:** China **+8.87%** vs. India **+3.76%** (2.36× faster).

    -   **2019:** China **+5.69%** vs. India **+2.80%** (2.04× faster).

    -   *(Note on **2020**: China grew **+2.10%** while India contracted **-6.69%**; China outperformed, though \"twice as fast\" is not cleanly defined for negative growth.)*

7.  Comparing the **October 2026** and **March 2024** WDI editions for UK real GDP per head (NY.GDP.PCAP.KN) over the most recent overlapping years (2019--2022), the largest revision was in **2021**: a downward revision of **-0.61 percentage points**, from **+8.76%** (March 2024) to **+8.16%** (October 2026). (For comparison, 2020 was revised upward by +0.49 pp, from -10.69% to -10.20%, while 2019 and 2022 were revised by -0.33 pp and -0.31 pp, respectively.)

8.  **No.** Between 2000 and 2023, India\'s productivity growth was not driven by more hours worked per worker:

    -   Average annual hours worked per worker (avh) actually **fell by -2.6%** (from 2,445.7 to 2,382.6 hours).

    -   Real GDP (NY.GDP.MKTP.KN) grew **+300.5%** (+138.8 log points) while employment (emp) grew **+63.7%** (+49.3 log points), so **real GDP per worker** rose **+144.7%** (+89.5 log points) and **real GDP per hour worked** rose **+151.1%** (+92.1 log points).

    -   Even for *total* real GDP growth, total hours worked grew **+59.5%** (+46.7 log points), accounting for roughly **one-third (33.6%)** of total growth, while hourly productivity accounted for **two-thirds (66.4%)**.

9.  Between the March 2024 and October 2026 WDI editions (through 2021, the latest year of NNI data), China\'s nominal Adjusted NNI (NY.ADJ.NNTY.CD), nominal Adjusted NNI per capita (NY.ADJ.NNTY.PC.CD), population (SP.POP.TOTL), and market exchange rate (PA.NUS.FCRF) were **not revised at all**. Therefore, revisions to China\'s *real* NNI per head are driven entirely by **price/benchmark revisions and unpropagated GDP revisions**:

    -   **PPP conversion factor (**PA.NUS.PPP**):** Revised down by **-4.5%** in 2021 (from 4.176 to 3.987 CNY per int. \$) with the 2021 ICP benchmark, raising PPP-adjusted real NNI per head.

    -   **GDP deflator (**NY.GDP.DEFL.ZS**):** Rebased (from 2015=100 to 2020=100) with minor growth-rate revisions (e.g., 2021 inflation revised from +4.55% to +4.47%).

    -   **Upward GDP revisions not yet reflected in NNI:** China\'s nominal GDP (NY.GDP.MKTP.CD) was revised up by **+2.1%** in 2021 (from \$17.82T to \$18.20T), which lowers the measured NNI/GDP ratio unless NY.ADJ.NNTY.CD is updated.

10. In **2022**, real GDP in constant 2021 PPP international dollars (WDI October 2026, NY.GDP.MKTP.PP.KD) was:

    -   **USA:** **\$24.3245 trillion** (\$24,324.5 billion)

    -   **UK:** **\$3.6510 trillion** (\$3,651.0 billion) *(In Penn World Table 11.0, 2022 real GDP in constant 2021 PPP dollars was \$24.28T for the USA and \$3.47T--\$3.49T for the UK, depending on whether* rgdpo *or* rgdpna *is used.)*

11. **No**---in terms of the *change* from 2000 to 2023, the average US resident worked **fewer** hours per capita for their extra income, whereas the average euro area resident worked **more**:

    -   **USA:** Total hours worked per person (emp / Pop × avh) fell from **928.6 hours** in 2000 to **890.0 hours** in 2023 (**-38.6 hours**, or **-4.2%**). All of the US\'s +35.1% real GDP per head gain came from higher hourly productivity.

    -   **Euro area (EA21):** Total hours worked per person rose from **718.0 hours** in 2000 to **740.7 hours** in 2023 (**+22.7 hours**, or **+3.2%**), as rising employment per capita (+10.1%) outweighed shorter workweeks (-6.3%).

    -   *(In levels, however, the average US resident still works substantially more hours per year than the average euro area resident: 890 vs. 741 hours in 2023.)*

12. The dataset does **not** report gross investment income earned abroad separately from investment income paid to foreigners or cross-border labor compensation; it only allows calculating **net primary income from abroad** ($\text{GNI} - \text{GDP}$). For China, this net balance was **negative** every year from 2020 to 2023 (meaning China paid more primary income to non-residents than Chinese residents earned abroad):

    -   **2020:** -\$117.6 billion total, or **-\$83 per resident** (-575 CNY)

    -   **2021:** -\$124.1 billion total, or **-\$88 per resident** (-566 CNY)

    -   **2022:** -\$153.3 billion total, or **-\$109 per resident** (-731 CNY)

    -   **2023:** -\$134.1 billion total, or **-\$95 per resident** (-673 CNY)

    -   **2020--2023 total:** roughly **-\$375 per resident** (averaging **-\$94 per resident per year**).

# Gemini Neon File 2

1.  **Hours worked per worker account for 13.6% of the log-point difference in real GDP per head growth between the USA and the euro area from 2000 to 2023** (1.17 log points out of 8.61 log points).

    -   **Real GDP per head growth (2000--2023):** Using the model\'s exact log-point identity (100 × ln(x_2023 / x_2000) on NY.GDP.PCAP.KN, which is invariant to constant-PPP currency conversion for a single economy), US real GDP per head grew **+30.06 log points** (+35.1%, from 52,643.6 to 71,107.1) and the euro area (EA21) grew **+21.46 log points** (+23.9%, from 29,922.6 to 37,084.3), a difference of **+8.61 log points**. (Using constant 2021 PPP totals NY.GDP.MKTP.PP.KD / SP.POP.TOTL, the EA21 figure is slightly higher at +21.94 log points due to country weighting, giving a difference of +8.13 log points and an hours share of **14.4%**.)

    -   **Hours worked per worker (**average_hours**, 2000--2023):** US hours fell **-5.37 log points** (-5.2%, from 1,887.58 to 1,788.88), while EA21 hours fell **-6.54 log points** (-6.3%, from 1,636.29 to 1,532.64), a difference of **+1.17 log points** in favour of the USA.

    -   **Sources, editions & quality ratings:** WDI (8 October 2026) real_gdp_growth and population: **High** for both USA and EA21. PWT 11.0 average_hours: **High** for USA; **Medium** for EA21 (built from PWT for 21 members; 0.5--1.8% below Eurostat\'s total hours).

2.  **Real GDP per head growth accounts for 88.4% of the log-point difference in real NNI per head growth between China and India from 2000 to 2023** (63.85 log points out of 72.24 log points).

    -   **Real NNI per head (**real_nni_per_head_ppp**, constant 2021 household-consumption PPPs):** China grew **+182.29 log points** (+519.0%, from 2,527.93 to 15,648.1), while India grew **+110.05 log points** (+200.6%, from 2,920.97 to 8,779.46) --- a difference of **+72.24 log points**.

    -   **Real GDP per head (**NY.GDP.PCAP.KN**):** China grew **+171.92 log points** (+458.0%, from 15,518.1 to 86,589.7), while India grew **+108.07 log points** (+194.7%, from 66,079.5 to 194,711) --- a difference of **+63.85 log points**.

    -   **Sources, editions & quality ratings:** NNI model 0.9.0 (latest, based on WDI 8 October 2026): China nni_growth / real_nni_per_head_ppp is **Medium** (growth overstated by \~1.8 points/year in 2010--2016; 2022--2023 are nowcasts); India is **Low** (GDP base year changed from 2011--12 to 2022--23, causing a series break; 2022--2023 are nowcasts).

3.  **Real GDP per head growth in Japan from 2000 to 2023 was more than twice (223% of) its total real NNI per head growth**.

    -   **Real NNI per head (**real_nni_per_head_ppp**):** Grew **+7.89 log points** (+8.2%, from 29,015 to 31,396 constant 2021 international dollars).

    -   **Real GDP per head (**NY.GDP.PCAP.KN**):** Grew **+17.62 log points** (+19.3%, from 3,943,590 to 4,703,430 constant yen).

    -   The remaining **-9.73 log points** came from negative combined contributions of the income gap (NNI/GDP) and deflator mix, which offset more than half of the real GDP per head gain.

    -   **Sources, editions & quality ratings:** NNI model 0.9.0 (latest) and WDI (8 October 2026). Japan real_nni_per_head_ppp / nni_growth: **Medium** (depreciation and depletion are estimated, not observed; 2022--2023 are nowcasts). Japan real_gdp_growth and population: **High**.

4.  **Rankings of change in workers per person (**employment_rate**) and growth in real NNI per head (**real_nni_per_head_ppp**), 2000 to 2023** (1 = highest; NNI model 0.9.0 latest, WDI 8 October 2026 & PWT 11.0):

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Rank**   **Economy (Workers per Person)**   **Change in Workers per Person (log pts / pp)**   **Quality Rating (Workers/Person)**   **Economy (Real NNI per Head)**   **Growth in Real NNI per Head (log pts / %)**   **Quality Rating (Real NNI/Head)**
  ---------- ---------------------------------- ------------------------------------------------- ------------------------------------- --------------------------------- ----------------------------------------------- --------------------------------------------------------
  **1**      India                              +18.60 / +7.91 pp                                 Low (proxy; 2019 source break)        China                             +182.29 / +519.0%                               Medium (2010--16 overstatement; 2022--23 nowcast)

  **2**      Euro area (EA21)                   +9.66 / +4.45 pp                                  Low (proxy)                           India                             +110.05 / +200.6%                               Low (2022 base-year break; 2022--23 nowcast)

  **3**      Japan                              +5.86 / +3.11 pp                                  Low (proxy)                           United States                     +27.96 / +32.3%                                 Medium (est. depreciation/depletion; 2022--23 nowcast)

  **4**      United Kingdom                     +5.12 / +2.45 pp                                  Low (proxy)                           United Kingdom                    +21.88 / +24.5%                                 Medium (est. depreciation/depletion; 2019--23 nowcast)

  **5**      United States                      +1.13 / +0.56 pp                                  Low (proxy)                           Euro area (EA21)                  +16.06 / +17.4%                                 Medium (est. depreciation/depletion; 2022--23 nowcast)

  **6**      China                              -7.37 / -4.07 pp                                  Low (proxy; informal emp.)            Japan                             +7.89 / +8.2%                                   Medium (est. depreciation/depletion; 2022--23 nowcast)
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

5.  **Ranking of accounting drivers of UK real NNI per head growth (NNI model 0.9.0 latest, WDI 8 October 2026 & PWT 11.0):**

    -   Because PWT 11.0 hours and employment end in **2023**, the full 5-part decomposition runs from **2000 to 2023** (total real NNI per head growth = **+21.88 log points**, from 31,196.3 to 38,827.8 constant 2021 international dollars):

        1.  **Output per hour worked (C4a):** **+17.62 log points** (gdp_per_hour: 59.98 to 71.53)

        2.  **Deflator mix (C2):** **+6.20 log points** (change(GDP deflator) - change(Household deflator))

        3.  **Workers per resident person (C4c):** **+5.12 log points** (employment_rate: 46.59% to 49.04%)

        4.  **Hours per worker (C4b):** **-2.92 log points** (average_hours: 1,567.9 to 1,522.8)

        5.  **Income gap (NNI/GDP, C1a):** **-4.14 log points** *(residual* 21.88 - 19.82 - 6.20*; note that UK NNI/GNI is held constant at its 2018 ratio from 2019 onward)*

    -   For the full **2000 to 2025** span (latest year available for the 3-part split), UK real NNI per head grew **+25.06 log points**, driven by **real GDP per head (+20.88 log points)**, **deflator mix (+7.25 log points)**, and **income gap (-3.07 log points)**.

    -   **Quality ratings:** UK nni_growth is **Medium** (depreciation and depletion are estimated, not observed; 2019--2025 are nowcasts); average_hours is **High**; employment_rate is **Low** (proxy).

6.  **2 years** (2011 and 2019) in the 2010s and 2020s when both economies had positive growth --- or **3 years** if including **2020**, when China grew (+2.07 log points) while India contracted (-6.92 log points).

    -   Using real GDP per head in nni_growth (WDI 8 October 2026, latest):

        -   **2011:** China **8.49** vs. India **3.69** log points (ratio 2.30×)

        -   **2019:** China **5.54** vs. India **2.76** log points (ratio 2.01×; also \>2× in percentage terms: 5.69% vs. 2.80%)

        -   **2020--2025:** In 2021--2025, India grew faster than China every year (including 2025 from NY.GDP.PCAP.KN: India +6.41 log points vs. China +5.01 log points).

    -   **Quality ratings:** real_gdp_growth is **Medium** for China (overstated by \~1.8 points/year in 2010--2016) and **Low** for India (2022 base-year break).

7.  **The largest revision to UK real GDP per head growth in recent years was in 2021: a downward revision of -0.56 log points**, from **+8.40** in the WDI March 2024 (archive) edition to **+7.84** in the WDI 8 October 2026 (latest) edition.

    -   The second largest was in **2020**, revised upward by **+0.54 log points** (from **-11.30** in March 2024 to **-10.76** in 8 October 2026). In **2022** (the last overlapping year), it was revised by **-0.30 log points** (from **+4.34** to **+4.04**).

    -   **Quality ratings:** UK real_gdp_growth and population are **High**.

8.  **No.** Conceptually, labour productivity is *output per hour worked* (real GDP / total hours), so working more hours does not by itself raise productivity. Even if referring to India\'s **real GDP per head** growth from 2000 to 2023 (+108.07 log points), it was driven overwhelmingly by **output per hour worked**, while **hours per worker fell**:

    -   **Output per hour worked (**gdp_per_hour**):** Rose from **3.18** (2000) to **7.99** (2023) constant 2021 international dollars/hour --- **+92.1 log points** (+151.1%), accounting for **85.2%** of real GDP per head growth.

    -   **Hours per worker (**average_hours**):** Fell from **2,445.67** (2000) to **2,382.58** (2023) hours/year --- **-2.61 log points** (-2.6%).

    -   **Workers per person (**employment_rate**):** Rose from **38.68%** to **46.59%** --- **+18.60 log points** (+7.91 pp), though distorted by a **2019 employment source break** (ETD to ILO official) that shifted \~9 points from productivity to workers per person in 2019.

    -   **Sources, editions & quality ratings:** NNI model 0.9.0 (latest), WDI (8 October 2026) & PWT 11.0. All Indian productivity, hours, and employment series are rated **Low** (2022 GDP base-year break, 2019 employment break, and weak underlying PWT hours data).

9.  **In recent overlapping years (up to 2022), revisions to China\'s real NNI per head *growth* are small and driven by offsetting changes in the deflator mix, income gap, and real GDP per head, while the \~1.6% upward revision to its *level* is driven mainly by a downward revision to China\'s 2021 household-consumption PPP**.

    -   Comparing WDI **8 October 2026 (latest)** against **March 2024 (archive)** for **2022**:

        -   **Growth (**nni_growth**):** Revised by **+0.08 log points** (from **2.83** to **2.91**), driven by **deflator mix (-0.29 log pts**, from +0.25 to -0.04), **income gap (+0.22 log pts**, from -0.38 to -0.16), and **real GDP per head (+0.14 log pts**, from 2.96 to 3.10).

        -   **Level (**real_nni_per_head_ppp**):** Revised up by **+238.3** (+1.62%, from **14,677.7** to **14,916.0** constant 2021 international dollars), largely because China\'s 2021 household-consumption PPP (PA.NUS.PRVT.PP) was revised down by 1.52% (from **4.0748** to **4.01283**), which scales up the entire constant-2021 PPP series.

    -   More broadly, national accounts revisions incorporate improved source data, methods, and classifications as they become available (\[qna17-12.1\]).

    -   **Quality ratings:** China nni_growth / real_nni_per_head_ppp: **Medium** (2010--2016 overstatement; 2022 is a nowcast).

10. **Real GDP in PPP dollars in 2022 (**NY.GDP.MKTP.PP.KD**, constant 2021 international dollars, WDI 8 October 2026):**

    -   **USA:** **\$24,324.5 billion** (\$24.32 trillion)

    -   **UK (GBR):** **\$3,650.98 billion** (\$3.65 trillion)

    -   **Quality ratings:** **Medium** for both USA and GBR PPP series (2022 onwards extrapolated from the ICP 2021 benchmark). (Note: PWT 11.0 rgdpo for 2022 gives \$24,282.7 billion for the USA and \$3,471.95 billion for the UK.)

11. **No --- on a *change* basis from 2000 to 2023, the average US resident worked *fewer* hours per person for their extra income, whereas the average euro area resident worked *more*.**

    -   **USA (2000--2023):** Real NNI per head rose **+27.96 log points** (+32.3%, from 46,007.1 to 60,849.0), while total hours worked per person (average_hours × employment_rate) **fell -4.24 log points** (from 928.6 to 890.0 hours/person/year), as falling hours per worker (-5.37 log points) outweighed a slight rise in workers per person (+1.13 log points).

    -   **Euro area (EA21, 2000--2023):** Real NNI per head rose **+16.06 log points** (+17.4%, from 34,088.4 to 40,025.1), while total hours worked per person **rose +3.12 log points** (from 718.0 to 740.7 hours/person/year), because a large rise in workers per person (+9.66 log points) outweighed falling hours per worker (-6.54 log points).

    -   (In **levels**, however, US workers still worked more hours per year in 2023 --- 1,788.9 vs. 1,532.6 hours --- and all figures exclude unpaid work at home.)

    -   **Sources, editions & quality ratings:** NNI model 0.9.0 (latest), WDI (8 October 2026) & PWT 11.0. real_nni_per_head_ppp: **Medium** (est. depreciation/depletion; 2022--2023 nowcasts); average_hours: **High** (USA), **Medium** (EA21); employment_rate: **Low** (proxy).

12. **This question cannot be answered from the attached file.** Measuring what the average Chinese resident earned from investment abroad requires **balance of payments primary income data** --- specifically, *gross investment/property income receivable from the rest of the world* by Chinese residents, divided by China\'s resident population.

    -   **Nearest available measure (not the one asked for):** The file only allows calculating **net primary income from abroad per head** using (GNI - GDP) / Population (NY.GNP.MKTP.CD, NY.GDP.MKTP.CD, and SP.POP.TOTL, WDI 8 October 2026), which nets out income paid to foreign investors and also includes cross-border employee compensation and taxes/subsidies (\[esa10-8.94\]):

        -   **2020:** -$83.3**perhead(currentUS$)

        -   **2021:** **-\$87.9** per head

        -   **2022:** **-\$108.6** per head

        -   **2023:** **-\$95.1** per head

    -   **Quality ratings:** China gni and population are **High** (note that current US\$ figures move with exchange rates and are not PPP-adjusted).

# Claude Opus File 1

These answers use the attached file only, apart from one flagged estimate in question 12.

**Basis for all answers**

-   **NNI stops early.** The only NNI series is the World Bank\'s adjusted NNI (GNI less depreciation and natural resource depletion). It ends in 2021, or 2018 for the UK. For 2023 I use real GNI per head, which does not deduct depreciation.

-   **Real terms.** I deflate NNI and GNI by the GDP deflator. Growth rates are then the same in constant national prices and constant PPP dollars.

-   **Shares** use log growth, so they add to 100%. A share above 100% means other drivers pulled the other way.

-   **Editions.** I use the October 2026 edition unless stated. It revised GDP but left NNI unchanged, so for questions 2 and 3 I lead with the March 2024 edition, where the two should match better.

**1. Hours per worker and the US--euro area growth gap**

**About 14% of the gap, or 1.5 of 11.1 percentage points.** Real GDP per head grew 35.1% in the US and 23.9% in the euro area.

  -------------------------------------------------------------------------
  **Driver, 2000--2023**     **US**      **Euro area**   **Share of gap**
  -------------------------- ----------- --------------- ------------------
  GDP per hour               +40.9%      +20.1%          +186%

  Hours per worker           −5.2%       −6.3%           **+14%**

  Workers per person         +1.1%       +10.1%          −99%
  -------------------------------------------------------------------------

Hours fell in both, but by less in the US.

**2. China--India gap in real NNI per head**

**All of it and more: about 124%, for 2000--2021.**

  -------------------------------------------------------------------------
  **2000--2021**                **China**   **India**   **Share of gap**
  ----------------------------- ----------- ----------- -------------------
  Real GDP per head             +412%       +160%       **124%**

  NNI relative to GDP           −14.1%      −2.2%       −24%

  Real NNI per head             +339%       +154%       100%
  -------------------------------------------------------------------------

-   China\'s NNI fell relative to its GDP, which narrowed the gap.

-   The October 2026 edition gives 125%.

-   To 2023, using GNI, the share is 99% (GNI per head grew 461% in China and 194% in India).

**3. Japan\'s real NNI per head**

**All of it and more: about 127%, for 2000--2021.** Real NNI per head grew 10.5% and real GDP per head 13.6%. NNI fell 2.7% relative to GDP, which offset part of the growth.

-   **Sensitivity:** the October 2026 edition gives 151%, because it sets revised GDP against unrevised NNI.

-   **To 2023, using GNI:** GDP per head accounts for about 81% of the 24.4% growth. Rising net income from abroad accounts for the other 19%.

**4. Rankings**

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Economy**   **Workers per person, 2000→2023**   **Change**   **Rank**   **NNI per head, 2000--2018**   **Rank**   **NNI per head, 2000--2021**   **GNI per head, 2000--2023**   **Rank**
  ------------- ----------------------------------- ------------ ---------- ------------------------------ ---------- ------------------------------ ------------------------------ ----------
  India         0.387→0.466                         +20.4%       1          +149%                          2          +153%                          +194%                          2

  Euro area     0.439→0.483                         +10.1%       2          +16.0%                         6          +14.4%                         +24.3%                         5

  Japan         0.515→0.546                         +6.0%        3          +17.7%                         4          +10.2%                         +24.4%                         4

  UK            0.466→0.490                         +5.3%        4          +16.4%                         5          n/a                            +19.6%                         6

  US            0.492→0.498                         +1.1%        5          +22.2%                         3          +24.9%                         +32.2%                         3

  China         0.573→0.532                         −7.1%        6          +287%                          1          +336%                          +461%                          1
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

NNI is ranked over 2000--2018, the longest period covering all six. The top three are the same in every period. The order of Japan, the UK and the euro area is close and depends on the end year.

**5. Drivers of UK real NNI per head, 2000--2018**

Real NNI per head grew **16.4%**.

  ---------------------------------------------------------------------------
  **Rank**   **Driver**                  **Change**   **Share of growth**
  ---------- --------------------------- ------------ -----------------------
  1          GDP per hour                +17.3%       +105%

  2          Workers per person          +5.1%        +33%

  3          Hours per worker            −2.0%        −13%

  4          NNI relative to GDP         −3.7%        −25%
  ---------------------------------------------------------------------------

-   This ranks from most positive to most negative. By size alone, NNI relative to GDP is third.

-   Of the −25%, about −11 points is lower net income from abroad and −14 points is higher depreciation and depletion.

-   The March 2024 edition puts the NNI/GDP drag at −22%.

-   Using GNI to 2023, the order is the same for productivity (+99%) and workers (+29%). Hours (−16%) then drag more than GNI relative to GDP (−11%).

**6. China growing at least twice as fast as India**

**Three years: 2011, 2019 and 2020**, out of 2010--2025.

  -----------------------------------------------------------------------
  **Year**             **China**                **India**
  -------------------- ------------------------ -------------------------
  2011                 8.9%                     3.8%

  2019                 5.7%                     2.8%

  2020                 2.1%                     −6.7%
  -----------------------------------------------------------------------

-   2020 counts because China grew while India shrank, though no meaningful ratio exists. Without it the answer is two.

-   2019 is marginal, at 2.04 times. In the March 2024 edition it was 1.98 times.

**7. Largest revision to UK growth in GDP per head**

**2021, revised down by 0.6 percentage points, from 8.8% to 8.2%.** This compares the March 2024 and October 2026 editions, which overlap to 2022.

  -------------------------------------------------------------------------
  **Year**   **March 2024**    **October 2026**    **Revision (points)**
  ---------- ----------------- ------------------- ------------------------
  2017       1.96%             2.46%               +0.50

  2018       0.79%             1.06%               +0.27

  2019       1.07%             0.74%               −0.33

  2020       −10.69%           −10.20%             +0.49

  **2021**   **8.76%**         **8.16%**           **−0.61**

  2022       4.43%             4.13%               −0.31
  -------------------------------------------------------------------------

Over three-quarters of the 2021 revision came from population, whose growth went from −0.1% to +0.4%. GDP growth was revised by only 0.13 points.

**8. India\'s productivity and hours worked**

**No. Hours per worker fell 2.6% from 2000 to 2023, so they slightly reduced output per worker.**

  -----------------------------------------------------------------------
  **2000--2023**             **Change**
  -------------------------- --------------------------------------------
  GDP per hour               +151% (about 4.1% a year)

  GDP per worker             +145% (about 4.0% a year)

  Hours per worker           −2.6% (2,446 to 2,383 a year)

  Workers                    +64%

  Total hours                +59%
  -----------------------------------------------------------------------

-   Longer hours cannot directly raise GDP per hour. They could raise GDP per worker, but here they contributed about −3% of its growth.

-   More total hours did raise **total GDP**, accounting for about 34% of its growth. GDP per hour accounts for 66%.

-   All the gain in GDP per hour came by 2018. It was roughly flat to 2023, as recorded employment jumped from 493 million to 670 million. Part of that jump may reflect how employment is measured.

**9. Revisions to China\'s real NNI per head**

**In the published data, only the GDP deflator, and the effect is tiny.** NNI, population and the exchange rate are identical in both editions to 2021. Growth in real NNI per head is revised by −0.03 points in 2019, −0.04 in 2020 and +0.08 in 2021.

That understates the likely revision, because NNI has not been updated for revised GDP. GNI shows what is probably coming:

  ----------------------------------------------------------------------------------
  **Revision to growth (points)**        **2019**   **2020**   **2021**   **2022**
  -------------------------------------- ---------- ---------- ---------- ----------
  Real GNI per head                      +0.11      +0.11      +0.12      +0.37

  from real GDP per head                 +0.12      +0.10      +0.12      +0.15

  from net income from abroad            0.00       +0.01      0.00       +0.22
  ----------------------------------------------------------------------------------

**The underlying driver is therefore higher real GDP for 2019--2021, and mainly net income from abroad in 2022.** Revisions to depreciation cannot be seen in this file.

**10. Real GDP in PPP dollars, 2022**

In constant 2021 international dollars:

-   **US: \$24.3 trillion**

-   **UK: \$3.65 trillion**, about 15% of the US figure

At 2022 prices, the figures are \$26.1 trillion and about \$4.1 trillion, but those are not real GDP.

**11. Have Americans worked harder for their extra income?**

**No, if \"harder\" means more hours.** Hours per resident fell in the US and rose in the euro area.

  ------------------------------------------------------------------------
  **2000--2023**                    **US**             **Euro area**
  --------------------------------- ------------------ -------------------
  Real GDP per head (2021 PPP \$)   +\$19,300 (+35%)   +\$11,000 (+24%)

  Hours per resident                929→890 (−4.2%)    718→741 (+3.2%)

  Hours per worker                  −5.2%              −6.3%

  GDP per hour                      +41%               +20%
  ------------------------------------------------------------------------

-   The US gain came from more output per hour. In the euro area, more hours per resident explain about 15% of the gain, because more people were in work.

-   The average American still works about 20% more hours in total.

-   The data do not measure effort per hour.

**12. Chinese residents\' income from investment abroad**

**The file cannot give gross earnings. It shows only net income from abroad, which was negative: about −\$375 per person over the four years.**

  ----------------------------------------------------------------------------------
  **GNI minus GDP**          **2020**   **2021**   **2022**   **2023**   **Total**
  -------------------------- ---------- ---------- ---------- ---------- -----------
  US\$ billion               −118       −124       −153       −134       −529

  US\$ per person            −83        −88        −109       −95        −375

  Yuan per person            −575       −566       −731       −673       −2,546
  ----------------------------------------------------------------------------------

-   China paid foreigners more than its residents received from abroad. The figure also includes cross-border wages, so it is not purely investment income.

-   **Gross earnings, from memory and unchecked:** balance of payments data suggest roughly \$200--250 billion a year, or about \$140--180 per person. Check this against China\'s State Administration of Foreign Exchange (SAFE) before using it.

-   Much of that goes to the state, through official reserves, and to companies, not directly to households.

# Claude Opus File 2

Unless I say otherwise:

-   **Source:** figures are from the file\'s latest edition, the World Bank\'s World Development Indicators (WDI) of 8 October 2026. Hours and employment are from Penn World Table (PWT) 11.0.

-   **Units:** \"lp\" means log points (100 × the change in the natural log). I use them for shares because they add up exactly.

-   **Real NNI:** this is in constant 2021 international dollars. It is a nowcast after 2021 (after 2018 for the UK).

**1. US--euro area gap in GDP per head growth: the part due to hours per worker**

**About 14% of the gap, or 1.2 of 8.1 lp.** Hours per worker fell in both economies, but by less in the US.

  --------------------------------------------------------------------------------
  **2000--2023, lp**                         **US**     **Euro area**   **Gap**
  ------------------------------------------ ---------- --------------- ----------
  Output per hour                            34.3       18.8            +15.5

  **Hours per worker**                       **-5.4**   **-6.5**        **+1.2**

  Workers per person                         1.1        9.7             -8.5

  **Real GDP per head (2021 PPPs)**          **30.1**   **21.9**        **+8.1**
  --------------------------------------------------------------------------------

In percentages, GDP per head grew 35.1% in the US and 24.5% in the euro area. Hours explain about 1.5 points of that 10.5-point gap. Using euro area GDP in constant euros instead, the share is still about 14%.

*Quality: Medium (PPPs after 2021 are extrapolated; euro area hours are estimated).*

**2. China--India gap in real NNI per head growth: the part due to real GDP per head**

**About 88%, or 63.9 of 72.2 lp.**

  --------------------------------------------------------------------------------------------
  **2000--2023, lp**                                       **China**   **India**   **Gap**
  -------------------------------------------------------- ----------- ----------- -----------
  **Real GDP per head**                                    **171.9**   **108.1**   **+63.9**

  Deflator mix (GDP prices relative to household prices)   26.7        5.0         +21.7

  Income gap (NNI relative to GDP)                         -16.4       -3.0        -13.3

  **Real NNI per head**                                    **182.3**   **110.0**   **+72.2**
  --------------------------------------------------------------------------------------------

Real NNI per head rose 519% in China and 201% in India.

India\'s new GDP base adds an unusual 6.3 lp to its deflator mix in 2022. Using the March 2024 edition\'s India figures for that year, the share would be about 83%.

*Quality: China Medium (growth probably overstated in 2010--2016); India Low (break in the GDP series).*

**3. Japan: the part of real NNI per head growth due to real GDP per head**

**More than all of it: about 223%.** Real GDP per head grew 17.6 lp (19.3%), but real NNI per head grew only 7.9 lp (8.2%). Two things offset more than half of the GDP growth:

-   **Deflator mix, -5.9 lp:** household prices rose relative to GDP prices.

-   **Income gap, -3.9 lp:** NNI fell relative to GDP, mostly in 2020 and 2021.

*Quality: Medium (depreciation and depletion are estimated).*

**4. Rankings, 2000 to 2023**

  -------------------------------------------------------------------------------------------------------
  **Rank**   **Change in workers per person**          **Growth in real NNI per head (average a year)**
  ---------- ----------------------------------------- --------------------------------------------------
  1          India: +7.9 points (38.7% to 46.6%)       China: +519% (8.2%)

  2          Euro area: +4.4 points (43.9% to 48.3%)   India: +201% (4.9%)

  3          Japan: +3.1 points (51.5% to 54.6%)       US: +32.3% (1.2%)

  4          UK: +2.4 points (46.6% to 49.0%)          UK: +24.5% (1.0%)

  5          US: +0.6 points (49.2% to 49.8%)          Euro area: +17.4% (0.7%)

  6          China: -4.1 points (57.3% to 53.2%)       Japan: +8.2% (0.3%)
  -------------------------------------------------------------------------------------------------------

India\'s first place for workers is uncertain, because its employment source changes in 2019. Leaving out that year, its rise is 10.7 lp, only just ahead of the euro area\'s 9.7 lp.

*Quality: workers per person is Low for all (it divides by the whole population, not those of working age). NNI per head is Medium, except India, which is Low.*

**5. UK: drivers of growth in real NNI per head**

The full five-way split ends in 2023, the last year with hours data. Real NNI per head grew 21.9 lp (24.5%) from 2000 to 2023.

  -------------------------------------------------------------------------------
  **Rank**   **Driver**                            **lp**   **Share of growth**
  ---------- ------------------------------------- -------- ---------------------
  1          Output per hour worked                +17.6    81%

  2          Deflator mix                          +6.2     28%

  3          Workers per resident                  +5.1     23%

  4          Hours per worker                      -2.9     -13%

  5          Income gap (NNI relative to GDP)      -4.1     -19%
  -------------------------------------------------------------------------------

To 2025, only three drivers are available. Growth was 25.1 lp (28.5%):

-   **Real GDP per head:** +20.9 lp (83%)

-   **Deflator mix:** +7.3 lp (29%)

-   **Income gap:** -3.1 lp (-12%)

*Quality: Medium (depreciation is estimated; NNI is a nowcast from 2019).*

**6. Years when China\'s GDP per head grew at least twice as fast as India\'s**

**Three years out of 16 (2010--2025): 2011, 2019 and 2020.** If you count only years when both economies grew, it is two.

  -----------------------------------------------------------------------------------
  **Real growth per head**   **China**   **India**   **Ratio**
  -------------------------- ----------- ----------- --------------------------------
  2011                       8.9%        3.8%        2.4

  2019                       5.7%        2.8%        2.04

  2020                       2.1%        -6.7%       Not meaningful (India shrank)
  -----------------------------------------------------------------------------------

Neither 2011 nor 2019 is secure:

-   **2011:** it drops out if China\'s growth was overstated by about 1.8 points, as the study cited in the file suggests for 2010--2016.

-   **2019:** it just misses in the March 2024 edition, at 1.98.

India grew faster than China in 2015, 2016 and every year from 2021 to 2025.

*Quality: China Medium; India Low (for the reasons in question 2).*

**7. Largest recent revision to UK growth in GDP per head**

**2021, revised down by 0.6 percentage points, from 8.8% to 8.2%.** This compares the March 2024 and October 2026 editions, which overlap to 2022.

  ------------------------------------------------------------------------------------------
  **Real GDP per head growth**   **March 2024**   **October 2026**   **Revision (points)**
  ------------------------------ ---------------- ------------------ -----------------------
  2019                           1.1%             0.7%               -0.3

  2020                           -10.7%           -10.2%             +0.5

  **2021**                       **8.8%**         **8.2%**           **-0.6**

  2022                           4.4%             4.1%               -0.3
  ------------------------------------------------------------------------------------------

About four-fifths of the 2021 revision comes from population, which now shows growth of 0.4% rather than a fall of 0.1%. Growth in total GDP was revised by only 0.1 points. The two editions show what changed, not when it was first published.

*Quality: High.*

**8. Is India\'s productivity growth mainly due to more hours worked?**

**No.** Productivity here is output per hour, so longer hours do not raise it directly. Hours per worker also fell slightly over the period.

  -----------------------------------------------------------------------
  **2000--2023**           **Change**                            **lp**
  ------------------------ ------------------------------------- --------
  Output per hour          +151% (about 4.1% a year)             +92.1

  Hours per worker         -2.6% (2,446 to 2,383 a year)         -2.6

  Output per worker        +145%                                 +89.5
  -----------------------------------------------------------------------

-   **Output per worker:** all of the growth came from output per hour. Hours per worker rose 6.5% to 2019, then fell.

-   **Total GDP:** more hours did matter here. Total hours rose 59%, because there were more workers, and account for about a third of GDP growth. Output per hour accounts for the other two-thirds.

*Quality: Low (weak hours data and a new GDP base). The 2019 change of employment source alone cuts measured productivity growth by about 9 points, so the true rise may be larger.*

**9. What drives revisions in China\'s real NNI per head?**

**The price comparison (PPP), not new information about China\'s growth.** The 2021 PPP for household consumption was revised from 4.075 to 4.013 yuan per international dollar. That raises the level by about 1.5% in every year.

  -------------------------------------------------------------------------
                      **March 2024**    **October 2026**     **Revision**
  ------------------- ----------------- -------------------- --------------
  Level, 2021         14,268            14,489               +1.5%

  Level, 2022         14,678            14,916               +1.6%

  Growth, 2021        10.69 lp          10.70 lp             +0.01

  Growth, 2022        2.83 lp           2.91 lp              +0.08
  -------------------------------------------------------------------------

The PPP explains all of the 2021 level revision and about 95% of the 2022 one. Growth barely changed because the revisions to its parts offset each other. In 2022 these were:

-   **Income gap:** +0.22 lp

-   **Real GDP per head:** +0.14 lp

-   **Deflator mix:** -0.29 lp

China\'s GNI was revised up by about 2% for 2021, but the published NNI series was not updated. Revisions may therefore still be to come. The older edition ends in 2022, so later years cannot be compared.

*Quality: Medium (growth probably overstated in 2010--2016; 2022 is a nowcast).*

**10. Real GDP in 2022, in PPP dollars**

  -------------------------------------------------------------------------
  **Constant 2021 international dollars**             **2022**
  --------------------------------------------------- ---------------------
  **US**                                              **\$24.3 trillion**

  **UK**                                              **\$3.65 trillion**
  -------------------------------------------------------------------------

The US economy was about 6.7 times the size of the UK\'s. The March 2024 edition shows \$21.5 trillion and \$3.19 trillion, but those are in 2017 prices, so the two sets should not be compared.

*Quality: the file does not rate this series. I would treat it as Medium, like its other PPP measures.*

**11. Has the average American worked harder for their extra income?**

**No, not if \"harder\" means more hours.** The average US resident worked fewer hours in 2023 than in 2000, while the average euro area resident worked more.

  ----------------------------------------------------------------------------
  **2000 to 2023**           **US**                   **Euro area**
  -------------------------- ------------------------ ------------------------
  Paid hours per resident    929 to 890 (-4.2%)       718 to 741 (+3.2%)

  Hours per worker           1,888 to 1,789 (-5.2%)   1,636 to 1,533 (-6.3%)

  Real NNI per head          +\$14,842 (+32.3%)       +\$5,937 (+17.4%)

  Real NNI per hour worked   +38.0%                   +13.8%
  ----------------------------------------------------------------------------

All of the US income gain came from more income per hour. In the euro area, about a fifth came from more hours per resident, because more people were in work.

Americans do still work more: about 20% more hours per resident in 2023. The data cover residents rather than citizens, and do not measure effort or unpaid work at home.

*Quality: Medium (depreciation is estimated; euro area hours are estimated).*

**12. Chinese residents\' earnings from investment abroad, 2020 to 2023**

**The file cannot answer this directly.** It has no figure for investment income received from abroad. The nearest measure is GNI minus GDP. That is *net* income from abroad: investment income and cross-border pay received, minus the same items paid to foreigners \[esa10-8.94\].

That net figure was negative every year:

  --------------------------------------------------------------------------------------------
  **Year**    **Net income from abroad**   **Per resident (US\$)**   **Per resident (yuan)**
  ----------- ---------------------------- ------------------------- -------------------------
  2020        -\$118 billion               -\$83                     -575

  2021        -\$124 billion               -\$88                     -566

  2022        -\$153 billion               -\$109                    -731

  2023        -\$134 billion               -\$95                     -673

  **Total**   **-\$529 billion**           **-\$375**                **-2,546**
  --------------------------------------------------------------------------------------------

So foreigners earned more from China than China\'s residents earned abroad. This does not mean residents earned nothing abroad.

From memory, and not checked, China\'s gross investment income from abroad was roughly \$200--250 billion a year. That is about \$140--180 per resident a year. Much of it goes to the central bank, state banks and companies rather than to households.

For a firm answer you need \"investment income, credit\" from China\'s balance of payments, published by its State Administration of Foreign Exchange (SAFE) and the IMF.

*Quality: GNI is High; the file does not rate the GNI minus GDP difference. My gross estimate is low confidence.*
