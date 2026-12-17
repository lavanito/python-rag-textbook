# National income data, passages, definitions, rules and ratings

# How to use this file

1. Choose the measure that the question asks for. If it is not in the model results below, calculate it from the data and show the formula.
2. If neither is possible, say so first. If you then give the nearest measure, say that it is not the one asked for.
3. With every figure, state its source, edition and data quality rating, and the reason for the rating if it is not High.
4. A level and a change are different answers. Give the one asked for.
5. "Last year" and "latest" mean the last year in the data for that economy and measure. State the year.
6. Compare editions only for the same measure, economy and year, and name both editions.
7. Cite the passage id for each statement taken from a passage.
8. If the question cannot be answered from this file, say so and name the data needed.

# Which series to use

- Growth in real output: WDI NY.GDP.MKTP.KN, or PWT rgdpna. Never rgdpo: its growth mixes in changes in relative prices, so it is used for levels only.
- Levels across economies: a series converted with purchasing power parities (PPPs), never with market exchange rates.
- Growth over time in one economy: the economy's own constant prices. Current-PPP figures include inflation.
- A ratio of two economies at current PPPs and the same ratio at constant PPPs can move differently. Say which is used.
- PPPs after 2021 are extrapolated from the ICP 2021 benchmark.
- Output per hour: real GDP divided by persons engaged times average hours. Hours end in 2023.
- Net national income (NNI): WDI adjusted NNI, which deducts depreciation and depletion, is published to 2021 (United Kingdom 2018). After that, GNI times the last published ratio of NNI to GNI; flag it as a nowcast.
- India: the source of the employment data changes in 2019; GDP is on a new base from 2022.
- The two WDI editions show which values changed, not when they were first published.

# Definitions

**GNI per head at purchasing power parities** (current international dollars). Gross national income (the income earned by an economy's residents, at home and abroad) converted to international dollars with purchasing power parities, which allow for differences in price levels between economies, divided by the resident population. It compares income per head in terms of what it would buy at the same prices in every economy. What it leaves out: It counts the income of firms and government as well as households, before depreciation; it is an average, so it says nothing about how income is shared; it leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women; and price comparisons for some services, such as government health and education, are weak. See esa10-8.94; ppp23-1.13; esa10-11.05; ppp23-4.16.

**Population, total** (people). The number of people living in the economy at mid-year, counting all residents whatever their legal status or citizenship. What it leaves out: Between censuses the figures are estimates; India's last census was in 2011. See esa10-11.05.

**Real GDP per hour worked, at constant 2021 PPPs** (constant 2021 international dollars per hour). GDP at 2021 prices, converted with 2021 purchasing power parities, divided by the total hours worked in the year (persons in work times their average annual hours). What it leaves out: Hours count paid work and self-employment, not unpaid work at home, such as caring, cooking and cleaning, most of it done by women; total hours are built from Penn World Table estimates; and the output of public services is often measured by what goes in, so output per hour there says little about productivity. See esa10-8.89; esa10-11.27; ppp23-1.13; ons-psp-1.

**Growth in real NNI per head from the year before, split into parts** (log points). The change from the year before in real NNI (net national income) per head, in log points, in five parts that add up exactly: income gap, deflator mix, output per hour worked, hours per worker and workers per person. What it leaves out: It leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women. After the last year with published NNI (2021; United Kingdom 2018), the income gap is estimated, not measured. See sna08-2.144; sna25-3.145.

**Growth in real GDP (total, not per head) from the year before** (log points). The change from the year before in GDP at constant prices, in log points (100 times the change in the natural log); close to the percentage change for small changes. What it leaves out: It measures output, not income or well-being; it leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women; and growth in services whose prices are hard to measure, such as public services, is uncertain. See esa10-8.89; esa10-10.20; ons-psp-1.

**GDP per head at purchasing power parities** (current international dollars). Gross domestic product (the value of what is produced in the economy) converted to international dollars with purchasing power parities, divided by the resident population. What it leaves out: It measures what is produced inside the economy, not residents' income: in Ireland the two differ widely because of multinationals' profits; it leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women; and price comparisons for some services, such as government health and education, are weak. See esa10-8.89; ppp23-1.13; esa10-11.05; cso-gnistar-1; ppp23-4.16.

**GNI, total** (current US dollars). Gross national income (the total income earned by all residents of an economy, at home and abroad) in current US dollars. What it leaves out: A total in US dollars moves with exchange rates as well as with income, so it is no guide to living standards; the World Bank's note does not say which exchange rate converts it; and it leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women. See esa10-8.94.

**Average annual hours worked per person engaged** (hours a year). The average number of hours worked in a year by each person in work (Penn World Table's "persons engaged"), employees and self-employed together. What it leaves out: It counts paid work and self-employment, not unpaid work at home, such as caring, cooking and cleaning, most of it done by women; and it averages full-time and part-time workers together. See esa10-11.27.

**Real NNI per head, at constant 2021 household-consumption PPPs** (constant 2021 international dollars). Net national income (gross national income less depreciation and natural resource depletion) per head, deflated by the household consumption deflator, and expressed in 2021 international dollars using the 2021 purchasing power parity for household consumption. What it leaves out: It is an average, so it says nothing about how income is shared; it leaves out unpaid work at home, such as caring, cooking and cleaning, most of it done by women; after the last year with published NNI (2021; United Kingdom 2018), the deduction for depreciation and depletion is estimated; and the 2021 purchasing power parity is itself an estimate. See sna08-2.144; sna25-3.145; ppp23-1.13; ppp23-1.31.

**Real NNI per hour worked, at constant 2021 household-consumption PPPs** (constant 2021 international dollars per hour). Net national income (gross national income less depreciation and natural resource depletion), deflated by the household consumption deflator and expressed in 2021 international dollars using the 2021 purchasing power parity for household consumption, then divided by the total hours worked in the economy in the year. It shows national income per hour worked. What it leaves out: NNI counts residents' income wherever it is earned, but hours count work done inside the economy, so the two do not match where many people work across a border (Luxembourg, for example); and hours leave out unpaid work at home, such as caring, cooking and cleaning, most of it done by women. See sna08-2.144; esa10-11.27.

**Employment rate** (per cent of total population). A stand-in for the employment rate: persons in work divided by the total population, in per cent. The usual rate divides by the population aged 15 to 64. What it leaves out: Because it divides by the whole population, children and retired people included, it is lower than the usual rate; and it counts paid work and self-employment, not unpaid work at home, such as caring, cooking and cleaning, most of it done by women. See .

**GDP by spending component** (per cent of GDP). A stand-in for the split of GDP by spending: household consumption as a per cent of GDP only. Government consumption, investment and net trade are not in the data. What it leaves out:  See esa10-8.89.

**Real GDP per head compared with its 2000 to 2007 trend** (per cent above (+) or below (-) the trend). How far real GDP per head is above or below the level it would have reached had it kept growing at its average rate from 2000 to 2007, in per cent. What it leaves out: The gap depends on the years chosen for the trend: a different period or method gives a different gap. See .

# Formulas



Each formula below is an identity, except the ratio of NNI to GNI after its last published year.

```
NNI to GNI[e, t, r]
    = Adjusted NNI in dollars[e, t, r] / GNI in dollars[e, t, r]
```

WDI publishes adjusted NNI to 2021 (the United Kingdom to 2018). After that, the ratio is kept at its last published value, and the year is flagged "nowcast".

```
NNI[e, t, r]
    = GNI[e, t, r] × NNI to GNI[e, t, r]

GDP deflator[e, t, r]
    = GDP[e, t, r] / GDP volume[e, t, r]

Household deflator[e, t, r]
    = Household consumption[e, t, r] / Household consumption volume[e, t, r]

Unscaled real NNI per head[e, t, r]
    = NNI[e, t, r] / Household deflator[e, t, r] / Population[e, t, r]

Real NNI per head at constant 2021 PPPs[e, t, r]
    = NNI[e, 2021, r] / Household PPP[e, 2021, r] / Population[e, 2021, r]
      × Unscaled real NNI per head[e, t, r]
      / Unscaled real NNI per head[e, 2021, r]
```

WDI's household consumption volume is in dollars at one fixed exchange rate, so the household deflator and unscaled real NNI per head are used only as changes, or as ratios between two years of the same economy. The fixed rate then cancels.

### Growth split

`change(x)` is 100 × (ln x[e, t, r] − ln x[e, t−1, r]), in log points.

```
C1a income gap[e, t, r]
    = change(NNI / GDP)

C2 deflator mix[e, t, r]
    = change(GDP deflator) − change(Household deflator)

C4 real GDP per head[e, t, r]
    = change(GDP volume / Population)

Growth in real NNI per head[e, t, r]
    = change(Unscaled real NNI per head)
```

**Check 1 (identity).** C1a + C2 + C4 = growth in real NNI per head. It is exact because

```
NNI / (Household deflator × Population)
    = (NNI / GDP) × (GDP deflator / Household deflator) × (GDP volume / Population)
```

### Split of C4

Hours and persons in work are available to 2023. For later years, C4 is not split.

```
C4a output per hour worked[e, t, r]
    = change(GDP volume / (Persons in work × Hours per worker))

C4b hours per worker[e, t, r]
    = change(Hours per worker)

C4c workers per person[e, t, r]
    = change(Persons in work / Population)
```

**Check 2 (identity).** C4a + C4b + C4c = C4.

### Check against WDI

```
CHK[e, t, r]
    = change(Adjusted NNI per head in dollars × Exchange rate / Household deflator)
      − (C1a + C2 + C4)
```

CHK is zero where WDI converts at the official exchange rate. If it exceeds 1 percentage point, the data quality rating is Low.

### Known breaks

- **India, 2019:** the source of the employment data changes, so C4a and C4c move in opposite directions. Their sum is unaffected.
- **India, 2022:** GDP is on a new base from 2022, and on the old base for 2021.

# Model results (NNI model 0.9.0)

measure|edition|economy|2000|2001|2002|2003|2004|2005|2006|2007|2008|2009|2010|2011|2012|2013|2014|2015|2016|2017|2018|2019|2020|2021|2022|2023|2024|2025
[gni_per_head_ppp: GNI per head at purchasing power parities; current international dollars]
gni_per_head_ppp|latest|USA|36810|37720|38440|39780|42080|44570|47160|48330|48420|47060|49080|50870|52940|54120|56330|57820|58530|60740|63570|65910|64740|71780|78470|81870|85270|89490
gni_per_head_ppp|latest|EA21|24638.5|25768|26730.1|27241.4|28466.9|29546.4|32036.5|33814.7|34949.1|34351.7|35370.3|37093.8|37489.6|38798.6|39847.9|40725.4|43388|45464.6|47668.8|51129.7|49366.9|54173.7|60743.5|63853.6|65934.9|67275.5
gni_per_head_ppp|latest|GBR|26710|28170|29500|30760|32420|33170|34730|35360|36460|34990|36660|37540|38160|39410|40810|41850|43340|45940|46990|50440|47690|51840|60300|59770|62220|64210
gni_per_head_ppp|latest|CHN|2930|3210|3550|3980|4490|5110|5940|6950|7760|8430|9370|10360|11390|12130|12960|13400|14090|15000|16230|17550|18120|20700|22840|25020|26950|29160
gni_per_head_ppp|latest|IND|2010|2120|2200|2370|2590|2830|3100|3390|3510|3750|4040|4290|4620|4810|4980|5210|5570|5900|6450|6880|6670|7720|8810|9710|10580|11600
gni_per_head_ppp|latest|JPN|28090|28790|29470|30220|31730|33180|34870|36430|36590|34690|36600|37540|39010|41210|41740|43330|42880|43880|44700|45420|45120|48120|52160|55760|57450|58920
gni_per_head_ppp|archive|USA|36800|37710|38430|39760|42070|44550|47140|48300|48400|47030|49050|50870|53130|54380|56670|58180|58870|61160|64060|66290|64770|71130|77950|||
gni_per_head_ppp|archive|GBR|26600|28070|29430|30660|32320|33070|34600|35200|36260|34730|36500|37380|37990|39250|40540|41570|43050|45550|46450|49860|46980|53130|57750|||
gni_per_head_ppp|archive|CHN|2880|3160|3500|3910|4420|5020|5830|6830|7630|8290|9220|10200|11140|11780|12500|12840|13420|14220|15430|16610|17070|19350|21250|||
gni_per_head_ppp|archive|IND|2070|2180|2260|2440|2660|2920|3200|3500|3610|3870|4170|4430|4770|4950|5130|5350|5710|6050|6520|6830|6430|7220|8230|||
gni_per_head_ppp|archive|JPN|27680|28380|29040|29870|31430|32880|34530|36090|36220|34390|36280|37270|38640|40760|41030|42510|42010|42980|43750|44350|43920|46440|49820|||
[population: Population, total; people]
population|latest|USA|282162000|284969000|287625000|290108000|292805000|295517000|298380000|301231000|304094000|306772000|309378000|311839000|314339000|316726000|319258000|321815000|324353000|326609000|328530000|330226000|331578000|332100000|333996000|336755000|340004000|341785000
population|latest|EA21|333960000|334870000|336307000|338062000|339857000|341557000|343101000|344828000|346471000|347581000|348398000|347716000|348407000|348800000|349302000|350165000|351027000|351614000|352304000|353113000|353537000|353715000|354666000|356209000|357603000|358664000
population|latest|GBR|58892500|59119700|59370500|59647600|59987900|60401200|60846800|61322500|61807000|62276300|62766400|63258800|63711000|64138000|64619000|65087000|65606000|65964000|66287000|66628000|66740000|66978000|67636000|68526000|69281000|69487000
population|latest|CHN|1262640000|1271850000|1280400000|1288400000|1296080000|1303720000|1311020000|1317880000|1324660000|1331260000|1337700000|1345040000|1354190000|1363240000|1371860000|1379860000|1387790000|1396220000|1402760000|1407740000|1411100000|1412360000|1412180000|1410710000|1408980000|1406580000
population|latest|IND|1057920000|1077900000|1097600000|1116800000|1135990000|1154680000|1172880000|1190680000|1207930000|1225520000|1243480000|1261220000|1278670000|1295830000|1312280000|1328020000|1343940000|1359660000|1374660000|1389030000|1402620000|1414200000|1425420000|1438070000|1450940000|1463870000
population|latest|JPN|126843000|127149000|127445000|127718000|127761000|127773000|127854000|128001000|128063000|128047000|128070000|127833000|127629000|127445000|127276000|127141000|127076000|126972000|126811000|126633000|126261000|125682000|125125000|124517000|123975000|123367000
population|archive|USA|282162000|284969000|287625000|290108000|292805000|295517000|298380000|301231000|304094000|306772000|309327000|311583000|313878000|316060000|318386000|320739000|323072000|325122000|326838000|328330000|331512000|332032000|333288000|||
population|archive|GBR|58892500|59119700|59370500|59647600|59987900|60401200|60846800|61322500|61807000|62276300|62766400|63258800|63700200|64128300|64602300|65116200|65611600|66058900|66460300|66836300|67081200|67026300|66971400|||
population|archive|CHN|1262640000|1271850000|1280400000|1288400000|1296080000|1303720000|1311020000|1317880000|1324660000|1331260000|1337700000|1345040000|1354190000|1363240000|1371860000|1379860000|1387790000|1396220000|1402760000|1407740000|1411100000|1412360000|1412180000|||
population|archive|IND|1059630000|1078970000|1098310000|1117420000|1136260000|1154640000|1172370000|1189690000|1206730000|1223640000|1240610000|1257620000|1274490000|1291130000|1307250000|1322870000|1338640000|1354200000|1369000000|1383110000|1396390000|1407560000|1417170000|||
population|archive|JPN|126843000|127149000|127445000|127718000|127761000|127773000|127854000|128001000|128063000|128047000|128070000|127833000|127629000|127445000|127276000|127141000|127076000|126972000|126811000|126633000|126261000|125682000|125125000|||
[gdp_per_hour: Real GDP per hour worked, at constant 2021 PPPs; constant 2021 international dollars per hour]
gdp_per_hour|latest|USA|59.2795|60.5323|62.3775|64.3465|66.0294|67.2878|67.7871|68.5633|69.4199|71.7287|73.4837|73.3957|73.5931|74.0164|74.3289|74.8184|75.1571|75.9455|76.5703|77.5032|81.1381|82.4573|82.0894|83.5422||
gdp_per_hour|latest|EA21|62.3069|63.2719|63.9122|64.3426|65.1013|65.8469|66.8627|67.5186|67.3161|66.537|68.1677|69.2689|69.657|70.3095|70.8324|71.6964|71.8987|72.9192|73.0197|73.4057|74.783|75.1124|75.4311|75.2111||
gdp_per_hour|latest|GBR|59.9794|60.7951|61.9588|63.6635|64.5043|65.4935|66.4511|67.7751|67.4018|66.1914|67.3201|67.7175|67.3755|67.2883|67.5822|67.9895|68.595|69.8666|70.3711|70.1263|70.692|71.3679|71.9038|71.5347||
gdp_per_hour|latest|CHN|3.03897|3.23549|3.48039|3.78574|4.15304|4.39699|4.97867|5.8774|6.54404|7.10801|7.43529|8.26759|8.89688|9.50155|10.2175|11.0068|11.813|12.7293|13.7024|14.6786|15.7801|16.9504|17.4339|18.3033||
gdp_per_hour|latest|IND|3.18197|3.25168|3.28607|3.446|3.61312|3.87089|4.18403|4.48566|4.56689|4.85465|5.21572|5.40181|5.67463|5.84869|6.24222|6.73745|7.29738|7.68375|8.05051|7.6114|7.26095|7.72734|7.75086|7.99074||
gdp_per_hour|latest|JPN|41.8167|42.6073|43.6173|44.2793|44.908|45.8752|46.1673|47.0104|47.1485|46.1447|47.743|47.8574|48.4196|49.4898|49.6189|50.4245|50.4539|50.7638|50.9465|51.3997|50.7694|52.1759|52.3834|52.5171||
[nni_growth: Growth in real NNI per head from the year before, split into parts; log points]
nni_growth|latest|USA||0.304608|0.611336|1.099|3.28084|2.41979|3.09981|-0.529235|-3.80934|-2.28342|3.13971|1.12437|2.86251|0.736344|2.65771|2.74296|-0.0821806|1.9859|2.44509|1.73765|-3.74541|5.07151|2.56662|0.523858|1.4847|
income gap|latest|USA||0.10|-0.38|-0.67|0.23|-0.33|1.06|-1.70|-1.97|0.31|1.89|0.82|1.40|-0.98|0.62|-0.10|-1.04|0.21|-0.13|-0.51|-1.46|-1.17|0.11|-1.45|-0.18|
deflator mix|latest|USA||0.24|0.24|-0.12|0.20|0.25|0.26|0.14|-1.01|0.89|-0.57|-0.46|-0.00|0.38|0.34|0.74|-0.06|0.04|0.24|0.21|0.22|0.43|0.53|-0.09|-0.13|
real GDP per head|latest|USA||-0.04|0.76|1.90|2.85|2.50|1.78|1.03|-0.83|-3.49|1.81|0.76|1.46|1.34|1.70|2.11|1.02|1.74|2.34|2.04|-2.51|5.81|1.92|2.07|1.79|
output per hour worked|latest|USA||2.09|3.00|3.11|2.58|1.89|0.74|1.14|1.24|3.27|2.42|-0.12|0.27|0.57|0.42|0.66|0.45|1.04|0.82|1.21|4.58|1.61|-0.45|1.75||
hours per worker|latest|USA||-1.11|-1.01|-0.84|-0.05|-0.13|0.12|-0.13|-1.09|-2.47|0.48|0.51|0.12|0.37|0.32|0.64|-0.34|-0.39|0.48|-0.42|-1.05|0.61|0.05|-0.04||
workers per person|latest|USA||-1.02|-1.24|-0.37|0.32|0.75|0.93|0.03|-0.98|-4.29|-1.08|0.37|1.07|0.40|0.95|0.81|0.90|1.08|1.04|1.24|-6.04|3.59|2.32|0.35||
nni_growth|latest|EA21||1.5266|0.447342|0.214827|2.20334|1.01548|2.8226|2.09891|-2.031|-3.67952|1.23803|0.707692|-1.93548|-0.181993|1.72189|2.37597|2.41844|2.20129|1.72222|1.3789|-7.23765|5.9505|1.17289|-0.0963659|1.03088|1.62827
income gap|latest|EA21||-0.40|-0.58|0.01|0.55|-0.15|0.26|-0.41|-1.20|-0.52|0.26|-0.04|-0.20|-0.00|0.02|-0.55|0.47|0.04|0.26|-0.47|-2.21|0.07|-0.65|-0.00|-0.11|-0.33
deflator mix|latest|EA21||0.06|0.53|-0.00|-0.10|-0.09|-0.26|0.04|-0.79|1.71|-0.84|-1.16|-0.59|0.11|0.42|1.08|0.40|-0.26|-0.11|0.46|1.29|-0.29|-1.49|-0.09|0.61|0.86
real GDP per head|latest|EA21||1.87|0.49|0.21|1.75|1.26|2.83|2.47|-0.04|-4.87|1.82|1.91|-1.15|-0.29|1.29|1.85|1.54|2.42|1.57|1.39|-6.32|6.17|3.31|0.00|0.53|1.10
output per hour worked|latest|EA21||1.46|0.89|0.54|1.11|1.06|1.47|0.92|-0.34|-1.09|2.47|1.67|0.61|0.97|0.76|1.20|0.26|1.42|0.12|0.51|2.05|0.38|0.34|-0.41||
hours per worker|latest|EA21||-0.44|-0.76|-0.34|0.32|-0.27|0.05|0.21|-0.15|-1.59|0.21|-0.01|-1.10|-0.65|-0.08|-0.04|0.16|-0.46|0.05|-0.22|-6.77|4.34|1.07|-0.08||
workers per person|latest|EA21||0.85|0.36|0.01|0.32|0.47|1.30|1.35|0.44|-2.20|-0.86|0.25|-0.65|-0.62|0.61|0.69|1.12|1.46|1.40|1.10|-1.60|1.45|1.90|0.49||
nni_growth|latest|GBR||2.75759|3.30558|3.80698|2.23702|3.14693|-0.574792|1.91433|-3.29828|-4.51843|3.77856|-1.14713|-0.903391|0.436928|2.82614|2.37131|1.74215|3.07285|0.242794|3.01561|-8.46176|7.97672|1.4702|-3.31424|1.55653|1.61779
income gap|latest|GBR||-0.08|0.82|0.11|-0.23|0.19|-1.98|-0.71|-1.73|-0.14|1.91|0.16|-1.60|-0.55|0.06|-0.02|-0.12|0.85|-0.75|1.26|-2.04|2.15|0.05|-1.74|0.70|0.37
deflator mix|latest|GBR||0.86|1.22|0.99|0.74|0.89|-0.03|0.51|-0.73|1.07|0.42|-1.37|-0.11|-0.05|0.40|1.00|0.48|-0.21|-0.06|1.02|4.33|-2.01|-2.62|-0.54|0.88|0.17
real GDP per head|latest|GBR||1.98|1.27|2.70|1.73|2.07|1.43|2.11|-0.84|-5.45|1.45|0.07|0.80|1.04|2.36|1.40|1.39|2.43|1.05|0.74|-10.76|7.84|4.04|-1.04|-0.02|1.08
output per hour worked|latest|GBR||1.35|1.90|2.71|1.31|1.52|1.45|1.97|-0.55|-1.81|1.69|0.59|-0.51|-0.13|0.44|0.60|0.89|1.84|0.72|-0.35|0.80|0.95|0.75|-0.51||
hours per worker|latest|GBR||0.18|-1.03|-0.55|-0.16|0.18|-0.34|0.11|-0.32|-1.34|0.30|-0.22|0.85|0.57|0.35|-0.16|-0.12|0.06|-0.33|0.49|-10.43|6.81|2.60|-0.40||
workers per person|latest|GBR||0.45|0.41|0.54|0.58|0.36|0.32|0.03|0.04|-2.30|-0.54|-0.30|0.46|0.60|1.57|0.96|0.62|0.53|0.66|0.60|-1.13|0.08|0.70|-0.12||
nni_growth|latest|CHN||8.75381|10.3216|10.5029|10.4169|11.0434|13.3551|15.444|7.7155|10.7406|9.85699|7.72529|9.61934|5.14335|6.69896|4.45175|5.75637|9.40907|5.5672|3.48232|-2.10913|10.6999|2.90797|4.79138|4.05169|
income gap|latest|CHN||-0.04|0.78|0.00|-1.86|-1.29|-0.61|-0.76|-3.29|1.70|-3.52|-3.89|2.75|-1.57|0.85|-0.53|0.12|0.70|-1.99|-0.65|-2.18|-1.02|-0.16|0.10|0.05|
deflator mix|latest|CHN||1.53|1.38|1.49|3.21|2.08|2.59|3.49|2.29|0.55|3.79|3.12|-0.02|-0.11|-0.72|-1.18|-0.34|2.65|1.48|-1.40|-2.01|3.58|-0.04|-0.69|-0.96|
real GDP per head|latest|CHN||7.27|8.16|9.01|9.06|10.26|11.38|12.71|8.72|8.49|9.58|8.49|6.89|6.82|6.57|6.17|5.98|6.06|6.07|5.54|2.07|8.13|3.10|5.38|4.96|
output per hour worked|latest|CHN||6.27|7.30|8.41|9.26|5.71|12.42|16.60|10.74|8.27|4.50|10.61|7.34|6.58|7.26|7.44|7.07|7.47|7.37|6.88|7.24|7.15|2.81|4.87||
hours per worker|latest|CHN||0.73|0.73|0.59|-0.27|4.50|-1.05|-3.88|-2.00|0.22|5.02|-1.72|0.22|0.75|-0.11|-0.75|-0.33|-0.59|-0.56|-0.53|-4.45|1.63|2.06|-0.49||
workers per person|latest|CHN||0.27|0.14|0.01|0.07|0.04|0.00|-0.00|-0.03|0.00|0.07|-0.40|-0.67|-0.50|-0.59|-0.52|-0.76|-0.82|-0.74|-0.81|-0.71|-0.65|-1.77|1.01||
nni_growth|latest|IND||3.58785|2.90408|6.64652|7.98101|6.86414|5.32898|6.17488|-0.356762|6.58906|6.32939|2.59821|3.66928|3.73421|4.49843|5.82142|5.39779|6.94067|4.45634|1.3012|-8.50678|9.61146|12.6315|5.84699|4.88662|6.24194
income gap|latest|IND||0.31|0.13|0.17|-0.62|-0.38|-0.16|0.03|-1.64|1.88|-0.95|-0.47|0.17|0.09|0.39|0.89|-0.74|1.08|-0.34|0.00|-1.79|-0.85|-0.24|-0.00|0.14|0.04
deflator mix|latest|IND||0.43|0.85|0.64|2.68|1.25|-0.70|0.27|-0.31|-1.42|0.58|-0.62|-0.44|-1.22|-1.78|-1.56|-0.60|0.44|-0.36|-1.46|0.21|2.04|6.33|-0.23|-1.22|-0.20
real GDP per head|latest|IND||2.84|1.92|5.83|5.92|5.99|6.19|5.88|1.60|6.12|6.70|3.69|3.94|4.86|5.89|6.50|6.74|5.41|5.16|2.76|-6.92|8.43|6.54|6.08|5.97|6.41
output per hour worked|latest|IND||2.17|1.05|4.75|4.74|6.89|7.78|6.96|1.79|6.11|7.17|3.51|4.93|3.02|6.51|7.63|7.98|5.16|4.66|-5.61|-4.71|6.23|0.30|3.05||
hours per worker|latest|IND||0.01|0.10|0.15|0.18|0.06|-0.10|0.19|0.86|0.85|0.17|0.58|0.89|0.23|0.80|0.14|-0.11|0.35|0.55|0.44|-3.03|-1.90|-2.02|-1.99||
workers per person|latest|IND||0.67|0.77|0.93|1.01|-0.95|-1.49|-1.28|-1.05|-0.84|-0.64|-0.39|-1.88|1.61|-1.42|-1.27|-1.13|-0.10|-0.06|7.92|0.82|4.10|8.26|5.02||
nni_growth|latest|JPN||0.52589|-0.530543|1.1405|2.26242|1.6418|0.552106|1.14132|-4.76735|-5.72511|5.19395|-0.510004|1.74933|3.02245|0.34373|4.06937|1.28733|1.53312|-0.210015|-0.607684|-6.04424|-0.728582|0.379217|2.16764|1.14067|
income gap|latest|JPN||0.13|-0.44|0.75|0.89|0.29|-0.02|0.19|-2.00|-1.50|1.57|0.57|0.14|0.92|-0.42|0.71|-0.35|0.27|-0.33|-0.35|-2.33|-3.67|1.25|-0.15|0.32|
deflator mix|latest|JPN||0.35|0.05|-0.77|-0.69|-0.47|-0.89|-0.65|-1.55|1.88|-0.41|-1.06|-0.19|-0.02|-0.28|1.47|0.88|-0.43|-0.84|-0.09|0.37|-1.02|-2.63|1.12|0.63|
real GDP per head|latest|JPN||0.04|-0.15|1.16|2.06|1.82|1.47|1.60|-1.22|-6.11|4.04|-0.02|1.80|2.12|1.03|1.89|0.75|1.69|0.96|-0.17|-4.08|3.96|1.77|1.21|0.20|
output per hour worked|latest|JPN||1.87|2.34|1.51|1.41|2.13|0.63|1.81|0.29|-2.15|3.41|0.24|1.17|2.19|0.26|1.61|0.06|0.61|0.36|0.89|-1.23|2.73|0.40|0.25||
hours per worker|latest|JPN||-0.83|-0.68|0.20|0.46|-0.68|0.46|-0.47|-1.11|-2.50|1.10|-0.23|0.68|-1.04|-0.19|-0.42|-0.38|-0.01|-1.19|-2.16|-2.48|0.27|0.07|0.11||
workers per person|latest|JPN||-1.00|-1.81|-0.55|0.19|0.37|0.38|0.26|-0.40|-1.45|-0.47|-0.02|-0.05|0.97|0.96|0.70|1.08|1.09|1.79|1.10|-0.37|0.96|1.30|0.84||
nni_growth|archive|USA||0.304608|0.611336|1.099|3.28084|2.41979|3.09981|-0.529235|-3.80934|-2.28342|3.15623|1.18997|2.92729|0.800043|2.72037|2.80465|-0.0212312|2.04616|2.50509|1.79296|-4.26655|5.01551|2.19142|||
income gap|archive|USA||0.10|-0.38|-0.67|0.23|-0.33|1.06|-1.70|-1.97|0.31|1.89|0.82|1.40|-0.76|0.73|0.06|-0.94|0.31|-0.22|-0.37|-0.71|-0.91|0.11|||
deflator mix|archive|USA||0.24|0.24|-0.12|0.20|0.25|0.26|0.13|-1.02|0.92|-0.58|-0.44|0.01|0.43|0.46|0.81|-0.01|0.15|0.35|0.35|0.22|0.31|0.54|||
real GDP per head|archive|USA||-0.04|0.75|1.90|2.85|2.50|1.78|1.04|-0.82|-3.51|1.84|0.81|1.52|1.13|1.53|1.93|0.93|1.58|2.38|1.81|-3.77|5.62|1.54|||
output per hour worked|archive|USA||||||||||||||||||||||||||
hours per worker|archive|USA||||||||||||||||||||||||||
workers per person|archive|USA||||||||||||||||||||||||||
nni_growth|archive|GBR||2.6861|3.35054|3.80317|2.28111|3.1442|-0.60049|1.85147|-3.27143|-4.57732|3.70236|-1.13871|-0.910993|0.415155|2.8169|2.31686|1.7789|2.87726|0.0613075|2.93308|-8.97049|8.72363|1.77425|||
income gap|archive|GBR||-0.06|0.70|0.17|-0.22|0.17|-1.89|-0.66|-1.65|0.00|1.68|0.15|-1.57|-0.58|0.30|-0.09|-0.07|0.90|-0.56|1.27|-2.05|2.70|-0.04|||
deflator mix|archive|GBR||0.59|1.30|1.00|0.68|0.96|-0.33|0.70|-0.61|0.90|0.59|-1.64|-0.15|-0.11|0.11|1.01|0.70|0.04|-0.17|0.60|4.38|-2.38|-2.52|||
real GDP per head|archive|GBR||2.16|1.35|2.63|1.83|2.02|1.62|1.81|-1.01|-5.48|1.43|0.36|0.81|1.11|2.41|1.40|1.14|1.94|0.79|1.06|-11.30|8.40|4.34|||
output per hour worked|archive|GBR||||||||||||||||||||||||||
hours per worker|archive|GBR||||||||||||||||||||||||||
workers per person|archive|GBR||||||||||||||||||||||||||
nni_growth|archive|CHN||8.75246|10.323|10.5008|10.4112|11.0411|13.3532|15.4395|7.70948|10.7414|9.85398|7.72537|9.61839|5.14206|6.69849|4.45062|5.7473|9.41369|5.56719|3.50106|-2.10371|10.6935|2.82993|||
income gap|archive|CHN||0.10|0.92|0.11|-1.81|-1.38|-0.56|-0.68|-3.22|1.83|-3.51|-4.03|2.82|-1.43|0.94|-0.45|0.12|0.57|-2.01|-0.51|-2.04|-0.98|-0.38|||
deflator mix|archive|CHN||1.37|1.34|1.45|3.18|2.22|2.50|3.33|2.22|0.43|3.74|3.18|-0.09|-0.24|-0.78|-1.32|-0.42|2.73|1.52|-1.41|-2.04|3.65|0.25|||
real GDP per head|archive|CHN||7.28|8.07|8.94|9.04|10.20|11.42|12.78|8.70|8.49|9.62|8.58|6.89|6.81|6.53|6.22|6.05|6.11|6.06|5.43|1.98|8.02|2.96|||
output per hour worked|archive|CHN||||||||||||||||||||||||||
hours per worker|archive|CHN||||||||||||||||||||||||||
workers per person|archive|CHN||||||||||||||||||||||||||
nni_growth|archive|IND||3.64971|2.93902|6.65663|8.01214|6.8911|5.36853|6.2145|-0.340381|6.64388|6.4064|2.65345|3.71115|3.76937|4.51935|5.82648|5.40437|6.94744|4.46611|1.31591|-8.58642|9.66885|7.50482|||
income gap|archive|IND||0.31|0.13|0.17|-0.62|-0.38|-0.16|0.03|-1.64|1.88|-0.95|-0.47|0.17|0.09|0.39|0.89|-0.74|1.08|-0.34|0.00|-1.67|-0.44|0.00|||
deflator mix|archive|IND||0.43|0.85|0.64|2.68|1.25|-0.70|0.27|-0.31|-1.42|0.58|-0.62|-0.44|-1.22|-1.78|-1.56|-0.60|0.44|-0.36|-1.46|0.05|2.24|1.19|||
real GDP per head|archive|IND||2.90|1.96|5.84|5.95|6.02|6.23|5.92|1.62|6.18|6.78|3.75|3.98|4.89|5.91|6.50|6.75|5.42|5.17|2.77|-6.96|7.87|6.31|||
output per hour worked|archive|IND||||||||||||||||||||||||||
hours per worker|archive|IND||||||||||||||||||||||||||
workers per person|archive|IND||||||||||||||||||||||||||
nni_growth|archive|JPN||0.498293|-0.515139|1.15647|2.27325|1.5964|0.515942|1.15114|-4.79859|-5.8238|5.17864|-0.558105|1.74785|3.00866|0.335103|4.08025|1.32875|1.60149|-0.192283|-0.195256|-5.51257|-0.346733|0.0684605|||
income gap|archive|JPN||0.10|-0.39|0.44|0.69|0.22|0.07|0.16|-1.93|-1.65|1.59|0.40|0.38|1.08|0.24|0.91|-0.23|0.31|-0.26|-0.11|-2.18|-2.55|1.23|||
deflator mix|archive|JPN||0.25|0.07|-0.59|-0.55|-0.40|-0.85|-0.37|-1.59|1.68|-0.41|-1.17|-0.16|-0.21|-0.33|1.52|0.76|-0.45|-0.71|0.18|0.61|-0.79|-2.56|||
real GDP per head|archive|JPN||0.14|-0.19|1.31|2.13|1.78|1.30|1.36|-1.28|-5.85|4.00|0.21|1.53|2.13|0.43|1.65|0.80|1.74|0.77|-0.26|-3.94|2.99|1.39|||
output per hour worked|archive|JPN||||||||||||||||||||||||||
hours per worker|archive|JPN||||||||||||||||||||||||||
workers per person|archive|JPN||||||||||||||||||||||||||
[real_gdp_growth: Growth in real GDP (total, not per head) from the year before; log points]
real_gdp_growth|latest|USA||0.951002|1.68615|2.75724|3.77559|3.42425|2.74648|1.98405|0.113523|-2.61027|2.65951|1.5523|2.26331|2.09572|2.4925|2.903|1.8031|2.42791|2.92336|2.55101|-2.10334|5.97021|2.49288|2.89213|2.75489|2.13836
real_gdp_growth|latest|EA21||2.13848|0.921513|0.73188|2.2841|1.75704|3.27605|2.97186|0.431178|-4.55447|2.05057|1.71109|-0.95112|-0.181424|1.4293|2.09468|1.79069|2.58773|1.76576|1.61824|-6.19762|6.2177|3.57957|0.43478|0.91826|1.39423
real_gdp_growth|latest|GBR||2.36288|1.69459|3.16781|2.29938|2.75243|2.16619|2.88878|-0.0494239|-4.69596|2.23537|0.847833|1.5167|1.70387|3.11127|2.11782|2.18253|2.97842|1.53942|1.24847|-10.5893|8.19773|5.02149|0.271282|1.07448|1.37889
real_gdp_growth|latest|CHN||7.9957|8.83409|9.63443|9.6586|10.8437|11.934|13.235|9.22945|8.98965|10.0675|9.04078|7.56437|7.49074|7.19579|6.74869|6.55413|6.66417|6.53926|5.89043|2.31256|8.22285|3.08575|5.27443|4.8393|4.84087
real_gdp_growth|latest|IND||4.71122|3.73341|7.56674|7.62472|7.62518|7.75232|7.38155|3.04002|7.56814|8.15577|5.10858|5.31273|6.19048|7.14852|7.69264|7.93314|6.57445|6.25414|3.79838|-5.95136|9.24843|7.33375|6.96214|6.85861|7.29406
real_gdp_growth|latest|JPN||0.284204|0.0849527|1.37067|2.09094|1.83141|1.53447|1.71361|-1.17348|-6.11942|4.05319|-0.200559|1.63549|1.97759|0.901837|1.78397|0.702513|1.61041|0.830684|-0.308974|-4.37772|3.50215|1.32286|0.7182|-0.240373|1.18605
real_gdp_growth|archive|USA||0.949814|1.68172|2.75783|3.78019|3.42393|2.74479|1.99056|0.122114|-2.63428|2.67282|1.53801|2.25507|1.82512|2.262|2.6704|1.65372|2.21716|2.90284|2.26851|-2.80683|5.77545|1.91714|||
real_gdp_growth|archive|GBR||2.54605|1.77612|3.09808|2.39752|2.70201|2.35825|2.58659|-0.225982|-4.72484|2.214|1.13859|1.50161|1.77645|3.14578|2.19597|1.90284|2.62043|1.39403|1.62828|-10.9367|8.31907|4.25475|||
real_gdp_growth|archive|CHN||8.00649|8.74029|9.56559|9.63426|10.7909|11.9745|13.3051|9.21295|8.98291|10.1074|9.12185|7.56985|7.47934|7.16299|6.80448|6.62442|6.71651|6.53173|5.78018|2.21395|8.11049|2.94528|||
real_gdp_growth|archive|IND||4.71122|3.73341|7.56674|7.62472|7.62518|7.75232|7.38155|3.04002|7.56814|8.15577|5.10858|5.31273|6.19048|7.14852|7.69264|7.93314|6.57445|6.25414|3.79838|-6.00797|8.66389|6.98963|||
real_gdp_growth|archive|JPN||0.38536|0.0419537|1.52346|2.16256|1.78782|1.36302|1.47307|-1.23185|-5.86173|4.01618|0.0238067|1.36539|1.98526|0.295768|1.54857|0.751|1.66145|0.64133|-0.40298|-4.23557|2.52712|0.950208|||
[gdp_per_head_ppp: GDP per head at purchasing power parities; current international dollars]
gdp_per_head_ppp|latest|USA|36330|37133.6|37997.7|39490.3|41724.6|44123.4|46302|48050.2|48570.1|47195|48642.6|50024.9|51708.4|53297.4|55153.4|56849.5|57976.6|60047.7|62875.7|65228|64465.3|71441.2|78008.7|82586.8|86169.7|90026.5
gdp_per_head_ppp|latest|EA21|24695.4|25878.7|26924.5|27399.2|28495.8|29534.9|31979.7|33873.1|35173.8|34334.4|35284.1|36963.2|37313.9|38583.4|39644.1|40770|43249.6|45355.7|47318.6|50791.8|49280|53781|60679.3|63831.3|65966.8|67483.1
gdp_per_head_ppp|latest|GBR|26632.1|28019.9|29167.4|30414.1|32160.4|32831.4|34870|35685.1|36943.5|35281.4|36648.8|37389.1|38515.4|40121.1|41545.6|42772.5|44376.1|46440.8|47636|50493.9|48719.8|51840.4|60266.7|60786.7|62839.5|64606.5
gdp_per_head_ppp|latest|CHN|2963.43|3258.64|3590.78|4006.98|4505.14|5148.21|5946.35|6935.39|7712.88|8448.28|9411.08|10456.8|11420.3|12228.4|12941.6|13463.3|14157.3|15022.4|16298.2|17600.9|18267.5|20843.3|23028.5|25200.1|27139.5|29333.3
gdp_per_head_ppp|latest|IND|2090.86|2199.54|2277.07|2461.48|2681.86|2936.8|3220.63|3508.06|3633.37|3886.58|4206.46|4454.7|4819.64|5014.35|5191.59|5425.04|5800.48|6144.72|6714.97|7150.92|6966.28|8050.02|8941.09|9853.04|10718.6|11747.9
gdp_per_head_ppp|latest|JPN|27694.5|28352|29055.4|29741.9|31136.3|32464|33970.9|35358.8|35643.5|33843.2|35658.2|36483.3|37974.3|39855.4|40272.4|41722.4|41462.5|42346.9|43090.1|43743.5|43560|45999.5|49246|52726.2|54156.3|55421.9
gdp_per_head_ppp|archive|USA|36330|37133.6|37997.8|39490.3|41724.6|44123.4|46302|48050.2|48570|47194.9|48650.6|50066|51784.4|53291.1|55123.8|56762.7|57866.7|59907.8|62823.3|65120.4|63528.6|70219.5|76329.6|||
gdp_per_head_ppp|archive|GBR|26529.9|27915.5|29089.1|30317.5|32055.5|32726.1|34734.8|35523.3|36744.8|35023.3|36487.7|37224.4|38343.1|39954.2|41278.1|42496.9|44082.1|46048.2|47090.5|49911.2|48005.9|52841.6|57460.5|||
gdp_per_head_ppp|archive|CHN|2917.24|3208.23|3532.08|3938.73|4427.13|5056.4|5842.78|6818.92|7581.45|8305.76|9254.78|10292.9|11168.7|11872.5|12480.3|12897.5|13483.4|14243.5|15497.8|16655.4|17209.4|19484.5|21482.6|||
gdp_per_head_ppp|archive|IND|2087.22|2197.11|2275.44|2459.95|2680.9|2936.56|3221.7|3510.39|3636.06|3892.53|4215.58|4467.47|4827.95|5016.93|5187.26|5412.34|5778.27|6112.07|6590.88|6897.77|6517.76|7367.99|8400.38|||
gdp_per_head_ppp|archive|JPN|27287.3|27942.3|28623.6|29392.2|30830.7|32169.9|33634.6|35016|35273.8|33547.3|35335.4|36214.4|37606|39402|39555.4|40898.8|40597|41444.2|42141.9|42678.2|42438.5|44549.3|47118.4|||
[gni: GNI, total; current US dollars]
gni|latest|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21764800000000|21466300000000|23838700000000|26207000000000|27571300000000|28993400000000|30585800000000
gni|latest|EA21|6519870000000|6608050000000|7192580000000|8878700000000|10236600000000|10635800000000|11340300000000|13029000000000|14269700000000|13149900000000|12878200000000|13929000000000|12910500000000|13498000000000|13816700000000|11872700000000|12221600000000|12934800000000|14044200000000|13745900000000|13350300000000|15117700000000|14589200000000|15968200000000|16594300000000|17943600000000
gni|latest|GBR|1676190000000|1665080000000|1811200000000|2084740000000|2449710000000|2577760000000|2708930000000|3076480000000|2906590000000|2409090000000|2497830000000|2686720000000|2694500000000|2747550000000|3030610000000|2881770000000|2643710000000|2670290000000|2858000000000|2872830000000|2666340000000|3194750000000|3182930000000|3363690000000|3659250000000|3977880000000
gni|latest|CHN|1209090000000|1335860000000|1474880000000|1673680000000|1979060000000|2301440000000|2786360000000|3612100000000|4695910000000|5181050000000|6166490000000|7601380000000|8653850000000|9665300000000|10687800000000|11228000000000|11400300000000|12521400000000|14086700000000|14520200000000|14878800000000|18077600000000|18163500000000|18136300000000|18600900000000|19384300000000
gni|latest|IND|463420000000|481232000000|511491000000|603194000000|704173000000|814485000000|932915000000|1211640000000|1191740000000|1333880000000|1657660000000|1807020000000|1806180000000|1833600000000|2015010000000|2079180000000|2268500000000|2622800000000|2673990000000|2808370000000|2638920000000|3129980000000|3203860000000|3451140000000|3712420000000|3906710000000
gni|latest|JPN|5114260000000|4506810000000|4306990000000|4646430000000|5035960000000|4982850000000|4771110000000|4765110000000|5297470000000|5469760000000|5965040000000|6460740000000|6507040000000|5451620000000|5167820000000|4709300000000|5284490000000|5220680000000|5347130000000|5446270000000|5374620000000|5466430000000|4711070000000|4637100000000|4445040000000|4715130000000
gni|archive|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21760800000000|21479600000000|23783000000000|25978300000000|||
gni|archive|GBR|1670130000000|1658730000000|1806400000000|2077930000000|2441460000000|2569580000000|2697810000000|3062290000000|2890750000000|2392570000000|2486580000000|2674930000000|2681870000000|2735500000000|3009960000000|2864100000000|2626010000000|2651310000000|2832310000000|2848530000000|2640330000000|3158740000000|3104700000000|||
gni|archive|CHN|1196670000000|1320230000000|1455610000000|1650060000000|1950220000000|2269850000000|2746980000000|3558370000000|4622900000000|5093160000000|6061120000000|7481170000000|8512370000000|9492640000000|10488900000000|11008800000000|11177600000000|12294400000000|13833900000000|14240000000000|14570100000000|17696300000000|17770900000000|||
gni|archive|IND|463419000000|481233000000|511490000000|603193000000|704169000000|814483000000|932915000000|1211640000000|1191740000000|1333880000000|1657660000000|1807020000000|1806180000000|1833600000000|2015010000000|2079180000000|2268500000000|2622800000000|2673990000000|2808370000000|2635670000000|3087260000000|3348320000000|||
gni|archive|JPN|5040240000000|4442720000000|4243890000000|4592580000000|4987570000000|4938600000000|4724630000000|4720090000000|5243860000000|5422440000000|5912480000000|6414400000000|6445540000000|5391610000000|5079020000000|4619770000000|5177790000000|5113250000000|5233680000000|5318490000000|5241010000000|5275290000000|4515110000000|||
[average_hours: Average annual hours worked per person engaged; hours a year]
average_hours|latest|USA|1887.58|1866.69|1847.99|1832.54|1831.55|1829.11|1831.26|1828.84|1808.99|1764.89|1773.37|1782.51|1784.7|1791.31|1797.12|1808.72|1802.6|1795.58|1804.19|1796.65|1777.88|1788.7|1789.59|1788.88||
average_hours|latest|EA21|1636.29|1629.04|1616.69|1611.26|1616.46|1612.08|1612.88|1616.2|1613.82|1588.41|1591.73|1591.58|1574.12|1563.93|1562.68|1562.05|1564.63|1557.47|1558.32|1554.82|1453.1|1517.5|1533.82|1532.64||
average_hours|latest|GBR|1567.9|1570.7|1554.57|1546.06|1543.6|1546.39|1541.07|1542.77|1537.81|1517.31|1521.83|1518.52|1531.42|1540.17|1545.64|1543.13|1541.27|1542.26|1537.13|1544.63|1391.63|1489.71|1528.88|1522.8||
average_hours|latest|CHN|2334.04|2351.23|2368.38|2382.44|2376.13|2485.6|2459.6|2366|2319.2|2324.4|2444|2402.4|2407.6|2425.8|2423.2|2405.09|2397.2|2383.04|2369.82|2357.2|2254.58|2291.62|2339.3|2327.79||
average_hours|latest|IND|2445.67|2445.86|2448.33|2451.92|2456.25|2457.62|2455.16|2459.84|2481.02|2502.14|2506.39|2520.99|2543.57|2549.38|2569.75|2573.29|2570.46|2579.52|2593.84|2605.39|2527.62|2480.02|2430.39|2382.58||
average_hours|latest|JPN|1846.72|1831.42|1819|1822.58|1831.02|1818.7|1827.1|1818.5|1798.4|1754|1773.4|1769.3|1781.3|1762.9|1759.6|1752.2|1745.5|1745.3|1724.6|1687.8|1646.4|1650.9|1652.13|1653.9||
[real_nni_per_head_ppp: Real NNI per head, at constant 2021 household-consumption PPPs; constant 2021 international dollars]
real_nni_per_head_ppp|latest|USA|46007.1|46147.4|46430.4|46943.5|48509.2|49697.3|51262|50991.4|49085.5|47977.4|49507.6|50067.4|51521.3|51902.1|53300|54782.2|54737.2|55835.1|57217.1|58220.1|56079.8|58997.3|60531.1|60849|61759.2|
real_nni_per_head_ppp|latest|EA21|34088.4|34612.8|34768|34842.7|35619|35982.5|37012.6|37797.7|37037.8|35699.7|36144.4|36401.1|35703.4|35638.5|36257.4|37129.2|38038.1|38884.7|39560.2|40109.5|37309.1|39596.5|40063.7|40025.1|40439.8|41103.7
real_nni_per_head_ppp|latest|GBR|31196.3|32068.5|33146.3|34432.5|35211.5|36337.2|36128.9|36827.2|35632.3|34058.1|35369.7|34966.2|34651.8|34803.5|35801.2|36660.3|37304.5|38468.6|38562.1|39742.7|36518.2|39550.4|40136.2|38827.8|39436.9|40080.1
real_nni_per_head_ppp|latest|CHN|2527.93|2759.2|3059.21|3397.99|3771.05|4211.37|4813.08|5616.89|6067.42|6755.38|7455.18|8053.94|8867.17|9335.17|9981.95|10436.4|11054.7|12145.4|12840.7|13295.8|13018.3|14488.5|14916|15648.1|16295.1|
real_nni_per_head_ppp|latest|IND|2920.97|3027.67|3116.89|3331.09|3607.84|3864.19|4075.7|4335.3|4319.86|4614.08|4915.57|5044.96|5233.51|5432.63|5682.6|6023.22|6357.28|6814.19|7124.72|7218.03|6629.4|7298.21|8280.84|8779.46|9219.13|9812.93
real_nni_per_head_ppp|latest|JPN|29015|29168|29013.7|29346.5|30018|30514.9|30683.8|31036|29591.2|27944.6|29434.4|29284.7|29801.5|30715.9|30821.7|32101.8|32517.8|33020.1|32950.9|32751.2|30830.3|30606.5|30722.8|31396|31756.2|
real_nni_per_head_ppp|archive|USA|46019.2|46159.6|46442.7|46955.9|48522|49710.4|51275.5|51004.8|49098.4|47990|49528.8|50121.7|51610.6|52025.2|53459.9|54980.5|54968.8|56105.1|57528.4|58569.1|56122.8|59009.5|60316.9|||
real_nni_per_head_ppp|archive|GBR|31732.5|32596.4|33707.1|35013.7|35821.6|36965.8|36744.5|37431.1|36226.4|34605.6|35910.8|35504.2|35182.2|35328.6|36337.9|37189.7|37857.1|38962.2|38986.1|40146.5|36702|40047.6|40764.4|||
real_nni_per_head_ppp|archive|CHN|2489.86|2717.6|3013.13|3346.75|3713.97|4147.52|4740.03|5531.39|5974.7|6652.2|7341.09|7930.7|8731.4|9192.11|9828.94|10276.3|10884.2|11958.6|12643.2|13093.7|12821.1|14268.1|14677.7|||
real_nni_per_head_ppp|archive|IND|2669.24|2768.46|2851.03|3047.27|3301.47|3537|3732.08|3971.36|3957.87|4229.76|4509.6|4630.86|4805.95|4990.56|5221.28|5534.53|5841.87|6262.16|6548.17|6634.91|6088.98|6707.12|7229.85|||
real_nni_per_head_ppp|archive|JPN|28358.8|28500.5|28354.1|28683.9|29343.4|29815.6|29969.8|30316.8|28896.4|27261.6|28710.6|28550.8|29054.2|29941.6|30042.1|31293.3|31711.8|32223.8|32161.9|32099.2|30377.6|30272.4|30293.1|||
[real_nni_per_hour: Real NNI per hour worked, at constant 2021 household-consumption PPPs; constant 2021 international dollars per hour]
real_nni_per_hour|latest|USA|49.5458|50.7668|52.2375|53.4577|55.0926|56.0962|57.2619|57.0198|56.0388|58.6037|60.8392|60.9882|62.0129|61.9947|62.8577|63.6766|63.2653|64.0895|64.6868|65.2799|67.5037|68.0945|68.228|68.3705||
real_nni_per_hour|latest|EA21|47.4797|48.0141|48.4209|48.6841|49.4507|49.8551|50.593|50.8705|49.7018|49.7557|50.7065|50.945|50.8544|51.408|52.0245|52.9295|53.5308|54.1757|54.3222|54.5957|55.2138|55.3019|54.3156|54.0393||
real_nni_per_hour|latest|GBR|42.7021|43.6216|45.3703|47.1365|48.0015|49.2674|48.9951|49.8735|48.3927|47.9696|49.9362|49.6251|48.5384|48.1861|48.6207|49.393|50.0096|51.263|51.2175|52.2166|53.86|54.4485|53.4635|51.991||
real_nni_per_hour|latest|CHN|1.88946|2.04173|2.24418|2.47775|2.75514|2.94006|3.39555|4.11949|4.54103|5.04453|5.2912|5.83842|6.45691|6.78078|7.30143|7.73174|8.27939|9.22555|9.88088|10.3697|10.691|11.7825|12.0955|12.6243||
real_nni_per_hour|latest|IND|3.08742|3.17872|3.24405|3.42973|3.67091|3.96718|4.25143|4.57157|4.56412|4.87441|5.21752|5.3449|5.59974|5.70702|6.00701|6.43974|6.88184|7.35782|7.65521|7.13296|6.69775|7.21297|7.68907|7.90869||
real_nni_per_hour|latest|JPN|30.5376|31.2655|31.8843|32.3629|32.8899|33.5377|33.4426|33.8978|32.8132|32.2374|33.7428|33.6567|34.0365|35.1035|34.9528|36.3029|36.5184|36.6843|36.3889|36.5517|35.4025|34.7161|34.3739|34.7947||
[employment_rate: Employment rate; per cent of total population]
employment_rate|latest|USA|49.1941|48.6963|48.0973|47.9194|48.0742|48.4351|48.8854|48.8985|48.4203|46.3867|45.887|46.0551|46.5522|46.7368|47.1836|47.5651|47.9974|48.5194|49.0262|49.6398|46.728|48.4376|49.5749|49.7512||
employment_rate|latest|EA21|43.8772|44.2523|44.4139|44.4179|44.5597|44.7708|45.3583|45.9733|46.1761|45.1711|44.7825|44.8938|44.6007|44.3272|44.5984|44.9079|45.4155|46.0846|46.7331|47.2508|46.502|47.1832|48.0895|48.3263||
employment_rate|latest|GBR|46.5946|46.8042|46.9952|47.2482|47.5219|47.6949|47.8498|47.8627|47.8809|46.793|46.5425|46.401|46.6172|46.8957|47.6395|48.0981|48.3983|48.657|48.9815|49.2748|48.7212|48.76|49.1027|49.0424||
employment_rate|latest|CHN|57.3216|57.4762|57.5573|57.563|57.6033|57.6283|57.6301|57.6286|57.6118|57.6127|57.6505|57.4206|57.0395|56.7528|56.4181|56.123|55.6988|55.2444|54.8376|54.3941|54.0092|53.6591|52.7161|53.2487||
employment_rate|latest|IND|38.6842|38.9426|39.2432|39.6114|40.0131|39.6334|39.047|38.552|38.1489|37.8313|37.589|37.4409|36.7436|37.3394|36.8127|36.3473|35.9382|35.9026|35.8813|38.8397|39.1592|40.7988|44.3123|46.5925||
employment_rate|latest|JPN|51.4503|50.9394|50.0258|49.7533|49.8456|50.0285|50.2167|50.3479|50.1449|49.4206|49.189|49.1776|49.1536|49.6347|50.1143|50.4667|51.014|51.5738|52.5061|53.0883|52.8942|53.4025|54.0988|54.5571||
[spending_components: GDP by spending component; per cent of GDP]
spending_components|latest|USA|66.0151|66.8479|67.2419|67.5667|67.3801|67.2516|67.1505|67.3376|68.0445|68.3186|68.1791|68.5836|67.9672|67.4631|67.4373|67.2174|67.6783|67.7675|67.4579|67.0267|66.5786|67.942|67.8959|67.7171|67.9091|68.0356
spending_components|latest|EA21|56.1578|55.9641|55.7441|56.0679|55.8146|56.0178|55.542|54.9083|55.2188|56.2548|56.0604|55.7972|56.0226|55.6825|55.1822|54.55|54.3655|54.0733|53.9649|53.5653|51.919|51.1954|52.7863|52.884|52.8112|52.6396
spending_components|latest|GBR|65.7474|65.7865|65.6212|65.106|64.9242|64.2357|63.318|63.2498|63.2299|63.5437|63.5591|63.4935|63.8446|64.1837|63.6854|63.5606|64.0994|63.6418|64.0051|63.2742|58.6623|59.1639|62.1707|62.0931|60.7641|60.4382
spending_components|latest|CHN|46.7513|45.5686|44.9841|42.8053|40.7469|39.813|38.0008|36.6183|35.5422|35.5789|34.6031|35.2495|35.7107|36.1289|36.9862|38.0606|39.1624|38.9548|38.9435|39.352|38.1685|38.374|37.7772|39.5682|39.9705|
spending_components|latest|IND|63.739|64.1469|63.0296|61.5038|58.3515|57.3787|56.1099|55.7605|56.6768|55.9599|54.7249|56.2072|56.461|57.6458|58.1277|59.0073|59.2953|58.7251|59.2883|60.9113|61.0981|60.9504|57.137|56.5032|56.4984|56.671
spending_components|latest|JPN|52.7047|53.4202|54.0328|54.0184|53.9461|54.0914|54.2965|54.1243|55.0244|56.852|56.1495|56.5152|56.9102|57.3798|56.6311|54.8305|53.7762|53.6347|53.74|53.5132|52.9377|52.6438|54.5438|53.5977|53.0696|
spending_components|archive|USA|66.0152|66.8479|67.2419|67.5668|67.3801|67.2516|67.1505|67.3376|68.0445|68.3186|68.1791|68.5836|67.9672|67.6133|67.6581|67.546|68.0758|68.2364|67.8635|67.432|67.4545|68.8094|68.8363|||
spending_components|archive|GBR|66.1425|66.1665|65.8676|65.3497|65.1328|64.5452|63.7123|63.6136|63.7125|64.2861|63.8534|63.9644|64.191|64.731|64.3584|64.0937|64.7427|64.1984|64.6597|63.9208|59.2159|59.9513|61.858|||
spending_components|archive|CHN|46.7324|45.5198|44.913|42.7078|40.6109|39.5869|37.752|36.3695|35.2879|35.3273|34.3263|34.9204|35.3865|35.8331|36.7079|37.773|38.675|38.5427|38.5219|39.2481|38.2003|38.1136|37.011|||
spending_components|archive|IND|63.739|64.1469|63.0296|61.5038|58.3515|57.3787|56.1099|55.7605|56.6768|55.9599|54.7249|56.2072|56.461|57.6458|58.1277|59.0073|59.2953|58.7251|59.2883|60.9113|61.2715|61.1151|60.5518|||
spending_components|archive|JPN|53.6688|54.4221|55.0625|54.8971|54.7303|54.8019|55.029|54.8353|55.7638|57.6141|56.8686|57.2201|57.6791|58.1385|57.6316|55.7708|54.7015|54.6137|54.7747|54.5546|54.0531|53.5366|55.5756|||
[trend_gap: Real GDP per head compared with its 2000 to 2007 trend; per cent above (+) or below (-) the trend]
trend_gap|latest|USA|||||||||-2.34515|-7.13354|-6.88001|-7.6043|-7.67433|-7.86026|-7.71666|-7.19439|-7.67875|-7.49924|-6.75983|-6.297|-10.0185|-6.0911|-5.73092|-5.2311|-4.99004|-4.91862
trend_gap|latest|EA21|||||||||-1.58542|-7.71289|-7.47105|-7.14366|-9.62054|-11.2756|-11.5137|-11.2532|-11.2615|-10.489|-10.475|-10.6229|-17.3885|-13.4882|-11.9547|-13.3118|-14.197|-14.5874
trend_gap|latest|GBR|||||||||-2.6978|-9.5937|-9.99684|-11.6308|-12.5922|-13.3429|-12.9384|-13.3745|-13.8153|-13.3522|-14.0834|-15.0769|-25.1722|-20.5901|-18.868|-21.2141|-22.7121|-23.3405
trend_gap|latest|CHN|||||||||-0.971557|-2.15388|-2.26033|-3.42528|-6.09877|-8.75425|-11.5642|-14.6282|-17.7393|-20.6754|-23.4969|-26.6125|-31.9961|-33.0486|-37.3213|-39.9684|-42.7424|-45.3618
trend_gap|latest|IND|||||||||-3.28277|-2.1318|-0.392017|-1.62677|-2.60602|-2.6852|-1.75815|-0.212893|1.60198|2.08364|2.30615|0.0992654|-11.099|-7.94465|-6.45576|-5.3835|-4.40507|-2.99161
trend_gap|latest|JPN|||||||||-2.33723|-9.16719|-6.50179|-7.57863|-6.97395|-6.05894|-6.16084|-5.45721|-5.82466|-5.30601|-5.4815|-6.71309|-11.4636|-8.9322|-8.36249|-8.30519|-9.17016|-8.6828
trend_gap|archive|USA|||||||||-2.33733|-7.14894|-6.86823|-7.54572|-7.56408|-7.94144|-7.95312|-7.59081|-8.15489|-8.11522|-7.3447|-7.09252|-11.8994|-8.233|-8.23461|||
trend_gap|archive|GBR|||||||||-2.88784|-9.8134|-10.2517|-11.6412|-12.6175|-13.323|-12.8955|-13.3418|-14.0086|-13.9882|-14.954|-15.6765|-26.1186|-21.1696|-19.2392|||
trend_gap|archive|CHN|||||||||-0.971147|-2.14352|-2.19438|-3.26538|-5.92222|-8.57764|-11.4071|-14.4143|-17.4613|-20.3522|-23.178|-26.3753|-31.832|-32.951|-37.3074|||
trend_gap|archive|IND|||||||||-3.30068|-2.13042|-0.348663|-1.56393|-2.53702|-2.61601|-1.70203|-0.185678|1.60092|2.05387|2.25061|0.0247239|-11.2303|-8.62499|-7.39673|||
trend_gap|archive|JPN|||||||||-2.37008|-8.94095|-6.28045|-7.12879|-6.75027|-5.80256|-6.45018|-5.94708|-6.24402|-5.65623|-5.98599|-7.27527|-11.8502|-10.1874|-9.93944|||

# Data quality ratings

Each measure and economy: years, rating, reason.

- gni_per_head_ppp, USA, 2000-2025: Medium. USA ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gni_per_head_ppp, EA21, 2000-2025: Medium. EA21 gni_nni: C-concept (Accuracy: Agree with Real-world): euro area total includes Ireland's multinational profits
- gni_per_head_ppp, GBR, 2000-2025: Medium. GBR ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gni_per_head_ppp, CHN, 2000-2025: Low. CHN ppp: C-measured (Lineage: Segment Documentation): PPPs extrapolated from the 2021 benchmark; wide error margins for China and India
- gni_per_head_ppp, IND, 2000-2025: Low. IND ppp: C-measured (Lineage: Segment Documentation): PPPs extrapolated from the 2021 benchmark; wide error margins for China and India
- gni_per_head_ppp, JPN, 2000-2025: Medium. JPN ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- population, USA, 2000-2025: High. USA population: All criteria met
- population, EA21, 2000-2025: High. EA21 population: All criteria met
- population, GBR, 2000-2025: High. GBR population: All criteria met
- population, CHN, 2000-2025: High. CHN population: All criteria met
- population, IND, 2000-2025: Medium. IND population: C-measured (Lineage: Segment Documentation): projected from the last census, 2011; error a few per cent, does not reverse the ranking
- population, JPN, 2000-2025: High. JPN population: All criteria met
- gdp_per_hour, USA, 2000-2023: Medium. USA ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_hour, EA21, 2000-2023: Medium. EA21 ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_hour, GBR, 2000-2023: Medium. GBR ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_hour, CHN, 2000-2023: Low. CHN ppp: C-measured (Lineage: Segment Documentation): PPPs extrapolated from the 2021 benchmark; wide error margins for China and India
- gdp_per_hour, IND, 2000-2023: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- gdp_per_hour, JPN, 2000-2023: Medium. JPN ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- nni_growth, USA, 2001-2021: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- nni_growth, USA, 2022-2024: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- nni_growth, EA21, 2001-2021: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- nni_growth, EA21, 2022-2025: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- nni_growth, GBR, 2001-2018: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- nni_growth, GBR, 2019-2025: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- nni_growth, CHN, 2001-2021: Medium. CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth
- nni_growth, CHN, 2022-2024: Medium. CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth; also nowcast
- nni_growth, IND, 2001-2018: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- nni_growth, IND, 2019-2019: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series; also break
- nni_growth, IND, 2020-2021: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- nni_growth, IND, 2022-2022: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series; also nowcast; also break
- nni_growth, IND, 2023-2025: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series; also nowcast
- nni_growth, JPN, 2001-2021: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- nni_growth, JPN, 2022-2024: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_gdp_growth, USA, 2001-2025: High. USA real_gdp: All criteria met
- real_gdp_growth, EA21, 2001-2025: High. EA21 real_gdp: All criteria met
- real_gdp_growth, GBR, 2001-2025: High. GBR real_gdp: All criteria met
- real_gdp_growth, CHN, 2001-2025: Medium. CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth
- real_gdp_growth, IND, 2001-2025: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- real_gdp_growth, JPN, 2001-2025: High. JPN real_gdp: All criteria met
- gdp_per_head_ppp, USA, 2000-2025: Medium. USA ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_head_ppp, EA21, 2000-2025: Medium. EA21 ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_head_ppp, GBR, 2000-2025: Medium. GBR ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gdp_per_head_ppp, CHN, 2000-2025: Low. CHN ppp: C-measured (Lineage: Segment Documentation): PPPs extrapolated from the 2021 benchmark; wide error margins for China and India
- gdp_per_head_ppp, IND, 2000-2025: Low. IND ppp: C-measured (Lineage: Segment Documentation): PPPs extrapolated from the 2021 benchmark; wide error margins for China and India
- gdp_per_head_ppp, JPN, 2000-2025: Medium. JPN ppp: C-measured (Lineage: Segment Documentation): 2022 onwards extrapolated from the ICP 2021 benchmark
- gni, USA, 2000-2025: High. USA gni_nni: All criteria met
- gni, EA21, 2000-2025: Medium. EA21 gni_nni: C-concept (Accuracy: Agree with Real-world): euro area total includes Ireland's multinational profits
- gni, GBR, 2000-2025: High. GBR gni_nni: All criteria met
- gni, CHN, 2000-2025: High. CHN gni_nni: All criteria met
- gni, IND, 2000-2025: High. IND gni_nni: All criteria met
- gni, JPN, 2000-2025: High. JPN gni_nni: All criteria met
- average_hours, USA, 2000-2023: High. USA hours: All criteria met
- average_hours, EA21, 2000-2023: Medium. EA21 hours: C-measured (Lineage: Segment Documentation): estimated: built from PWT for 21 members; 0.5-1.8% below Eurostat's total hours
- average_hours, GBR, 2000-2023: High. GBR hours: All criteria met
- average_hours, CHN, 2000-2023: Low. CHN hours: C-measured (Lineage: Provenance): PWT hours come from weak underlying data (TED, ILO modelled estimates), not direct observation
- average_hours, IND, 2000-2023: Low. IND hours: C-measured (Lineage: Provenance): PWT hours come from weak underlying data (TED, ILO modelled estimates), not direct observation
- average_hours, JPN, 2000-2023: High. JPN hours: All criteria met
- real_nni_per_head_ppp, USA, 2000-2021: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_head_ppp, USA, 2022-2024: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_head_ppp, EA21, 2000-2021: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_head_ppp, EA21, 2022-2025: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_head_ppp, GBR, 2000-2018: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_head_ppp, GBR, 2019-2025: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_head_ppp, CHN, 2000-2021: Medium. CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth
- real_nni_per_head_ppp, CHN, 2022-2024: Medium. CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth; also nowcast
- real_nni_per_head_ppp, IND, 2000-2021: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- real_nni_per_head_ppp, IND, 2022-2025: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series; also nowcast
- real_nni_per_head_ppp, JPN, 2000-2021: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_head_ppp, JPN, 2022-2024: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_hour, USA, 2000-2021: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_hour, USA, 2022-2023: Medium. USA gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_hour, EA21, 2000-2021: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_hour, EA21, 2022-2023: Medium. EA21 gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_hour, GBR, 2000-2018: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_hour, GBR, 2019-2023: Medium. GBR gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- real_nni_per_hour, CHN, 2000-2021: Low. CHN hours: C-measured (Lineage: Provenance): PWT hours come from weak underlying data (TED, ILO modelled estimates), not direct observation
- real_nni_per_hour, CHN, 2022-2023: Low. CHN hours: C-measured (Lineage: Provenance): PWT hours come from weak underlying data (TED, ILO modelled estimates), not direct observation; also nowcast
- real_nni_per_hour, IND, 2000-2021: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- real_nni_per_hour, IND, 2022-2023: Low. IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series; also nowcast
- real_nni_per_hour, JPN, 2000-2021: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed
- real_nni_per_hour, JPN, 2022-2023: Medium. JPN gni_nni: C-measured (Lineage: Segment Documentation): depreciation and depletion are estimated, not observed; also nowcast
- employment_rate, USA, 2000-2023: Low. proxy, rated at most Low; also USA employment: All criteria met
- employment_rate, EA21, 2000-2023: Low. proxy, rated at most Low; also EA21 employment: All criteria met
- employment_rate, GBR, 2000-2023: Low. proxy, rated at most Low; also GBR employment: All criteria met
- employment_rate, CHN, 2000-2023: Low. proxy, rated at most Low; also CHN employment: C-across (Consistency: Equivalence of Data): large informal employment; definitions differ
- employment_rate, IND, 2000-2023: Low. proxy, rated at most Low; also IND employment: C-time (Consistency: Temporal Consistency): employment source changes in 2019 (ETD to ILO official); productivity growth across 2019 drops by about 9 points from the change alone
- employment_rate, JPN, 2000-2023: Low. proxy, rated at most Low; also JPN employment: All criteria met
- spending_components, USA, 2000-2025: Low. proxy, rated at most Low; also USA real_gdp: All criteria met
- spending_components, EA21, 2000-2025: Low. proxy, rated at most Low; also EA21 real_gdp: All criteria met
- spending_components, GBR, 2000-2025: Low. proxy, rated at most Low; also GBR real_gdp: All criteria met
- spending_components, CHN, 2000-2024: Low. proxy, rated at most Low; also CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth
- spending_components, IND, 2000-2025: Low. proxy, rated at most Low; also IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- spending_components, JPN, 2000-2024: Low. proxy, rated at most Low; also JPN real_gdp: All criteria met
- trend_gap, USA, 2008-2025: Low. proxy, rated at most Low; also USA real_gdp: All criteria met
- trend_gap, EA21, 2008-2025: Low. proxy, rated at most Low; also EA21 real_gdp: All criteria met
- trend_gap, GBR, 2008-2025: Low. proxy, rated at most Low; also GBR real_gdp: All criteria met
- trend_gap, CHN, 2008-2025: Low. proxy, rated at most Low; also CHN real_gdp: C-concept (Accuracy: Agree with Real-world): growth overstated by about 1.8 points a year, 2010-2016 (Chen, Chen, Hsieh and Song, 2019); does not change the sign of growth
- trend_gap, IND, 2008-2025: Low. proxy, rated at most Low; also IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series
- trend_gap, JPN, 2008-2025: Low. proxy, rated at most Low; also JPN real_gdp: All criteria met

# Data

Values are separated by "|". An empty value means not available. Years run from 2000 to 2025.
The euro area figures are built from the 21 members.

## World Bank World Development Indicators (WDI), edition of 8 October 2026

series|economy|2000|2001|2002|2003|2004|2005|2006|2007|2008|2009|2010|2011|2012|2013|2014|2015|2016|2017|2018|2019|2020|2021|2022|2023|2024|2025
[NE.CON.PRVT.CN: Households and NPISHs Final consumption expenditure (current LCU)]
NE.CON.PRVT.CN|USA|6767180000000|7073800000000|7348940000000|7740750000000|8231960000000|8769070000000|9277240000000|9746590000000|10050100000000|9891220000000|10260300000000|10698900000000|11047400000000|11388200000000|11874400000000|12297400000000|12726800000000|13290600000000|13934400000000|14437500000000|14231400000000|16119700000000|17690000000000|18833200000000|19896000000000|20934400000000
NE.CON.PRVT.CN|EA21|3975180000000|4150670000000|4277200000000|4431700000000|4602150000000|4791680000000|5008710000000|5226480000000|5388090000000|5297890000000|5427760000000|5558410000000|5598490000000|5623590000000|5706910000000|5841210000000|5980850000000|6175310000000|6369060000000|6535290000000|6062940000000|6496690000000|7307940000000|7804620000000|8100160000000|8390000000000
NE.CON.PRVT.CN|GBR|726350000000|756901000000|783941000000|821965000000|861637000000|901387000000|935890000000|981465000000|1013080000000|990903000000|1027010000000|1060310000000|1099220000000|1148290000000|1194140000000|1225460000000|1285040000000|1334710000000|1389910000000|1425540000000|1246410000000|1374170000000|1604590000000|1708900000000|1756960000000|1837240000000
NE.CON.PRVT.CN|CHN|4736310000000|5110850000000|5547080000000|5966090000000|6691790000000|7560780000000|8458150000000|10040000000000|11527000000000|12613500000000|14507400000000|17473500000000|19552000000000|21809600000000|24254900000000|26738000000000|29810100000000|33009600000000|36451500000000|39583100000000|39499300000000|45044200000000|46618100000000|51212100000000|53882800000000|
NE.CON.PRVT.CN|IND|13639400000000|14851600000000|15710900000000|17175100000000|18592700000000|20840700000000|23872700000000|27315200000000|31252500000000|35626300000000|41779500000000|49104500000000|56144800000000|64756500000000|72473400000000|81264100000000|91265300000000|100362000000000|112053000000000|122454000000000|121305000000000|143827000000000|149228000000000|163768000000000|179706000000000|195782000000000
NE.CON.PRVT.CN|JPN|286395000000000|288171000000000|287666000000000|286412000000000|288414000000000|290679000000000|293509000000000|294745000000000|293475000000000|283897000000000|286441000000000|283222000000000|287611000000000|295249000000000|299134000000000|300947000000000|298980000000000|303100000000000|305863000000000|306009000000000|293314000000000|301948000000000|319027000000000|330180000000000|336581000000000|
[NE.CON.PRVT.KD: Households and NPISHs Final consumption expenditure (constant 2015 US$)]
NE.CON.PRVT.KD|USA|8919300000000|9140170000000|9372600000000|9669170000000|10033700000000|10389000000000|10690000000000|10949900000000|10966300000000|10823200000000|11029400000000|11217100000000|11370500000000|11568800000000|11896200000000|12297400000000|12599300000000|12931700000000|13286100000000|13571400000000|13229600000000|14392900000000|14825300000000|15205700000000|15654000000000|
NE.CON.PRVT.KD|EA21|5522590000000|5625720000000|5685530000000|5760440000000|5860760000000|5980840000000|6111330000000|6226520000000|6239390000000|6178360000000|6231930000000|6236950000000|6166360000000|6124760000000|6183060000000|6309570000000|6427520000000|6543320000000|6639370000000|6728710000000|6209340000000|6496690000000|6840120000000|6876260000000|6972880000000|7108400000000
NE.CON.PRVT.KD|GBR|1435660000000|1483620000000|1523630000000|1575880000000|1619960000000|1662290000000|1673960000000|1730030000000|1716030000000|1663170000000|1708290000000|1697590000000|1731130000000|1769300000000|1818340000000|1872230000000|1938980000000|1979130000000|2020050000000|2042890000000|1779160000000|1908900000000|2054660000000|2046550000000|2042300000000|2063010000000
NE.CON.PRVT.KD|CHN|1044140000000|1119400000000|1223900000000|1301660000000|1409230000000|1566860000000|1729330000000|1969740000000|2145250000000|2362480000000|2639250000000|3036320000000|3317150000000|3613130000000|3946400000000|4293540000000|4700870000000|5132180000000|5559300000000|5875450000000|5716130000000|6467120000000|6563740000000|7197430000000|7558390000000|
NE.CON.PRVT.KD|IND|517180000000|547967000000|563696000000|597097000000|627974000000|674793000000|708100000000|759660000000|793482000000|833162000000|889154000000|955147000000|1007400000000|1080970000000|1150090000000|1241270000000|1342190000000|1425920000000|1527020000000|1605940000000|1521000000000|1698600000000|1825500000000|1931000000000|2042880000000|2199660000000
NE.CON.PRVT.KD|JPN|2193820000000|2237850000000|2266650000000|2279770000000|2308950000000|2346870000000|2370890000000|2388740000000|2363280000000|2340470000000|2397220000000|2382580000000|2434170000000|2502890000000|2485750000000|2486260000000|2477350000000|2500270000000|2504890000000|2484500000000|2361110000000|2406940000000|2461300000000|2463370000000|2448620000000|
[NY.ADJ.NNTY.CD: Adjusted net national income (current US$)]
NY.ADJ.NNTY.CD|USA|8794140000000|9087320000000|9349460000000|9734670000000|10404900000000|11068400000000|11852100000000|12207600000000|12214100000000|12009900000000|12722100000000|13296400000000|14049400000000|14448700000000|15165800000000|15741200000000|16012800000000|16734700000000|17602900000000|18261800000000|17860100000000|19593000000000||||
NY.ADJ.NNTY.CD|EA21|5492790000000|5557630000000|6034470000000|7435580000000|8576490000000|8885390000000|9479640000000|10881300000000|11832800000000|10777900000000|10559800000000|11403300000000|10538100000000|11009000000000|11278400000000|9698720000000|9988050000000|10586400000000|11467000000000|11184100000000|10683500000000|12030800000000||||
NY.ADJ.NNTY.CD|GBR|1437040000000|1422580000000|1550600000000|1787030000000|2101660000000|2210990000000|2310570000000|2619140000000|2442030000000|2011490000000|2107140000000|2261690000000|2262590000000|2314130000000|2554320000000|2438020000000|2237640000000|2250350000000|2397400000000|||||||
NY.ADJ.NNTY.CD|CHN|1007620000000|1115250000000|1235730000000|1396730000000|1615520000000|1862740000000|2230010000000|2857430000000|3580670000000|4049400000000|4664920000000|5558590000000|6459840000000|7143080000000|7892870000000|8296710000000|8435660000000|9297320000000|10284800000000|10516000000000|10598000000000|12732900000000||||
NY.ADJ.NNTY.CD|IND|410158000000|426419000000|452913000000|535430000000|620965000000|715664000000|818920000000|1060010000000|1027440000000|1171830000000|1449400000000|1569510000000|1576090000000|1602690000000|1767100000000|1839200000000|1991580000000|2326230000000|2363290000000|2479350000000|2297240000000|2697070000000||||
NY.ADJ.NNTY.CD|JPN|3889570000000|3428350000000|3265130000000|3543440000000|3862860000000|3822510000000|3643190000000|3631690000000|3972070000000|4046830000000|4476730000000|4864600000000|4913790000000|4127900000000|3887390000000|3560750000000|3999110000000|3953220000000|4031130000000|4088190000000|3951140000000|3835810000000||||
[NY.ADJ.NNTY.PC.CD: Adjusted net national income per capita (current US$)]
NY.ADJ.NNTY.PC.CD|USA|31166.9|31888.8|32505.7|33555.3|35535.2|37454.5|39721.6|40525.8|40165.6|39149.3|41121.5|42638.6|44694.9|45618.9|47503.3|48913.9|49368.5|51237.8|53580.9|55301|53863.8|58997.3||||
NY.ADJ.NNTY.PC.CD|EA21|16447.5|16596.4|17943.3|21994.7|25235.6|26014.4|27629.3|31555.6|34152.5|31008.4|30309.5|32794.9|30246.5|31562.5|32288.3|27697.6|28453.8|30108.2|32548.6|31672.9|30219|34012.5||||
NY.ADJ.NNTY.PC.CD|GBR|24401|24062.7|26117.4|29959.9|35034.8|36605|37973.6|42711|39510.5|32299.4|33571.2|35753|35513.3|36080.5|39528.9|37457.8|34107.3|34114.9|36167|||||||
NY.ADJ.NNTY.PC.CD|CHN|798.025|876.871|965.114|1084.08|1246.47|1428.79|1700.97|2168.2|2703.1|3041.78|3487.26|4132.67|4770.26|5239.79|5753.41|6012.72|6078.49|6658.94|7331.86|7470.11|7510.44|9015.35||||
NY.ADJ.NNTY.PC.CD|IND|387.701|395.603|412.639|479.431|546.628|619.796|698.214|890.258|850.575|956.186|1165.6|1244.43|1232.6|1236.81|1346.59|1384.91|1481.89|1710.89|1719.18|1784.95|1637.82|1907.13||||
NY.ADJ.NNTY.PC.CD|JPN|30664.4|26963.3|25619.9|27744.3|30235.1|29916.4|28495|28372.4|31016.6|31604.3|34955.3|38054.3|38500.6|32389.6|30543|28006.3|31470.3|31134.5|31788.5|32283.8|31293.4|30520.1||||
[NY.GDP.DEFL.ZS: GDP deflator (base year varies by country)]
NY.GDP.DEFL.ZS|USA|69.0112|70.5651|71.6617|73.0766|75.0416|77.3945|79.7813|81.9427|83.5215|84.0367|85.058|86.8128|88.4294|89.9344|91.5007|92.3499|93.2275|94.897|97.071|98.6731|100|104.563|112|116.144|119.027|122.362
NY.GDP.DEFL.ZS|EA21|70.8357|72.6485|74.4692|76.1542|77.6483|79.1496|80.7539|82.7418|84.4555|85.3107|85.925|86.9084|88.016|89.1121|89.9574|91.2106|92.045|93.1106|94.5406|96.1629|97.9261|100|105.261|111.72|115.049|117.899
NY.GDP.DEFL.ZS|GBR|64.4538|65.5574|66.9266|68.5226|70.3936|72.4097|74.6367|76.1245|78.6402|80.2189|81.2845|83.297|84.5863|86.4109|87.79|88.3775|89.9112|91.2981|93.0901|95.3813|100|100.712|106.431|113.184|117.641|121.986
NY.GDP.DEFL.ZS|CHN|51.7044|52.8426|53.1858|54.5935|58.4049|60.5969|63.0322|68.0199|73.3649|73.3025|78.3845|84.6673|86.7023|88.695|89.6635|89.7842|91.1123|94.8898|98.1795|99.4721|100|104.474|106.495|105.955|105.145|104.176
NY.GDP.DEFL.ZS|IND|30.6105|31.5948|32.7687|34.0362|35.9849|38.0079|41.2009|44.0621|48.1132|51.5005|56.9215|61.8927|66.8035|70.9363|73.2998|74.9707|77.3982|80.4704|83.596|85.607|89.7288|97.2256|100|103.511|106.065|107.097
NY.GDP.DEFL.ZS|JPN|108.632|107.536|106.04|104.168|102.864|101.517|100.563|99.5864|98.6866|98.2275|96.3616|94.8521|94.102|93.9345|95.5629|97.5433|98.1141|98.1353|98.0183|98.7854|100|99.9558|100.591|105.187|108.554|112.269
[NY.GDP.MKTP.CD: GDP (current US$)]
NY.GDP.MKTP.CD|USA|10251000000000|10581900000000|10929100000000|11456400000000|12217200000000|13039200000000|13815600000000|14474200000000|14769900000000|14478100000000|15049000000000|15599700000000|16254000000000|16880700000000|17608100000000|18295000000000|18804900000000|19612100000000|20656500000000|21540000000000|21375300000000|23725600000000|26054600000000|27811500000000|29298000000000|30769700000000
NY.GDP.MKTP.CD|EA21|6537870000000|6642580000000|7255300000000|8940880000000|10256500000000|10641800000000|11322800000000|13045000000000|14351200000000|13135600000000|12835600000000|13866400000000|12839200000000|13413200000000|13739300000000|11880600000000|12177200000000|12901300000000|13937900000000|13658300000000|13338200000000|15009000000000|14578800000000|15957300000000|16601500000000|18010300000000
NY.GDP.MKTP.CD|GBR|1671600000000|1656170000000|1790540000000|2061230000000|2429770000000|2551360000000|2719560000000|3104700000000|2945250000000|2429360000000|2496740000000|2675590000000|2719720000000|2796910000000|3085360000000|2945580000000|2706810000000|2699120000000|2897030000000|2875710000000|2724000000000|3194560000000|3181240000000|3420800000000|3695540000000|4002590000000
NY.GDP.MKTP.CD|CHN|1223750000000|1355040000000|1489820000000|1683900000000|1984200000000|2317550000000|2791500000000|3604060000000|4667350000000|5189580000000|6192560000000|7671760000000|8673660000000|9743120000000|10674500000000|11280800000000|11456000000000|12537600000000|14147800000000|14560200000000|14996400000000|18201700000000|18316800000000|18270400000000|18729700000000|19498000000000
NY.GDP.MKTP.CD|IND|468396000000|485440000000|514939000000|607701000000|709153000000|820384000000|940260000000|1216740000000|1198900000000|1341890000000|1675620000000|1823050000000|1827640000000|1856720000000|2039130000000|2103590000000|2294800000000|2651470000000|2702930000000|2835610000000|2674850000000|3167270000000|3249940000000|3500910000000|3760810000000|3956070000000
NY.GDP.MKTP.CD|JPN|5042380000000|4438790000000|4245950000000|4573410000000|4941490000000|4875650000000|4648060000000|4624670000000|5160200000000|5336770000000|5811580000000|6279420000000|6333800000000|5272300000000|4985760000000|4534440000000|5110360000000|5038230000000|5154290000000|5245760000000|5189200000000|5225930000000|4447980000000|4384850000000|4190010000000|4435160000000
[NY.GDP.MKTP.CN: GDP (current LCU)]
NY.GDP.MKTP.CN|USA|10251000000000|10581900000000|10929100000000|11456400000000|12217200000000|13039200000000|13815600000000|14474200000000|14769900000000|14478100000000|15049000000000|15599700000000|16254000000000|16880700000000|17608100000000|18295000000000|18804900000000|19612100000000|20656500000000|21540000000000|21375300000000|23725600000000|26054600000000|27811500000000|29298000000000|30769700000000
NY.GDP.MKTP.CN|EA21|7078580000000|7416660000000|7672910000000|7904160000000|8245440000000|8553850000000|9017870000000|9518570000000|9757700000000|9417660000000|9682000000000|9961810000000|9993260000000|10099400000000|10341900000000|10708000000000|11001200000000|11420300000000|11802200000000|12200600000000|11677700000000|12690000000000|13844400000000|14758000000000|15338000000000|15938600000000
NY.GDP.MKTP.CN|GBR|1104760000000|1150540000000|1194650000000|1262500000000|1327140000000|1403250000000|1478080000000|1551730000000|1602220000000|1559400000000|1615840000000|1669940000000|1721710000000|1789070000000|1875070000000|1928020000000|2004760000000|2097220000000|2171560000000|2252960000000|2124720000000|2322650000000|2580950000000|2752160000000|2891440000000|3039860000000
NY.GDP.MKTP.CN|CHN|10130900000000|11215700000000|12331200000000|13937700000000|16422800000000|18990800000000|22257800000000|27418000000000|32431800000000|35452200000000|41925300000000|49570800000000|54751100000000|60366000000000|65578300000000|70251200000000|76119300000000|84738300000000|93601000000000|100587000000000|103487000000000|117382000000000|123403000000000|129427000000000|134807000000000|140188000000000
NY.GDP.MKTP.CN|IND|21398900000000|23152400000000|24926100000000|27925300000000|31863300000000|36321200000000|42546300000000|48986600000000|55141500000000|63664100000000|76344700000000|87363300000000|99440100000000|112335000000000|124680000000000|137719000000000|153917000000000|170900000000000|188997000000000|201036000000000|198541000000000|235974000000000|261176000000000|289839000000000|318073000000000|345472000000000
NY.GDP.MKTP.CN|JPN|543395000000000|539442000000000|532391000000000|530212000000000|534634000000000|537385000000000|540566000000000|544571000000000|533355000000000|499362000000000|510140000000000|501142000000000|505377000000000|514553000000000|528216000000000|548867000000000|555971000000000|565119000000000|569154000000000|571838000000000|554074000000000|573569000000000|584901000000000|616033000000000|634226000000000|663757000000000
[NY.GDP.MKTP.KN: GDP (constant LCU)]
NY.GDP.MKTP.KN|USA|14854000000000|14996000000000|15251000000000|15677300000000|16280600000000|16847700000000|17316800000000|17663800000000|17683900000000|17228300000000|17692600000000|17969400000000|18380700000000|18770000000000|19243700000000|19810600000000|20171000000000|20666700000000|21279800000000|21829600000000|21375300000000|22690300000000|23263000000000|23945700000000|24614500000000|25146500000000
NY.GDP.MKTP.KN|EA21|9992960000000|10209000000000|10303500000000|10379200000000|10619000000000|10807200000000|11167100000000|11503900000000|11553700000000|11039300000000|11268000000000|11462400000000|11353900000000|11333300000000|11496500000000|11739800000000|11952000000000|12265300000000|12483800000000|12687400000000|11925000000000|12690000000000|13152500000000|13209800000000|13331600000000|13518800000000
NY.GDP.MKTP.KN|GBR|1714030000000|1755020000000|1785010000000|1842460000000|1885320000000|1937930000000|1980370000000|2038410000000|2037400000000|1943940000000|1987880000000|2004810000000|2035450000000|2070420000000|2135850000000|2181570000000|2229710000000|2297110000000|2332750000000|2362060000000|2124720000000|2306240000000|2425000000000|2431590000000|2457860000000|2491980000000
NY.GDP.MKTP.KN|CHN|19593800000000|21224800000000|23185100000000|25530000000000|28118900000000|31339500000000|35311900000000|40308800000000|44206100000000|48364200000000|53486800000000|58547700000000|63148300000000|68060300000000|73138200000000|78244500000000|83544500000000|89301800000000|95336600000000|101121000000000|103487000000000|112356000000000|115877000000000|122153000000000|128210000000000|134569000000000
NY.GDP.MKTP.KN|IND|69907000000000|73279300000000|76066800000000|82046000000000|88546400000000|95562300000000|103265000000000|111176000000000|114608000000000|123618000000000|134123000000000|141153000000000|148855000000000|158361000000000|170095000000000|183697000000000|198863000000000|212377000000000|226083000000000|234836000000000|221268000000000|242708000000000|261176000000000|280008000000000|299886000000000|322578000000000
NY.GDP.MKTP.KN|JPN|500216000000000|501640000000000|502066000000000|508996000000000|519750000000000|529357000000000|537542000000000|546833000000000|540454000000000|508373000000000|529401000000000|528340000000000|537052000000000|547779000000000|552741000000000|562691000000000|566657000000000|575857000000000|580660000000000|578869000000000|554074000000000|573823000000000|581464000000000|585655000000000|584249000000000|591220000000000
[NY.GDP.MKTP.PP.KD: GDP, PPP (constant 2021 international $)]
NY.GDP.MKTP.PP.KD|USA|15531800000000|15680200000000|15946900000000|16392700000000|17023400000000|17616500000000|18107000000000|18469800000000|18490800000000|18014400000000|18499900000000|18789300000000|19219400000000|19626500000000|20121800000000|20714500000000|21091400000000|21609700000000|22250800000000|22825700000000|22350600000000|23725600000000|24324500000000|25038300000000|25737700000000|26294000000000
NY.GDP.MKTP.PP.KD|EA21|14939200000000|15274100000000|15433500000000|15567500000000|15936600000000|16232300000000|16782800000000|17299200000000|17380300000000|16593600000000|16929000000000|17209800000000|17038500000000|17001100000000|17243400000000|17611200000000|17934000000000|18402700000000|18734300000000|19042900000000|17865000000000|19023200000000|19733100000000|19843100000000|20045100000000|20327900000000
NY.GDP.MKTP.PP.KD|GBR|2580570000000|2642270000000|2687430000000|2773930000000|2838450000000|2917660000000|2981550000000|3068940000000|3067420000000|2926710000000|2992870000000|3018350000000|3064480000000|3117140000000|3215650000000|3284470000000|3356950000000|3458430000000|3512090000000|3556210000000|3198880000000|3472170000000|3650980000000|3660890000000|3700440000000|3751820000000
NY.GDP.MKTP.PP.KD|CHN|5133750000000|5561080000000|6074710000000|6689090000000|7367390000000|8211220000000|9252010000000|10561200000000|11582400000000|12671800000000|14014000000000|15340000000000|16545400000000|17832400000000|19162900000000|20500700000000|21889400000000|23397800000000|24979000000000|26494600000000|27114400000000|29438200000000|30360800000000|32005100000000|33592000000000|35258200000000
NY.GDP.MKTP.PP.KD|IND|3184790000000|3338430000000|3465420000000|3737810000000|4033960000000|4353590000000|4704520000000|5064920000000|5221260000000|5631750000000|6110310000000|6430580000000|6781450000000|7214520000000|7749140000000|8368780000000|9059730000000|9675370000000|10299800000000|10698600000000|10080400000000|11057200000000|11898600000000|12756500000000|13662100000000|14695800000000
NY.GDP.MKTP.PP.KD|JPN|5039700000000|5054040000000|5058340000000|5128150000000|5236500000000|5333290000000|5415760000000|5509360000000|5445090000000|5121870000000|5333740000000|5323050000000|5410820000000|5518890000000|5568890000000|5669130000000|5709100000000|5801780000000|5850170000000|5832130000000|5582320000000|5781290000000|5858270000000|5900500000000|5886330000000|5956560000000
[NY.GDP.PCAP.KN: GDP per capita (constant LCU)]
NY.GDP.PCAP.KN|USA|52643.6|52623.2|53023.8|54039.6|55602|57011|58036.2|58638.8|58152.7|56159.9|57187.6|57623.8|58474.2|59262.5|60276.5|61558.8|62188.3|63276.7|64772.9|66105.1|64465.3|68323.6|69650.6|71107.1|72394.8|73574.1
NY.GDP.PCAP.KN|EA21|29922.6|30486.3|30637.1|30702|31245.4|31641|32547.6|33361.4|33346.7|31760.2|32342.2|32964.9|32588.1|32492.4|32912.7|33526.6|34048.5|34882.8|35434.7|35930.2|33730.5|35876.3|37084.1|37084.3|37280.5|37692.1
NY.GDP.PCAP.KN|GBR|29104.4|29685.8|30065.6|30889.1|31428.3|32084.3|32546.8|33240.8|32963.9|31214.7|31671.1|31692.1|31948.1|32280.8|33053|33517.7|33986.3|34823.8|35191.7|35451.4|31835.8|34432.8|35853.7|35484.2|35476.6|35862.6
NY.GDP.PCAP.KN|CHN|15518.1|16688.1|18107.7|19815.3|21695.4|24038.5|26934.6|30585.9|33371.8|36329.6|39984|43528.8|46631.8|49925.4|53313.2|56704.6|60199.7|63959.9|67963.6|71831.9|73337.7|79551.9|82055.7|86589.7|90995|95670.6
NY.GDP.PCAP.KN|IND|66079.5|67983.5|69302.8|73465|77946.4|82761.1|88044.3|93372.4|94879.6|100870|107861|111917|116413|122208|129619|138323|147970|156199|164465|169065|157753|171621|183227|194711|206685|220360
NY.GDP.PCAP.KN|JPN|3943590|3945290|3939480|3985310|4068150|4142950|4204340|4272100|4220220|3970200|4133690|4133050|4207920|4298160|4342860|4425720|4459200|4535310|4578940|4571230|4388330|4565690|4647070|4703430|4712620|4792380
[NY.GNP.MKTP.CD: GNI (current US$)]
NY.GNP.MKTP.CD|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21764800000000|21466300000000|23838700000000|26207000000000|27571300000000|28993400000000|30585800000000
NY.GNP.MKTP.CD|EA21|6519870000000|6608050000000|7192580000000|8878700000000|10236600000000|10635800000000|11340300000000|13029000000000|14269700000000|13149900000000|12878200000000|13929000000000|12910500000000|13498000000000|13816700000000|11872700000000|12221600000000|12934800000000|14044200000000|13745900000000|13350300000000|15117700000000|14589200000000|15968200000000|16594300000000|17943600000000
NY.GNP.MKTP.CD|GBR|1676190000000|1665080000000|1811200000000|2084740000000|2449710000000|2577760000000|2708930000000|3076480000000|2906590000000|2409090000000|2497830000000|2686720000000|2694500000000|2747550000000|3030610000000|2881770000000|2643710000000|2670290000000|2858000000000|2872830000000|2666340000000|3194750000000|3182930000000|3363690000000|3659250000000|3977880000000
NY.GNP.MKTP.CD|CHN|1209090000000|1335860000000|1474880000000|1673680000000|1979060000000|2301440000000|2786360000000|3612100000000|4695910000000|5181050000000|6166490000000|7601380000000|8653850000000|9665300000000|10687800000000|11228000000000|11400300000000|12521400000000|14086700000000|14520200000000|14878800000000|18077600000000|18163500000000|18136300000000|18600900000000|19384300000000
NY.GNP.MKTP.CD|IND|463420000000|481232000000|511491000000|603194000000|704173000000|814485000000|932915000000|1211640000000|1191740000000|1333880000000|1657660000000|1807020000000|1806180000000|1833600000000|2015010000000|2079180000000|2268500000000|2622800000000|2673990000000|2808370000000|2638920000000|3129980000000|3203860000000|3451140000000|3712420000000|3906710000000
NY.GNP.MKTP.CD|JPN|5114260000000|4506810000000|4306990000000|4646430000000|5035960000000|4982850000000|4771110000000|4765110000000|5297470000000|5469760000000|5965040000000|6460740000000|6507040000000|5451620000000|5167820000000|4709300000000|5284490000000|5220680000000|5347130000000|5446270000000|5374620000000|5466430000000|4711070000000|4637100000000|4445040000000|4715130000000
[NY.GNP.MKTP.CN: GNI (current LCU)]
NY.GNP.MKTP.CN|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21764800000000|21466300000000|23838700000000|26207000000000|27571300000000|28993400000000|30585800000000
NY.GNP.MKTP.CN|EA21|7064030000000|7384630000000|7614510000000|7858690000000|8239940000000|8559820000000|9042420000000|9513860000000|9705610000000|9428260000000|9714240000000|10006900000000|10048700000000|10163300000000|10400400000000|10700900000000|11041300000000|11450000000000|11892300000000|12278900000000|11688400000000|12782000000000|13854400000000|14768100000000|15331300000000|15879800000000
NY.GNP.MKTP.CN|GBR|1107800000000|1156730000000|1208440000000|1276900000000|1338030000000|1417770000000|1472300000000|1537630000000|1581190000000|1546390000000|1616550000000|1676890000000|1705740000000|1757500000000|1841790000000|1886250000000|1958020000000|2074820000000|2142300000000|2250700000000|2079750000000|2322790000000|2582320000000|2706220000000|2863050000000|3021100000000
NY.GNP.MKTP.CN|CHN|10009500000000|11057000000000|12207500000000|13853200000000|16380300000000|18858800000000|22216800000000|27479100000000|32630300000000|35393900000000|41748800000000|49116000000000|54626000000000|59883800000000|65660000000000|69922400000000|75749200000000|84629300000000|93197200000000|100311000000000|102675000000000|116582000000000|122371000000000|128477000000000|133880000000000|139370000000000
NY.GNP.MKTP.CN|IND|21171500000000|22951700000000|24759200000000|27718200000000|31639600000000|36060100000000|42213900000000|48781500000000|54812300000000|63284100000000|75526700000000|86595000000000|98272500000000|110936000000000|123205000000000|136121000000000|152153000000000|169052000000000|186973000000000|199105000000000|195874000000000|233196000000000|257473000000000|285719000000000|313980000000000|341162000000000
NY.GNP.MKTP.CN|JPN|551141000000000|547707000000000|540045000000000|538677000000000|544856000000000|549201000000000|554877000000000|561108000000000|547544000000000|511806000000000|523610000000000|515612000000000|519200000000000|532055000000000|547504000000000|570032000000000|574915000000000|585583000000000|590447000000000|593697000000000|573872000000000|599964000000000|619497000000000|651472000000000|672829000000000|705656000000000
[NY.GNP.PCAP.PP.CD: GNI per capita, PPP (current international $)]
NY.GNP.PCAP.PP.CD|USA|36810|37720|38440|39780|42080|44570|47160|48330|48420|47060|49080|50870|52940|54120|56330|57820|58530|60740|63570|65910|64740|71780|78470|81870|85270|89490
NY.GNP.PCAP.PP.CD|EA21|24638.5|25768|26730.1|27241.4|28466.9|29546.4|32036.5|33814.7|34949.1|34351.7|35370.3|37093.8|37489.6|38798.6|39847.9|40725.4|43388|45464.6|47668.8|51129.7|49366.9|54173.7|60743.5|63853.6|65934.9|67275.5
NY.GNP.PCAP.PP.CD|GBR|26710|28170|29500|30760|32420|33170|34730|35360|36460|34990|36660|37540|38160|39410|40810|41850|43340|45940|46990|50440|47690|51840|60300|59770|62220|64210
NY.GNP.PCAP.PP.CD|CHN|2930|3210|3550|3980|4490|5110|5940|6950|7760|8430|9370|10360|11390|12130|12960|13400|14090|15000|16230|17550|18120|20700|22840|25020|26950|29160
NY.GNP.PCAP.PP.CD|IND|2010|2120|2200|2370|2590|2830|3100|3390|3510|3750|4040|4290|4620|4810|4980|5210|5570|5900|6450|6880|6670|7720|8810|9710|10580|11600
NY.GNP.PCAP.PP.CD|JPN|28090|28790|29470|30220|31730|33180|34870|36430|36590|34690|36600|37540|39010|41210|41740|43330|42880|43880|44700|45420|45120|48120|52160|55760|57450|58920
[PA.NUS.FCRF: Official exchange rate (LCU per US$, period average)]
PA.NUS.FCRF|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1
PA.NUS.FCRF|EA21|1.08271|1.11653|1.05756|0.884048|0.803922|0.8038|0.796433|0.729672|0.679923|0.716958|0.754309|0.718414|0.778338|0.752945|0.752728|0.901296|0.903421|0.885206|0.846773|0.893276|0.875506|0.845494|0.949624|0.92484|0.92389|0.884969
PA.NUS.FCRF|GBR|0.660931|0.694655|0.667223|0.612472|0.54618|0.549998|0.543487|0.499772|0.543966|0.641919|0.647179|0.624141|0.633047|0.639661|0.60773|0.654545|0.740634|0.776977|0.749532|0.783445|0.78|0.727065|0.811302|0.804539|0.782415|0.759474
PA.NUS.FCRF|CHN|8.2785|8.27707|8.27696|8.27704|8.2768|8.19432|7.97344|7.60753|6.94865|6.83142|6.77027|6.46146|6.31233|6.19576|6.14343|6.22749|6.64448|6.75876|6.61596|6.90839|6.90077|6.44898|6.73716|7.084|7.19749|7.18985
PA.NUS.FCRF|IND|44.9416|47.1864|48.6103|46.5833|45.3165|44.1|45.307|41.3485|43.5052|48.4053|45.7258|46.6705|53.4372|58.5978|61.0295|64.1519|67.1953|65.1216|68.3895|70.4203|74.0996|73.918|78.6045|82.5993|83.6693|87.1584
PA.NUS.FCRF|JPN|107.765|121.529|125.388|115.933|108.193|110.218|116.299|117.754|103.359|93.5701|87.7799|79.807|79.7905|97.5957|105.945|121.044|108.793|112.166|110.423|109.01|106.775|109.754|131.498|140.491|151.366|149.658
[PA.NUS.PPP: PPP conversion factor, GDP (LCU per international $)]
PA.NUS.PPP|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1
PA.NUS.PPP|EA21|0.858294|0.855834|0.847378|0.85334|0.851406|0.847937|0.821879|0.814918|0.800684|0.789147|0.787607|0.775076|0.768689|0.750444|0.74683|0.750058|0.724631|0.716108|0.707971|0.680258|0.670272|0.667081|0.6433|0.649065|0.65019|0.658516
PA.NUS.PPP|GBR|0.704372|0.694551|0.689877|0.695928|0.687912|0.707619|0.69664|0.709103|0.701691|0.709725|0.702443|0.706052|0.701634|0.695248|0.698444|0.692551|0.688603|0.684601|0.687714|0.669665|0.653446|0.668934|0.633175|0.660709|0.664153|0.677133
PA.NUS.PPP|CHN|2.70751|2.70617|2.68207|2.69976|2.8126|2.82945|2.85511|2.99976|3.17433|3.15218|3.33025|3.52447|3.54028|3.62119|3.69371|3.78151|3.87429|4.04005|4.09409|4.05961|4.01466|3.98741|3.79465|3.64071|3.52538|3.39769
PA.NUS.PPP|IND|9.67413|9.76533|9.9732|10.1584|10.4587|10.7109|11.2634|11.7278|12.564|13.3661|14.5956|15.5495|16.1357|17.2883|18.3008|19.1154|19.7442|20.4556|20.4746|20.2395|20.3194|20.7279|20.4927|20.4553|20.4522|20.0886
PA.NUS.PPP|JPN|154.687|149.64|143.774|139.582|134.398|129.552|124.459|120.322|116.846|115.232|111.708|107.454|104.274|101.303|103.052|103.469|105.52|105.102|104.159|103.232|100.742|99.2113|94.9221|93.8317|94.4626|97.08
[PA.NUS.PRVT.PP: PPP conversion factor, households and NPISHs Final consumption expenditure (LCU per international $)]
PA.NUS.PRVT.PP|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1
PA.NUS.PRVT.PP|EA21|0.875562|0.872268|0.869684|0.879882|0.877286|0.874237|0.867373|0.866351|0.854685|0.84515|0.836701|0.825309|0.827443|0.813125|0.808842|0.81546|0.790341|0.785637|0.77419|0.747773|0.739058|0.726261|0.693533|0.669886|0.668693|0.687116
PA.NUS.PRVT.PP|GBR|0.777455|0.755941|0.763978|0.760246|0.742888|0.762904|0.749729|0.758813|0.763449|0.782215|0.778333|0.777677|0.787207|0.792885|0.798517|0.805799|0.788601|0.786784|0.7811|0.755514|0.751277|0.735537|0.695483|0.673649|0.682739|0.701529
PA.NUS.PRVT.PP|CHN|3.70503|3.62911|3.5463|3.50669|3.54587|3.49044|3.43713|3.50277|3.57314|3.55978|3.61355|3.69752|3.63801|3.78035|3.85676|3.90779|3.95165|3.96364|4.02001|4.045|4.04152|4.01283|3.78881|3.64756|3.55079|3.45956
PA.NUS.PRVT.PP|IND|9.96022|10.0525|10.3208|10.4758|10.587|10.6744|10.9402|11.3147|11.8061|13.1376|14.4753|15.2829|15.5332|17.1338|18.0977|18.8498|19.4344|20.1501|19.8211|19.5281|19.7747|19.469|19.2339|19.5171|19.8969|19.8389
PA.NUS.PRVT.PP|JPN|176.79|171.006|163.075|155.424|150.773|142.936|137.412|133.52|129.061|125.047|121.032|116.103|112.664|106.59|109.182|108.963|114.929|115.983|114.319|116.058|112.989|109.444|103.678|99.1912|99.3848|103.337
[SP.POP.TOTL: Population, total]
SP.POP.TOTL|USA|282162411|284968955|287625193|290107933|292805298|295516599|298379912|301231207|304093966|306771529|309378227|311839461|314339099|316726282|319257560|321815121|324353340|326608609|328529577|330226227|331578104|332100166|333996304|336755052|340003797|341784857
SP.POP.TOTL|EA21|333959803|334870337|336306839|338061667|339856977|341556724|343100724|344828323|346471036|347581287|348398403|347715695|348406547|348799535|349302135|350164707|351027116|351613647|352303991|353113327|353536838|353715415|354666175|356209318|357603357|358664361
SP.POP.TOTL|GBR|58892514|59119673|59370479|59647577|59987905|60401206|60846820|61322463|61806995|62276270|62766365|63258810|63711000|64138000|64619000|65087000|65606000|65964000|66287000|66628000|66740000|66978000|67636000|68526000|69281000|69487000
SP.POP.TOTL|CHN|1262645000|1271850000|1280400000|1288400000|1296075000|1303720000|1311020000|1317885000|1324655000|1331260000|1337705000|1345035000|1354190000|1363240000|1371860000|1379860000|1387790000|1396215000|1402760000|1407745000|1411100000|1412360000|1412175000|1410710000|1408975000|1406585000
SP.POP.TOTL|IND|1057922733|1077898575|1097600380|1116803006|1135991513|1154676322|1172878890|1190676021|1207930964|1225524753|1243481564|1261224954|1278674502|1295829511|1312277191|1328024498|1343944296|1359657400|1374659064|1389030312|1402617695|1414203896|1425423212|1438069596|1450935791|1463865525
SP.POP.TOTL|JPN|126843000|127149000|127445000|127718000|127761000|127773000|127854000|128001000|128063000|128047000|128070000|127833000|127629000|127445000|127276000|127141000|127076000|126972000|126811000|126633000|126261000|125681593|125124989|124516650|123975371|123366734

## World Bank World Development Indicators (WDI), edition of March 2024 (no euro area figures)

series|economy|2000|2001|2002|2003|2004|2005|2006|2007|2008|2009|2010|2011|2012|2013|2014|2015|2016|2017|2018|2019|2020|2021|2022|2023|2024|2025
NE.CON.PRVT.CN|USA|6767180000000|7073800000000|7348940000000|7740750000000|8231960000000|8769070000000|9277240000000|9746590000000|10050100000000|9891220000000|10260300000000|10698900000000|11047400000000|11388200000000|11874400000000|12297400000000|12726800000000|13290600000000|13934400000000|14417600000000|14206200000000|16043000000000|17511700000000|||
NE.CON.PRVT.CN|GBR|728065000000|758357000000|784772000000|822317000000|861471000000|902825000000|937870000000|982599000000|1015320000000|995664000000|1027120000000|1063470000000|1100050000000|1153090000000|1198680000000|1228320000000|1289440000000|1336920000000|1391670000000|1427940000000|1246070000000|1369340000000|1550270000000|||
NE.CON.PRVT.CN|CHN|4686330000000|5046470000000|5466700000000|5868990000000|6572480000000|7415370000000|8284240000000|9823130000000|11265500000000|12312200000000|14146500000000|17039100000000|19058500000000|21247700000000|23623800000000|26020200000000|28866800000000|32069000000000|35412400000000|38718800000000|38718600000000|43801500000000|44791000000000|||
NE.CON.PRVT.CN|IND|13639400000000|14851600000000|15710900000000|17175100000000|18592700000000|20840700000000|23872700000000|27315200000000|31252500000000|35626300000000|41779500000000|49104500000000|56144800000000|64756500000000|72473400000000|81264100000000|91265300000000|100362000000000|112053000000000|122454000000000|121501000000000|143443000000000|164947000000000|||
NE.CON.PRVT.CN|JPN|287352000000000|289337000000000|288791000000000|287644000000000|289742000000000|291829000000000|294499000000000|295717000000000|294335000000000|285154000000000|287488000000000|284641000000000|288669000000000|295751000000000|298999000000000|300065000000000|297776000000000|302054000000000|304892000000000|304366000000000|291783000000000|295828000000000|311062000000000|||
NE.CON.PRVT.KD|USA|8919300000000|9140170000000|9372600000000|9669170000000|10033700000000|10389000000000|10690000000000|10949900000000|10966300000000|10823200000000|11029400000000|11217100000000|11370500000000|11568800000000|11896200000000|12297400000000|12599300000000|12931700000000|13286100000000|13552100000000|13210300000000|14320600000000|14683200000000|||
NE.CON.PRVT.KD|GBR|1442300000000|1488770000000|1528280000000|1579630000000|1623530000000|1668880000000|1681040000000|1734600000000|1722830000000|1673100000000|1709140000000|1703470000000|1732850000000|1776760000000|1824960000000|1876610000000|1945640000000|1981220000000|2020110000000|2042060000000|1771770000000|1903570000000|1998480000000|||
NE.CON.PRVT.KD|CHN|1033410000000|1105600000000|1206510000000|1280810000000|1384390000000|1537010000000|1694050000000|1927420000000|2096710000000|2306200000000|2573690000000|2960950000000|3233520000000|3520100000000|3843760000000|4178290000000|4551700000000|4985710000000|5400590000000|5747980000000|5604250000000|6289530000000|6305820000000|||
NE.CON.PRVT.KD|IND|517180000000|547967000000|563696000000|597097000000|627974000000|674793000000|708100000000|759660000000|793482000000|833162000000|889154000000|955147000000|1007400000000|1080970000000|1150090000000|1241270000000|1342190000000|1425920000000|1527020000000|1605940000000|1521970000000|1692950000000|1820390000000|||
NE.CON.PRVT.KD|JPN|2206960000000|2252210000000|2281240000000|2295700000000|2326040000000|2361640000000|2383570000000|2401570000000|2374360000000|2352630000000|2407460000000|2394830000000|2443410000000|2507090000000|2484360000000|2478970000000|2468400000000|2494370000000|2500130000000|2484540000000|2374090000000|2392680000000|2444230000000|||
NY.ADJ.NNTY.CD|USA|8794140000000|9087320000000|9349460000000|9734670000000|10404900000000|11068400000000|11852100000000|12207600000000|12214100000000|12009900000000|12722100000000|13296400000000|14049400000000|14448700000000|15165800000000|15741200000000|16012800000000|16734700000000|17602900000000|18261800000000|17860100000000|19593000000000||||
NY.ADJ.NNTY.CD|GBR|1437040000000|1422580000000|1550600000000|1787030000000|2101660000000|2210990000000|2310570000000|2619140000000|2442030000000|2011490000000|2107140000000|2261690000000|2262590000000|2314130000000|2554320000000|2438020000000|2237640000000|2250350000000|2397400000000|||||||
NY.ADJ.NNTY.CD|CHN|1007620000000|1115250000000|1235730000000|1396730000000|1615520000000|1862740000000|2230010000000|2857430000000|3580670000000|4049400000000|4664920000000|5558590000000|6459840000000|7143080000000|7892870000000|8296710000000|8435660000000|9297320000000|10284800000000|10516000000000|10598000000000|12732900000000||||
NY.ADJ.NNTY.CD|IND|410158000000|426419000000|452913000000|535430000000|620965000000|715664000000|818920000000|1060010000000|1027440000000|1171830000000|1449400000000|1569510000000|1576090000000|1602690000000|1767100000000|1839200000000|1991580000000|2326230000000|2363290000000|2479350000000|2297240000000|2697070000000||||
NY.ADJ.NNTY.CD|JPN|3889570000000|3428350000000|3265130000000|3543440000000|3862860000000|3822510000000|3643190000000|3631690000000|3972070000000|4046830000000|4476730000000|4864600000000|4913790000000|4127900000000|3887390000000|3560750000000|3999110000000|3953220000000|4031130000000|4088190000000|3951140000000|3835810000000||||
NY.ADJ.NNTY.PC.CD|USA|31166.9|31888.8|32505.7|33555.3|35535.2|37454.5|39721.6|40525.8|40165.6|39149.3|41128.3|42673.7|44760.6|45715.1|47633.3|49078|49564.4|51472.1|53858.1|55620.4|53874.7|59009.5||||
NY.ADJ.NNTY.PC.CD|GBR|24401|24062.7|26117.4|29959.9|35034.8|36605|37973.6|42711|39510.5|32299.4|33571.2|35753|35519.3|36085.9|39539.1|37441|34104.4|34065.9|36072.7|||||||
NY.ADJ.NNTY.PC.CD|CHN|798.025|876.871|965.114|1084.08|1246.47|1428.79|1700.97|2168.2|2703.1|3041.78|3487.26|4132.67|4770.26|5239.79|5753.41|6012.72|6078.49|6658.94|7331.86|7470.11|7510.44|9015.35||||
NY.ADJ.NNTY.PC.CD|IND|387.075|395.209|412.371|479.169|546.497|619.816|698.515|890.995|851.418|957.659|1168.29|1248|1236.65|1241.31|1351.77|1390.31|1487.77|1717.79|1726.28|1792.59|1645.13|1916.13||||
NY.ADJ.NNTY.PC.CD|JPN|30664.4|26963.3|25619.9|27744.3|30235.1|29916.4|28495|28372.4|31016.6|31604.3|34955.3|38054.3|38500.6|32389.6|30543|28006.3|31470.3|31134.5|31788.5|32283.8|31293.4|30520.1||||
NY.GDP.DEFL.ZS|USA|74.529|76.2081|77.3959|78.9234|81.042|83.5833|86.1623|88.4909|90.1881|90.7662|91.857|93.7655|95.5195|97.192|99.0094|100|101.002|102.921|105.395|107.286|108.686|113.569|121.565|||
NY.GDP.DEFL.ZS|GBR|73.3726|74.4771|76.0581|77.878|79.9185|82.2643|84.5569|86.4616|89.4041|91.0948|92.5375|94.5633|96.0185|98.0513|99.3433|100|101.965|103.858|105.854|108.094|113.589|113.452|119.298|||
NY.GDP.DEFL.ZS|CHN|58.1306|59.3205|59.6777|61.2312|65.488|68.0445|70.7163|76.1966|82.1364|81.9642|87.6045|94.6792|96.8864|98.9824|100.003|100|101.407|105.7|109.399|110.806|111.352|116.421|119.04|||
NY.GDP.DEFL.ZS|IND|49.4573|51.0476|52.9444|54.9922|58.1407|61.4093|66.5683|71.1911|77.7364|83.2093|91.9679|100|107.934|114.612|118.43|121.13|125.052|130.016|135.066|138.315|144.88|157.251|170.186|||
NY.GDP.DEFL.ZS|JPN|110.951|109.747|108.22|106.481|105.283|104.026|103.129|102.402|101.468|100.89|98.9929|97.3872|96.6508|96.3083|97.9324|100|100.42|100.345|100.345|100.982|101.933|101.739|102.079|||
NY.GDP.MKTP.CD|USA|10250900000000|10581900000000|10929100000000|11456400000000|12217200000000|13039200000000|13815600000000|14474200000000|14769900000000|14478100000000|15049000000000|15599700000000|16254000000000|16843200000000|17550700000000|18206000000000|18695100000000|19477300000000|20533100000000|21381000000000|21060500000000|23315100000000|25439700000000|||
NY.GDP.MKTP.CD|GBR|1665530000000|1649830000000|1785730000000|2054420000000|2421530000000|2543180000000|2708440000000|3090510000000|2929410000000|2412840000000|2485480000000|2663810000000|2707090000000|2784850000000|3064710000000|2927910000000|2689110000000|2680150000000|2871340000000|2851410000000|2697810000000|3141510000000|3089070000000|||
NY.GDP.MKTP.CD|CHN|1211330000000|1339400000000|1470560000000|1660280000000|1955350000000|2285960000000|2752120000000|3550330000000|4594340000000|5101690000000|6087190000000|7551550000000|8532190000000|9570470000000|10475600000000|11061600000000|11233300000000|12310500000000|13894900000000|14280000000000|14687700000000|17820500000000|17963200000000|||
NY.GDP.MKTP.CD|IND|468395000000|485441000000|514938000000|607699000000|709149000000|820382000000|940260000000|1216740000000|1198900000000|1341890000000|1675620000000|1823050000000|1827640000000|1856720000000|2039130000000|2103590000000|2294800000000|2651470000000|2702930000000|2835610000000|2671600000000|3150310000000|3416650000000|||
NY.GDP.MKTP.CD|JPN|4968360000000|4374710000000|4182850000000|4519560000000|4893120000000|4831470000000|4601660000000|4579750000000|5106680000000|5289490000000|5759070000000|6233150000000|6272360000000|5212330000000|4896990000000|4444930000000|5003680000000|4930840000000|5040880000000|5117990000000|5055590000000|5034620000000|4256410000000|||
NY.GDP.MKTP.CN|USA|10250900000000|10581900000000|10929100000000|11456400000000|12217200000000|13039200000000|13815600000000|14474200000000|14769900000000|14478100000000|15049000000000|15599700000000|16254000000000|16843200000000|17550700000000|18206000000000|18695100000000|19477300000000|20533100000000|21381000000000|21060500000000|23315100000000|25439700000000|||
NY.GDP.MKTP.CN|GBR|1100750000000|1146140000000|1191440000000|1258330000000|1322640000000|1398750000000|1472040000000|1544640000000|1593600000000|1548800000000|1608550000000|1662590000000|1713720000000|1781360000000|1862510000000|1916450000000|1991640000000|2082480000000|2152300000000|2233920000000|2104290000000|2284080000000|2506170000000|||
NY.GDP.MKTP.CN|CHN|10028000000000|11086300000000|12171700000000|13742200000000|16184000000000|18731900000000|21943800000000|27009200000000|31924500000000|34851800000000|41211900000000|48794000000000|53858000000000|59296300000000|64356300000000|68885800000000|74639500000000|83203600000000|91928100000000|98651500000000|101357000000000|114924000000000|121021000000000|||
NY.GDP.MKTP.CN|IND|21398900000000|23152400000000|24926100000000|27925300000000|31863300000000|36321200000000|42546300000000|48986600000000|55141500000000|63664100000000|76344700000000|87363300000000|99440100000000|112335000000000|124680000000000|137719000000000|153917000000000|170900000000000|188997000000000|201036000000000|198299000000000|234710000000000|272407000000000|||
NY.GDP.MKTP.CN|JPN|535418000000000|531654000000000|524479000000000|523969000000000|529401000000000|532516000000000|535170000000000|539282000000000|527824000000000|494938000000000|505531000000000|497449000000000|500475000000000|508701000000000|518811000000000|538032000000000|544365000000000|553073000000000|556630000000000|557911000000000|539808000000000|552571000000000|559710000000000|||
NY.GDP.MKTP.KN|USA|13754300000000|13885600000000|14121100000000|14515900000000|15075100000000|15600200000000|16034400000000|16356700000000|16376700000000|15950900000000|16383000000000|16637000000000|17016400000000|17329800000000|17726300000000|18206000000000|18509600000000|18924600000000|19482000000000|19929000000000|19377400000000|20529500000000|20926800000000|||
NY.GDP.MKTP.KN|GBR|1500220000000|1538910000000|1566490000000|1615780000000|1654980000000|1700310000000|1740880000000|1786500000000|1782470000000|1700210000000|1738270000000|1758180000000|1784780000000|1816770000000|1874830000000|1916450000000|1953270000000|2005130000000|2033280000000|2066650000000|1852550000000|2013260000000|2100770000000|||
NY.GDP.MKTP.KN|CHN|17250800000000|18688800000000|20395800000000|22443100000000|24713000000000|27528900000000|31030800000000|35446800000000|38867600000000|42520700000000|47043100000000|51536200000000|55588800000000|59905900000000|64354400000000|68885800000000|73603600000000|78717000000000|84030300000000|89030500000000|91023600000000|98713700000000|101664000000000|||
NY.GDP.MKTP.KN|IND|43267400000000|45354600000000|47079800000000|50780500000000|54803800000000|59146100000000|63913800000000|68810100000000|70934000000000|76510800000000|83012300000000|87363300000000|92130200000000|98013700000000|105277000000000|113695000000000|123082000000000|131446000000000|139929000000000|145346000000000|136871000000000|149258000000000|160064000000000|||
NY.GDP.MKTP.KN|JPN|482573000000000|484436000000000|484639000000000|492079000000000|502837000000000|511907000000000|518933000000000|526633000000000|520186000000000|490570000000000|510674000000000|510795000000000|517817000000000|528200000000000|529765000000000|538032000000000|542088000000000|551170000000000|554716000000000|552485000000000|529573000000000|543126000000000|548312000000000|||
NY.GDP.MKTP.PP.KD|USA|14156000000000|14291100000000|14533500000000|14939900000000|15515500000000|16055900000000|16502700000000|16834500000000|16855100000000|16416900000000|16861600000000|17122900000000|17513400000000|17836000000000|18244000000000|18737800000000|19050200000000|19477300000000|20051000000000|20511100000000|19943400000000|21129100000000|21538100000000|||
NY.GDP.MKTP.PP.KD|GBR|2275920000000|2334610000000|2376450000000|2451220000000|2510700000000|2579470000000|2641020000000|2710220000000|2704110000000|2579310000000|2637050000000|2667250000000|2707610000000|2756130000000|2844210000000|2907360000000|2963220000000|3041890000000|3084590000000|3135230000000|2810420000000|3054230000000|3186980000000|||
NY.GDP.MKTP.PP.KD|CHN|4358250000000|4721540000000|5152790000000|5670020000000|6243470000000|6954890000000|7839610000000|8955260000000|9819500000000|10742400000000|11885000000000|13020100000000|14043900000000|15134600000000|16258500000000|17403300000000|18595200000000|19887000000000|21229400000000|22492600000000|22996100000000|24939000000000|25684400000000|||
NY.GDP.MKTP.PP.KD|IND|2724480000000|2855900000000|2964540000000|3197570000000|3450910000000|3724340000000|4024550000000|4332860000000|4466600000000|4817760000000|5227160000000|5501130000000|5801290000000|6171770000000|6629110000000|7159190000000|7750270000000|8276930000000|8811120000000|9152230000000|8618560000000|9398560000000|10079000000000|||
NY.GDP.MKTP.PP.KD|JPN|4607330000000|4625120000000|4627060000000|4698090000000|4800800000000|4887400000000|4954470000000|5027990000000|4966440000000|4683690000000|4875620000000|4876780000000|4943820000000|5042950000000|5057890000000|5136820000000|5175550000000|5262260000000|5296110000000|5274810000000|5056060000000|5185460000000|5234970000000|||
NY.GDP.PCAP.KN|USA|48746|48726.6|49095.3|50036.2|51485.2|52789.7|53738.1|54299.6|53854.2|51996.2|52963.5|53394.9|54213.5|54830.8|55675.4|56762.7|57292.5|58207.6|59607.4|60698|58451.6|61829.8|62789.1|||
NY.GDP.PCAP.KN|GBR|25473.9|26030.4|26384.9|27088.7|27588.6|28150.3|28610.9|29132.9|28839.3|27301.1|27694.3|27793.4|28018.4|28330.2|29021|29431.2|29770.2|30353.7|30593.8|30921.1|27616.5|30036.8|31368.1|||
NY.GDP.PCAP.KN|CHN|13662.5|14694.2|15929.2|17419.4|19067.5|21115.6|23669.2|26896.7|29341.7|31940.2|35167.1|38315.9|41049.5|43943.8|46910.3|49922.3|53036.6|56378.9|59903.5|63243.3|64505.4|69892.7|71991.3|||
NY.GDP.PCAP.KN|IND|40832.4|42035|42865.6|45444.6|48231.5|51224.8|54516.5|57838.6|58781.8|62527.2|66912.3|69467.1|72288|75913|80533.2|85945.9|91945.8|97065.6|102212|105087|98018.1|106040|112946|||
NY.GDP.PCAP.KN|JPN|3804490|3809990|3802730|3852860|3935760|4006380|4058790|4114290|4061950|3831170|3987460|3995800|4057210|4144530|4162330|4231780|4265860|4340880|4374350|4362880|4194270|4321450|4382110|||
NY.GNP.MKTP.CD|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21760800000000|21479600000000|23783000000000|25978300000000|||
NY.GNP.MKTP.CD|GBR|1670130000000|1658730000000|1806400000000|2077930000000|2441460000000|2569580000000|2697810000000|3062290000000|2890750000000|2392570000000|2486580000000|2674930000000|2681870000000|2735500000000|3009960000000|2864100000000|2626010000000|2651310000000|2832310000000|2848530000000|2640330000000|3158740000000|3104700000000|||
NY.GNP.MKTP.CD|CHN|1196670000000|1320230000000|1455610000000|1650060000000|1950220000000|2269850000000|2746980000000|3558370000000|4622900000000|5093160000000|6061120000000|7481170000000|8512370000000|9492640000000|10488900000000|11008800000000|11177600000000|12294400000000|13833900000000|14240000000000|14570100000000|17696300000000|17770900000000|||
NY.GNP.MKTP.CD|IND|463419000000|481233000000|511490000000|603193000000|704169000000|814483000000|932915000000|1211640000000|1191740000000|1333880000000|1657660000000|1807020000000|1806180000000|1833600000000|2015010000000|2079180000000|2268500000000|2622800000000|2673990000000|2808370000000|2635670000000|3087260000000|3348320000000|||
NY.GNP.MKTP.CD|JPN|5040240000000|4442720000000|4243890000000|4592580000000|4987570000000|4938600000000|4724630000000|4720090000000|5243860000000|5422440000000|5912480000000|6414400000000|6445540000000|5391610000000|5079020000000|4619770000000|5177790000000|5113250000000|5233680000000|5318490000000|5241010000000|5275290000000|4515110000000|||
NY.GNP.MKTP.CN|USA|10385200000000|10749000000000|11056600000000|11539100000000|12322000000000|13171000000000|14071800000000|14557600000000|14723900000000|14436600000000|15185200000000|15862000000000|16640300000000|17140700000000|17984200000000|18608100000000|18983400000000|19837200000000|20883400000000|21760800000000|21479600000000|23783000000000|25978300000000|||
NY.GNP.MKTP.CN|GBR|1103790000000|1152320000000|1205230000000|1272730000000|1333520000000|1413270000000|1466260000000|1530530000000|1572570000000|1535790000000|1609260000000|1669540000000|1697750000000|1749790000000|1829240000000|1874680000000|1944910000000|2060080000000|2123050000000|2231670000000|2059460000000|2296610000000|2518850000000|||
NY.GNP.MKTP.CN|CHN|9906610000000|10927600000000|12048000000000|13657600000000|16141500000000|18599900000000|21902800000000|27070400000000|32123000000000|34793500000000|41035400000000|48339300000000|53732900000000|58814100000000|64438000000000|68557100000000|74269400000000|83094600000000|91524300000000|98375100000000|100545000000000|114123000000000|119725000000000|||
NY.GNP.MKTP.CN|IND|21171500000000|22951700000000|24759200000000|27718200000000|31639600000000|36060100000000|42213900000000|48781500000000|54812300000000|63284100000000|75526700000000|86595000000000|98272500000000|110936000000000|123205000000000|136121000000000|152153000000000|169052000000000|186973000000000|199105000000000|195632000000000|230013000000000|266959000000000|||
NY.GNP.MKTP.CN|JPN|543164000000000|539919000000000|532133000000000|532434000000000|539621000000000|544324000000000|549471000000000|555807000000000|542003000000000|507378000000000|518996000000000|511914000000000|514292000000000|526197000000000|538096000000000|559196000000000|563307000000000|573534000000000|577919000000000|579767000000000|559606000000000|578986000000000|593729000000000|||
NY.GNP.PCAP.PP.CD|USA|36800|37710|38430|39760|42070|44550|47140|48300|48400|47030|49050|50870|53130|54380|56670|58180|58870|61160|64060|66290|64770|71130|77950|||
NY.GNP.PCAP.PP.CD|GBR|26600|28070|29430|30660|32320|33070|34600|35200|36260|34730|36500|37380|37990|39250|40540|41570|43050|45550|46450|49860|46980|53130|57750|||
NY.GNP.PCAP.PP.CD|CHN|2880|3160|3500|3910|4420|5020|5830|6830|7630|8290|9220|10200|11140|11780|12500|12840|13420|14220|15430|16610|17070|19350|21250|||
NY.GNP.PCAP.PP.CD|IND|2070|2180|2260|2440|2660|2920|3200|3500|3610|3870|4170|4430|4770|4950|5130|5350|5710|6050|6520|6830|6430|7220|8230|||
NY.GNP.PCAP.PP.CD|JPN|27680|28380|29040|29870|31430|32880|34530|36090|36220|34390|36280|37270|38640|40760|41030|42510|42010|42980|43750|44350|43920|46440|49820|||
PA.NUS.FCRF|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|||
PA.NUS.FCRF|GBR|0.660931|0.694655|0.667223|0.612472|0.54618|0.549998|0.543487|0.499772|0.543966|0.641919|0.647179|0.624141|0.633047|0.639661|0.60773|0.654545|0.740634|0.776977|0.749532|0.783445|0.78|0.727065|0.811302|||
PA.NUS.FCRF|CHN|8.2785|8.27707|8.27696|8.27704|8.2768|8.19432|7.97344|7.60753|6.94865|6.83142|6.77027|6.46146|6.31233|6.19576|6.14343|6.22749|6.64448|6.75876|6.61596|6.90839|6.90077|6.44898|6.73716|||
PA.NUS.FCRF|IND|44.9416|47.1864|48.6103|46.5833|45.3165|44.1|45.307|41.3485|43.5052|48.4053|45.7258|46.6705|53.4372|58.5978|61.0295|64.1519|67.1953|65.1216|68.3895|70.4203|74.0996|73.918|78.6045|||
PA.NUS.FCRF|JPN|107.765|121.529|125.388|115.933|108.193|110.218|116.299|117.754|103.359|93.5701|87.7799|79.807|79.7905|97.5957|105.945|121.044|108.793|112.166|110.423|109.01|106.775|109.754|131.498|||
PA.NUS.PPP|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|||
PA.NUS.PPP|GBR|0.704522|0.694477|0.689877|0.69584|0.68782|0.707619|0.696492|0.709077|0.701691|0.710094|0.702364|0.706052|0.701634|0.695248|0.698444|0.692551|0.688603|0.684601|0.687714|0.669665|0.653446|0.644896|0.651256|||
PA.NUS.PPP|CHN|2.72246|2.71698|2.69139|2.708|2.82055|2.84155|2.86473|3.00552|3.17884|3.15197|3.32887|3.52447|3.56097|3.66364|3.75885|3.8707|3.98884|4.18381|4.22858|4.20751|4.17376|4.17614|3.98919|||
PA.NUS.PPP|IND|9.67533|9.76641|9.97386|10.1591|10.46|10.7121|11.2645|11.7297|12.5671|13.3662|14.5977|15.5495|16.1608|17.3423|18.3865|19.235|19.8987|20.6478|20.9462|21.0721|21.788|22.6316|22.8821|||
PA.NUS.PPP|JPN|154.691|149.642|143.774|139.579|134.401|129.552|124.449|120.32|116.846|115.219|111.71|107.454|104.274|101.303|103.052|103.469|105.519|105.102|104.159|103.231|100.742|98.6905|94.9355|||
PA.NUS.PRVT.PP|USA|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|||
PA.NUS.PRVT.PP|GBR|0.777559|0.756051|0.763978|0.759929|0.742625|0.762904|0.749574|0.758761|0.763449|0.783085|0.777825|0.777677|0.787207|0.792885|0.798517|0.805799|0.788601|0.786784|0.7811|0.755514|0.751277|0.724212|0.730631|||
PA.NUS.PRVT.PP|CHN|3.70503|3.62911|3.5463|3.50669|3.54587|3.49044|3.43713|3.50277|3.57314|3.55978|3.61355|3.69752|3.66548|3.83765|3.94479|4.02717|4.10311|4.14664|4.13175|4.17587|4.22478|4.0748|3.84733|||
PA.NUS.PRVT.PP|IND|9.96022|10.0525|10.3208|10.4758|10.587|10.6744|10.9402|11.3147|11.8061|13.1376|14.4753|15.2829|15.4445|16.9386|17.7892|18.4227|18.8855|19.469|19.7534|20.1254|21.1969|21.2847|21.0277|||
PA.NUS.PRVT.PP|JPN|176.79|171.006|163.075|155.424|150.773|142.936|137.412|133.52|129.061|125.047|121.032|116.103|112.664|106.59|109.182|108.963|114.929|115.983|114.319|116.058|112.989|110.652|104.968|||
SP.POP.TOTL|USA|282162411|284968955|287625193|290107933|292805298|295516599|298379912|301231207|304093966|306771529|309327143|311583481|313877662|316059947|318386329|320738994|323071755|325122128|326838199|328329953|331511512|332031554|333287557|||
SP.POP.TOTL|GBR|58892514|59119673|59370479|59647577|59987905|60401206|60846820|61322463|61806995|62276270|62766365|63258810|63700215|64128273|64602298|65116219|65611593|66058859|66460344|66836327|67081234|67026292|66971395|||
SP.POP.TOTL|CHN|1262645000|1271850000|1280400000|1288400000|1296075000|1303720000|1311020000|1317885000|1324655000|1331260000|1337705000|1345035000|1354190000|1363240000|1371860000|1379860000|1387790000|1396215000|1402760000|1407745000|1411100000|1412360000|1412175000|||
SP.POP.TOTL|IND|1059633675|1078970907|1098313039|1117415123|1136264583|1154638713|1172373788|1189691809|1206734806|1223640160|1240613620|1257621191|1274487215|1291132063|1307246509|1322866505|1338636340|1354195680|1369003306|1383112050|1396387127|1407563842|1417173173|||
SP.POP.TOTL|JPN|126843000|127149000|127445000|127718000|127761000|127773000|127854000|128001000|128063000|128047000|128070000|127833000|127629000|127445000|127276000|127141000|127076000|126972000|126811000|126633000|126261000|125681593|125124989|||

## Penn World Table 11.0 (to 2023)

series|economy|2000|2001|2002|2003|2004|2005|2006|2007|2008|2009|2010|2011|2012|2013|2014|2015|2016|2017|2018|2019|2020|2021|2022|2023|2024|2025
[rgdpo: output-side real GDP at chained PPPs]
rgdpo|USA|15497900|15613000|15818800|16252500|16889800|17486300|17986300|18356100|18368200|17837300|18363800|18686700|19180600|19658200|20191400|20761200|21130100|21657400|22326500|22896100|22335300|23681200|24282700|25035000||
rgdpo|EA21|12383500|12724200|12858800|12829900|13113300|13829200|14259300|15138200|15521600|14886700|15233600|15735600|15682900|15491200|15711800|15947900|16440300|17030700|17194400|18250300|17229200|18297600|18924400|18988500||
rgdpo|GBR|2668340|2757070|2735260|2734600|2803330|2949340|2973360|2948170|2978520|2791910|2765050|2801160|2872520|2954260|2970010|3078600|3106610|3261130|3224200|3355950|3179080|3328640|3471950|3481520||
rgdpo|CHN|5913540|6462310|7048320|7759880|8606800|9837370|10557100|11654500|12562200|13577900|15161400|16540400|17665700|18261200|19368900|20237100|21130500|22465800|23953100|25585300|26000900|28653500|29426800|30937800||
rgdpo|IND|2493780|2628760|2772740|3024860|3309790|3773970|4229440|4740290|5023850|5374380|6215800|6772310|7319220|7373480|7724500|8138650|8632600|9123640|9960030|10489500|10056100|11613500|12409000|12868300||
rgdpo|JPN|5425810|5389140|5400710|5479780|5612610|5747210|5809890|5911260|5801060|5478420|5740070|5674080|5668170|5675220|5580820|5744860|5660490|5629770|5557010|5538040|5301860|5380120|5390740|5505350||
[rgdpna: real GDP at constant national prices]
rgdpna|USA|15529900|15678200|15944800|16390600|17021300|17614200|18104700|18467500|18488500|18012100|18497600|18786900|19217000|19624000|20119300|20711900|21088700|21607000|22248000|22822900|22329200|23681200|24276100|24977200||
rgdpna|EA21|14349100|14670600|14822000|14947800|15300900|15584200|16110700|16603800|16678800|15923400|16247500|16522100|16360200|16325300|16561500|16926500|17239000|17690300|18009900|18307900|17188600|18297600|18962500|19050100||
rgdpna|GBR|2481480|2545320|2591030|2672700|2738400|2813230|2880200|2955800|2948450|2812220|2875020|2907750|2951630|3004750|3100750|3169670|3230580|3316400|3363010|3417640|3065730|3328640|3489720|3501580||
rgdpna|CHN|5007390|5424790|5920270|6514550|7173410|7990790|9007300|10289100|11282100|12342500|13655200|14959400|16135700|17388900|18680100|19995400|21364900|22849100|24391400|25842800|26421300|28653500|29499000|31047600||
rgdpna|IND|3345040|3506400|3639780|3925880|4236930|4572640|4941220|5319760|5483970|5915110|6417750|6754130|7122660|7577520|8139030|8789850|9515570|10162200|10818000|11236900|10587600|11613500|12425000|13438000||
rgdpna|JPN|4780290|4798750|4800760|4874460|4981020|5070870|5140460|5216740|5152880|4859510|5058650|5059850|5129410|5232260|5247760|5329660|5369840|5459800|5494930|5472830|5245860|5380120|5431490|5522680||
[emp: persons engaged, millions]
emp_millions|USA|138.807|138.769|138.34|139.018|140.764|143.134|145.864|147.298|147.243|142.301|141.964|143.618|146.332|148.028|150.637|153.072|155.681|158.468|161.066|163.924|154.94|160.861|165.578|167.54||
emp_millions|EA21|146.532|148.188|149.367|150.16|151.439|152.918|155.625|158.529|159.987|157.006|156.021|156.103|155.392|154.613|155.783|157.252|159.421|162.04|164.643|166.849|164.402|166.894|170.557|172.143||
emp_millions|GBR|27.4407|27.6705|27.9013|28.1824|28.5074|28.8083|29.1151|29.3506|29.5937|29.1409|29.213|29.3527|29.7003|30.078|30.7842|31.3056|31.7522|32.0961|32.4683|32.8308|32.5166|32.6585|33.2111|33.6068||
emp_millions|CHN|723.769|731.011|736.964|741.642|746.583|751.312|755.542|759.478|763.157|766.975|771.193|772.328|772.423|773.677|773.977|774.418|772.982|771.33|769.24|765.73|762.124|757.86|744.443|751.185||
emp_millions|IND|409.249|419.762|430.733|442.381|454.545|457.638|457.974|459.029|460.813|463.633|467.412|472.214|469.831|483.854|483.085|482.701|482.989|488.152|493.245|539.496|549.254|576.978|631.638|670.032||
emp_millions|JPN|65.2611|64.769|63.7553|63.5439|63.6832|63.9229|64.204|64.4458|64.2171|63.2816|62.9963|62.8651|62.7343|63.257|63.7834|64.1639|64.8265|65.4843|66.5835|67.2273|66.7848|67.1172|67.6911|67.9327||
[avh: average annual hours worked by persons engaged]
avh_hours|USA|1887.58|1866.69|1847.99|1832.54|1831.55|1829.11|1831.26|1828.84|1808.99|1764.89|1773.37|1782.51|1784.7|1791.31|1797.12|1808.72|1802.6|1795.58|1804.19|1796.65|1777.88|1788.7|1789.59|1788.88||
avh_hours|EA21|1636.29|1629.04|1616.69|1611.26|1616.46|1612.08|1612.88|1616.2|1613.82|1588.41|1591.73|1591.58|1574.12|1563.93|1562.68|1562.05|1564.63|1557.47|1558.32|1554.82|1453.1|1517.5|1533.82|1532.64||
avh_hours|GBR|1567.9|1570.7|1554.57|1546.06|1543.6|1546.39|1541.07|1542.77|1537.81|1517.31|1521.83|1518.52|1531.42|1540.17|1545.64|1543.13|1541.27|1542.26|1537.13|1544.63|1391.63|1489.71|1528.88|1522.8||
avh_hours|CHN|2334.04|2351.23|2368.38|2382.44|2376.13|2485.6|2459.6|2366|2319.2|2324.4|2444|2402.4|2407.6|2425.8|2423.2|2405.09|2397.2|2383.04|2369.82|2357.2|2254.58|2291.62|2339.3|2327.79||
avh_hours|IND|2445.67|2445.86|2448.33|2451.92|2456.25|2457.62|2455.16|2459.84|2481.02|2502.14|2506.39|2520.99|2543.57|2549.38|2569.75|2573.29|2570.46|2579.52|2593.84|2605.39|2527.62|2480.02|2430.39|2382.58||
avh_hours|JPN|1846.72|1831.42|1819|1822.58|1831.02|1818.7|1827.1|1818.5|1798.4|1754|1773.4|1769.3|1781.3|1762.9|1759.6|1752.2|1745.5|1745.3|1724.6|1687.8|1646.4|1650.9|1652.13|1653.9||

# Passages

Quoted from published manuals and papers. Each starts with its id.

[sna08-2.144] (System of National Accounts 2008; 2008 SNA (2009))
2.144 By deducting the consumption of fixed capital from GNI, net national income (NNI) is obtained. The remarks above about the conceptual relevance of the net concept in case of product apply even more strongly to national income.

[sna08-12.26] (System of National Accounts 2008; 2008 SNA (2009))
12.26 The depletion of natural resources covers the reduction in the value of deposits of subsoil assets as a result of the physical removal and using up of the assets.

[qna17-12.1] (IMF, Quarterly National Accounts Manual; 2017 edition)
12.1 Revisions are an essential part of good QNA compilation practice. Revisions are necessary to incorporate improvements in source data, methods, international standards, and classifications that are continuously made available. They provide users with data that are as timely and accurate as possible. Resource constraints, in combination with user needs, cause tension between the timeliness of published data on the one hand and reliability, accuracy, and comprehensiveness on the other hand. To reduce this tension, typically, preliminary data are compiled on a timely basis; later, revised estimates are produced when more and better source data become available. Good management of the process of revisions requires the existence of a well-established and transparent revision policy.

[qna17-12.2] (IMF, Quarterly National Accounts Manual; 2017 edition)
12.2 It is important to emphasize that revisions are conducted for the benefit of users: namely, to provide users with data that are as timely and accurate as possible. Revisions provide the possibility to incorporate new and more accurate information, and thus to improve the accuracy of the estimates, without introducing breaks in the time series. Although repeated revisions may be perceived as reflecting negatively on the trustworthiness of official statistics, delaying the incorporation of new data in the published estimates may increase the magnitude of later revisions (in particular, if these go in the same direction). Furthermore, not passing on known revisions reduces the actual trustworthiness of data even more, because the data do not reflect the best available information, and the public may know this or find this out (for instance, the public may wonder why a revision in the monthly production index is not reflected in the QNA).

[qna17-12.4] (IMF, Quarterly National Accounts Manual; 2017 edition)
12.4 Revisions to past data are not without potential problems and may draw criticism if not properly handled. Revisions to past data are inconvenient to users because they entail revisions to their databases and applications. More important, frequent revisions—particularly to data for the most recent periods—may cause users to feel uncertain about the current economic situation and thus uncertain about what policy actions should be taken. Some of this uncertainty may be unavoidable and merely reveal the fact that the information base for the estimates for the most recent periods is limited and thus that the data should be used with care. Some of the uncertainty, however, may be caused unnecessarily by the way the revisions are carried out or presented. On the other hand, unjustified differences between national accounts estimates and their source data may cause users to doubt the competence of the national accounts compilers with serious—and justified—criticism of the national accounts data as a result.

[qna17-10.48] (IMF, Quarterly National Accounts Manual; 2017 edition)
10.48 Given the provisional status of early estimates, it is necessary to develop a revision policy that fully integrates their dissemination into the broad system of ANA and QNA estimates. Revisions to early estimates are essential to incorporate new and updated source data made available after their release. Early estimates that are never revised may draw criticisms and dubious over the quality of the entire national accounts system. To avoid reputational and credibility risks, revisions to early estimates due to new or updated information should be published at the subsequent publication of the QNA. Revisions to early estimates should also follow a fixed and predetermined calendar, so that users are informed in advance about the timing of possible changes in the GDP estimates.

[qna17-7.2] (IMF, Quarterly National Accounts Manual; 2017 edition)
7.2 Seasonal adjustment is the process of removing seasonal and calendar effects from a time series. This process is performed by means of analytical techniques that break down the series into components with different dynamic features. These components are unobserved and have to be identified from the observed data based on a priori assumptions on their expected behavior. In a broad sense, seasonal adjustment comprises the removal of both within-a-year seasonal movements and the influence of calendar effects (such as the different number of working days or moving holidays). By removing the repeated impact of these effects, seasonally adjusted data highlight the underlying long-term trend and short-run innovations in the series.

[una14-ch2-ppp] (OECD, Understanding National Accounts; Second edition (2014))
Prices of certain goods and services can be very different from one country to another. For example, the price of renting a 100 m2 apartment may be 2000 euros in Amsterdam (the Netherlands), while for the same money one can rent a 300 m2 apartment in Istanbul (Turkey) or Mexico City. One therefore has to go further and eliminate differences in price levels so as to be able to compare solely the volumes produced in each country and not figures that are affected by differences in price levels. The OECD makes this adjustment by using “purchasing power parity”.

[esa10-8.94] (Eurostat, European System of Accounts (ESA 2010); 2013)
8.94 Gross (or net) national income (at market prices) represents total primary income receivable by resident institutional units: compensation of employees, taxes on production and imports less subsidies, property income (receivable less payable), (gross or net) operating surplus and (gross or net) mixed income. Gross national income (at market prices) equals GDP minus primary income payable by resident institutional units to non-resident institutional units plus primary income receivable by resident institutional units from the rest of the world. National income is not a production concept but an income concept, which is more significant if expressed in net terms, i.e. after deduction of the consumption of fixed capital.

[esa10-11.05] (Eurostat, European System of Accounts (ESA 2010); 2013)
11.05 Definition: on a given date, the total population of a country consists of all persons, national or foreign, who are permanently settled in the economic territory of the country, even if they are temporarily absent from it. An annual average of head counts will provide an appropriate basis for estimating national accounts variables or for use as a denominator in comparisons.

[esa10-11.06] (Eurostat, European System of Accounts (ESA 2010); 2013)
11.06 Total population is defined for national accounts according to the concept of residence as described in Chapter 2. A person who is staying, or intends to stay, on the economic territory of the country for a period of one year or more is regarded as permanently settled there. A person is regarded as being temporarily absent if he or she is permanently settled in the country but is staying, or intends to stay, in the rest of the world for a period of less than one year. All individuals who belong to the same household are resident where the household has a centre of predominant economic interest: this is where the household maintains a dwelling, or succession of dwellings, which members of the household treat, and use, as their principal residence. A member of a resident household continues to be a resident even if that individual makes frequent journeys outside the economic territory because their centre of economic interest remains in the economy in which the household is resident.

[bea-ch1-revisions] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
BEA revises the NIPA estimates for two related reasons. First, as noted earlier, the NIPAs serve a multitude of purposes, some of which require frequent and immediately available estimates and others of which require consistent, long-term time series. Second, much of the source data that BEA uses to prepare the estimates are part of statistical programs that provide, over time, more complete or otherwise better coverage—for example, monthly surveys that are superseded by an annual survey that is drawn from a larger sample or that collects more detailed information. To address this implicit tradeoff between estimates that are the most timely possible and estimates that are the most accurate possible, BEA has developed a release cycle for the NIPA estimates. This cycle progresses from current quarterly estimates, which are released soon after the end of the quarter and which are based on limited source data, to comprehensive-update estimates, which are released about every 5 years and which incorporate the most extensive source data available.

[bea-ch2-gnp] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
Gross national product (GNP), which was discussed earlier in this chapter (see the section “Geographic coverage”), is equal to GDP minus net income payments to the rest of the world.

[bea-ch2-ndp-gni] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
Net domestic product (NDP) is a measure of how much of the nation’s output is available for consumption or for adding to the nation’s wealth. It is equal to GDP minus CFC. Gross national income (GNI) measures the costs incurred and the incomes earned in the production of GNP. It is equal to GNP minus the statistical discrepancy. It is also equal to GDI minus net income payments to the rest of the world.

[cso-gnistar-1] (Central Statistics Office Ireland, Modified GNI; Web page, read 12 October 2026)
Modified Gross National Income (GNI) is an indicator designed specifically to measure the size of the Irish economy by excluding Globalisation effects.

[cso-gnistar-2] (Central Statistics Office Ireland, Modified GNI; Web page, read 12 October 2026)
As we saw, Gross Domestic Product (GDP) is a measure of the total economic activity in the country, but a lot of Ireland’s GDP includes profits that are generated here but then go straight out to the owners of companies abroad. Gross National Income differs from GDP by the net amount of incomes sent to or received from abroad, so it excludes the net profits of companies that have been sent abroad.

[cso-gnistar-3] (Central Statistics Office Ireland, Modified GNI; Web page, read 12 October 2026)
GNI, like GDP, is gross of Depreciation on Assets (that is, depreciation has not been deducted). Certain assets with high depreciation are held in Ireland by foreign-owned companies and add very significantly to our GNI. However, these assets are not always involved in production here, and if they are used in production, the profits all flow out to the foreign owner. The cost of depreciation on these assets is also borne by the owner overseas. For this reason, a measure that excluded this depreciation which does not relate to Irish income would be a better measure of the domestic economy.

[cso-gnistar-4] (Central Statistics Office Ireland, Modified GNI; Web page, read 12 October 2026)
Modified GNI subtracts depreciation on two kinds of assets in order to exclude globalisation effects: Intellectual property (IP) and leased aircraft. First, depreciation on Intellectual Property is very high, and, because it is intangible and easily moved, it can cause GNI to jump around just because it has been relocated. Furthermore, while some of the IP is used for activity in Ireland (such as patents needed for manufacturing pharmaceuticals), most of the IP belongs to Foreign-Owned Corporations and it has a disproportionately small effect on the domestic economy.

[cso-gnistar-6] (Central Statistics Office Ireland, Modified GNI; Web page, read 12 October 2026)
Finally, modified GNI excludes the income of Redomiciled PLCs. Gross National Income includes the profits that these companies receive from their subsidiaries abroad, and excludes the dividends that the company pays on to its shareholders. The difference between these two is their net income, and is quite substantial. It remains in the GNI estimate, even though these head offices have little interaction with the Irish economy. For this reason, modified GNI subtracts out the net income of Redomiciled PLCs.

[ppp23-1.13] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
1.13 Before PPPs became available, only exchange rates were used to make international comparisons of GDP. Their use was underpinned by the theory of purchasing power parity in international economics. In its simplest form, the theory suggests that national price levels converted to a common currency using exchange rates should be equal. Arbitrage will ensure that the price of an individual good will be the same in all countries in which it is traded – the law of one price. Hence, when the individual goods are taken together, there will be high correlation in general price levels – at least in the medium and long term. The two key assumptions underlying the theory are that all goods are internationally tradable and that the demand and supply for currency is driven entirely by international trade in goods.

[ppp23-1.14] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
1.14 Exchange rates are determined by the supply and demand for different currencies. But the supply and demand for currencies are influenced by factors such as currency speculation, interest rates, government intervention and capital flows between countries, and not only by the currency requirements of international trade. Moreover, many goods and services, such as buildings, all government services and many market services, are not traded internationally. For these reasons, exchange rates do not reflect the relative purchasing powers of currencies in their national markets. Hence, while exchange rates provide GDP estimates that satisfy the third condition of being expressed in the same currency unit, they do not provide GDP estimates that satisfy the fourth condition of being valued at the same price level.

[ppp23-1.17] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
1.17 Currency conversions made with exchange rates do not take account of the larger price level differences between countries for non-tradable products. Hence, as demonstrated in Table 1.2, they overstate the size of economies with relatively high price levels and understate the size of economies with relatively low price levels.

[ppp23-1.31] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
1.31 PPPs are statistical constructs rather than precise measures. While they provide the best available estimate of the size of a country’s economy and of its general price level in relation to other countries, they are, like all statistics, point estimates lying within a range of estimates – the error margin – that includes the true value. The error margins surrounding PPPs depend on the reliability of the expenditure weights and the price data as well as to the extent to which the particular goods and services selected for pricing by participating countries actually represent the price levels in each country. As with national accounts data generally, precise estimates of error margins for PPPs are challenging to derive.

[sna25-3.145] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
3.145 By deducting depreciation and depletion from GNI, net national income (NNI) is obtained. The remarks above about the conceptual relevance of the net concept in case of product apply even more strongly to national income.

[sna25-A4.10] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
A4.10 Net income measures have been given more emphasis in the 2025 SNA. In this respect, the volume change of net domestic product (NDP) has been identified as the conceptually preferred measure of economic growth, not replacing but to be used alongside the volume change of gross domestic product (GDP). In the 2025 SNA, NDP is defined as GDP less depreciation and depletion of natural resources (in the 2025 SNA the term “depreciation” has replaced the term “consumption of fixed capital” used in the 2008 SNA; see table A4.2 below).

[sna25-A4.59] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
A4.59 Depletion of non-produced natural resources is recorded as a cost of production in the 2025 SNA, instead of the 2008 SNA treatment as other changes in the volume of assets. Consequently, net domestic product is not only affected by depreciation (known as “consumption of fixed capital” in the 2008 SNA; see table A4.2 below), but also by the amount of depletion (see also section C.1 above).

[sna25-11.238] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
11.238 Bare land and renewable energy resources are not subject to depletion. […] For non-cultivated biological resources yielding once-only products, a decline in the regenerative potential of the underlying asset (e.g., the case where the extraction of fish is larger than its natural growth) is to be recorded as depletion.

[sna25-23.68] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
23.68 Traditionally, analysis of economic activity within an economy focused on GDP as a broadly defined, internationally consistent measure of productive activity. Considering various economic developments, including increased globalization, the integrated framework of the SNA has given increased prominence to other key indicators, such as net domestic product (NDP), gross/net national income (GNI/NNI), gross/net national disposable income (GNDI/NNDI), and household (adjusted) disposable income. These indicators are generally less affected by globalization and less sensitive to the impact of MNE activities than GDP.

[sna08-15.187] (System of National Accounts 2008; 2008 SNA (2009))
15.187 The terms of trade are defined as the ratio of the price of exports to the price of imports.

[una14-ch1-deflator] (OECD, Understanding National Accounts; Second edition (2014))
The macroeconomist will immediately want to know if this 10% growth (which may be described as “nominal” or “in value” or, better still, “at current prices”) is due to an increase in the quantity of pasta or to an increase in its price. An increase in quantity is good news, while an increase in prices (“inflation”) tends to be bad news. Keeping in mind the aim of separating the good growth (the quantities) from the bad growth (inflation), national accountants have developed sophisticated methods for separating out movements in GDP “at current prices” into two components: (1) an indicator of the change in quantity (the “real GDP” or, preferably, “GDP in volume”); and (2) an indicator of the change in prices, called the “GDP deflator”. These methods are described in detail in Chapter 2.

[ppp23-4.16] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
4.16 Because they are sold at economically-significant prices, expenditures on market services can be obtained by multiplying the quantities sold by the prices they are sold at. The same prices can also be used to calculate the PPPs for market services. The lack of economically-significant prices for non-market services precludes their expenditures and their PPPs being derived in the same manner as they are for market services. Instead, following the convention adopted by national accountants, expenditures on non-market services are estimated by summing up their costs of production. Consistency with the prices underlying the expenditure estimates can be maintained by using the prices of inputs to calculate the PPPs for non-market services. This is referred to as the input-price approach. To implement the input-price approach, the expenditures on non-market services need to be broken down by cost components, namely: compensation of employees, intermediate consumption, consumption of fixed capital, net operating surplus, net taxes on production and receipts from sales. The disadvantage of the input-price approach is that differences in productivity across countries are not reflected in the resulting volume measures.

[ppp23-8.2] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
8.2 In practice, with this approach, only prices for the principal cost component – compensation of employees – are collected. PPPs are calculated with the prices (wages, salaries and allowances) that general government pays employees in selected occupations, such as teaching professionals, school administrators and support staff in the case of education. The volume measures generated by these PPPs are volume measures for inputs and do not reflect productivity differences between the non-market producers of participating countries. In the absence of any adjustment for productivity, this is widely perceived as a serious weakness of the approach. It is, in effect, assuming that productivity is uniform across the producers of non-market services in different countries which is unrealistic. For this reason, alternative approaches for non-market services have emerged and been adopted by the Programme. These approaches concern individual services such as health and education. The input-price approach is still used for collective services as described in Chapter 9.

[ppp23-8.4] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
8.4 Education like other non-market services is considered to be comparison resistant. While this is principally because there are no economically significant prices with which to value output, it is also because the units of output are difficult to define and measure and because the differences in the quality of output between countries cannot be easily identified and quantified.

[sna25-16.95] (System of National Accounts 2025; 2025 SNA, pre-edit version (2025))
16.95 Using total hours actually worked as the input measure for calculating (labour) productivity changes over time implicitly assumes that each hour worked is of the same quality (that is, there are no differences in the qualifications and skill levels of the labour employed). In other words, each hour worked by a highly skilled person, such as a brain surgeon, is assumed to produce the same quantity and quality of output as each hour worked by an unskilled worker.

[esa10-8.89] (Eurostat, European System of Accounts (ESA 2010); 2013)
8.89 Gross domestic product at market prices is the final result of the production activity of resident producer units. It can be defined in three ways: (a) production approach: GDP is the sum of gross value added of the various institutional sectors or the various industries plus taxes and less subsidies on products (which are not allocated to sectors and industries). It is also the balancing item in the total economy production account; (b) expenditure approach: GDP is the sum of final uses of goods and services by resident institutional units (final consumption and gross capital formation), plus exports and minus imports of goods and services; (c) income approach: GDP is the sum of uses in the total economy generation of income account (compensation of employees, taxes on production and imports less subsidies, gross operating surplus and mixed income of the total economy).

[esa10-3.139] (Eurostat, European System of Accounts (ESA 2010); 2013)
3.139 Definition: consumption of fixed capital (P.51c) is the decline in value of fixed assets owned, as a result of normal wear and tear and obsolescence. The estimate of decline in value includes a provision for losses of fixed assets as a result of accidental damage which can be insured against.

[esa10-10.47] (Eurostat, European System of Accounts (ESA 2010); 2013)
10.47 Gross domestic product at previous year prices measures the total production (less the intermediate consumption) in volume terms for the total economy. The total real income of residents is influenced not only by this volume of production but also by the rate at which exports can be traded against imports from the rest of the world. If the terms of trade improve, fewer exports are needed to pay for a given volume of imports, so that at a given level of domestic production goods and services can be reallocated from exports to consumption or capital formation. Real gross domestic income can be derived by adding the so-called trading gain to volume figures on gross domestic product. […] The choice of an appropriate deflator P for the current trade balances should be left to the statistical authorities in a country, taking account of the particular circumstances of that country. In circumstances in which there is uncertainty about the choice of deflator an average of the import and the export price indices is likely to provide a suitable deflator.

[esa10-10.20] (Eurostat, European System of Accounts (ESA 2010); 2013)
In the calculation of the volume, quantities are weighted up by prices of the base period, so that the result depends on the price structure. Changes in price structure are likely to be less important for short periods than for long periods. Therefore, the calculation of the volume is made only for two successive years, i.e. the volume is calculated at the prices of the previous year. For comparisons over longer periods of time, the Laspeyres volume indices and the Paasche price indices are calculated first in relation to the previous year and then the chain indices are determined.

[esa10-10.22] (Eurostat, European System of Accounts (ESA 2010); 2013)
10.22 Chained indices present the drawback that they lead to volumes having no additivity so that they cannot be used in the balancing procedures of products based on supply and use tables.

[esa10-10.32] (Eurostat, European System of Accounts (ESA 2010); 2013)
10.32 Definition: value added in volume terms is defined as the difference between output in volume terms and intermediate consumption in volume terms. […] The theoretically correct method to calculate value added in volume terms is by double deflation, i.e. deflating separately the two flows of the production account (output and intermediate consumption) and calculating the balance of those two revalued flows.

[esa10-10.33] (Eurostat, European System of Accounts (ESA 2010); 2013)
10.33 In some cases, where the statistical data remain incomplete or insufficiently reliable, it may be necessary to use a single indicator. […] For certain market and non-market service industries, such as finance, business services or defence, it may not be possible to obtain satisfactory estimates of price or volume changes for output. In such cases the movements of value added in volume terms can be estimated by means of changes in compensation of employees at wage rates of the previous year and consumption of fixed capital in volume terms. Compilers of data may be forced to adopt such expedients, even when there is no good reason to assume that labour productivity remains unchanged in the short or long term.

[esa10-11.27] (Eurostat, European System of Accounts (ESA 2010); 2013)
11.27 Definition: total hours worked represents the aggregate number of hours actually worked as an employee or self-employed person during the accounting period, when their output is within the production boundary. Given the broad definition of employees which covers persons temporarily not at work but with a formal attachment, and part-time workers, the appropriate measure for productivity calculation is not a head count but total hours worked. Total hours worked is the most appropriate measure of labour inputs for the national accounts.

[esa10-2.10] (Eurostat, European System of Accounts (ESA 2010); 2013)
Households, except in their capacity as owners of land and buildings, are resident units of the economic territory where they have a centre of predominant economic interest. They are resident irrespective of periods spent abroad of less than one year. They shall include, in particular, the following: (a) border workers, defined as people who cross the frontier daily to work in a neighbouring country; (b) seasonal workers, defined as people who leave the country for several months according to season, but less than a year, to work in another country;

[esa10-4.129] (Eurostat, European System of Accounts (ESA 2010); 2013)
4.129 Definition: current transfers between households (D.752) consist of all current transfers in cash or in kind made, or received, by resident households to, or from, other resident or non-resident households. In particular, they comprise remittances by emigrants or workers permanently settled abroad (or working abroad for a period of a year or longer) to members of their family living in their country of origin, or by parents to children in another location.

[esa10-18.53] (Eurostat, European System of Accounts (ESA 2010); 2013)
18.53 Other workers, such as border and seasonal workers, do not change their economy of residence from the home economy. Instead of transfers, the international transactions of such workers include compensation of employees, taxes and travel costs. In the balance of payments, a supplementary presentation of personal remittances brings together personal transfers with those related items. Personal remittances include personal transfers, compensation of employees less taxes and travel, and capital transfers between households.

[bea-ch4-fisher] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
In the NIPAs, the annual changes in quantities and prices are calculated using a Fisher formula that incorporates weights from 2 adjacent years. For example, the 2014–2015 change in real GDP uses prices for 2014 and 2015 as weights, and the 2014–2015 change in prices uses quantities for 2014 and 2015 as weights. These annual changes are “chained” (multiplied) together to form time series of quantity and price indexes.

[bea-ch4-chained] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
Despite the greater accuracy provided by the chain-type indexes, users of macroeconomic statistics need more than index numbers and percent changes. The earlier fixed-weighted estimates were denominated in constant dollars, and the real levels for the components of GDP added up to total GDP. Because the system was additive, the shares of the real components reflected their relative importance in total GDP. Similarly, in decomposing total GDP growth by component, the change in constant-dollar values measured the component’s contribution to the change in the fixed-weighted aggregate. For GDP and most of its components, BEA prepares estimates in chained dollars as well as chain-type indexes (see the appendix to this chapter). However, because these chained-dollar measures are not based on a single set of weights, they are not additive and thus do not yield accurate measures of shares and contributions to growth.

[ppp23-ov.12] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
12. The volume indices and per capita volume indices are based on real expenditures. Real expenditures are national expenditures – that is, expenditures expressed in national currencies and valued at national price levels – that have been converted to a common currency and valued at a uniform price level with PPPs. The expenditures are real because, being at the same price level, they reflect only differences in the volume of goods and services purchased in countries. Both indices are indicative of the relative magnitudes of the component expenditure being compared with the per capita indices also taking into account the differences in the size of populations between countries. At the level of GDP, the volume indices are used to compare the economic size of countries and the per capita volume indices the material well-being of their residents.

[ppp23-ov.13] (Eurostat and OECD, Methodological Manual on Purchasing Power Parities; 2023 edition (2024))
13. The price level indices (PLIs) are the ratios of PPPs to exchange rates. As such, they provide a measure of the differences in price levels between countries by indicating for a given component expenditure the number of units of common currency needed to buy the same volume of the component expenditure in each country. At the level of GDP, PLIs provide a measure of the differences in the general price levels of countries.

[ons-psp-1] (Office for National Statistics, blog: The hardest part of productivity measurement (Josh Martin); Blog post of 7 August 2019, read 23 October 2026)
Productivity of the public sector, by contrast, is much harder to measure. Since public services are not sold, it is much more difficult to decide how to measure output. But the public sector makes up about a fifth of the economy (by comparison, the manufacturing industry only accounts for around 10% of the economy), so it is vitally important to understanding the productivity of the UK economy as a whole.

[ons-psp-2] (Office for National Statistics, blog: The hardest part of productivity measurement (Josh Martin); Blog post of 7 August 2019, read 23 October 2026)
Some other public services, such as defence, are ‘collectively provided’, which mean they aren’t provided to people directly. In these cases, we usually measure the output of the services by simply looking at how much it costs to deliver them, meaning that we cannot easily measure their productivity.

[wb13-mccarthy-space-time] (World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP); 2013)
Various organizations provide estimates of PPPs for years other than benchmark years. […] However, problems arise in using PPPs as though they are times series because PPPs are designed for comparing economic activity between countries (i.e., a spatial comparison) rather than comparing changes across time, which is the more common method of analyzing national accounts. Conceptually, it is impossible to maintain consistency simultaneously across both space and time except under very restrictive assumptions. A time series of PPPs may provide plausible results provided that the economic structures of the countries involved in the comparison do not change rapidly. However, distorted results are likely to be obtained if the economies of the countries are dissimilar or the economic structures of the countries are changing at very different rates (e.g., the United States and China in recent years).

[wb13-mccarthy-ipd] (World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP); 2013)
In practice, annual PPPs are produced to meet user demand for the annual real expenditures that can be obtained using these PPPs to “deflate” the national accounts values. A method commonly used to produce annual PPPs is based on a macro approach (as outlined in paragraphs 15.232 and 15.233 of the 2008 System of National Accounts, SNA) mainly because of the lack of data to adopt a more detailed method. It involves interpolating between benchmark years or extrapolating from the latest benchmark year using the implicit price deflators (IPDs) for GDP for each country involved. The process is to divide the IPD for GDP for each country in turn by the IPD for GDP in a reference country (usually the United States) and apply that ratio to the PPP for GDP in the relevant country in the benchmark year (the IPDs for all countries must be re–referenced to 100 in the benchmark year before calculating the ratio).

[wb13-deaton-revision] (World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP); 2013)
How did the 2005 ICP reshape the view of the world? The headline numbers came from India and China, whose economies “shrank” under the new estimates. The international dollar value of China’s per capita GDP in 2005 fell from $6,757 in the 2007 World Development Indicators (WDI) to $4,088 in the 2008 WDI (World Bank 2007, 2008). For India, the same comparison shows a reduction from $3,453 to $2,222. All of these numbers are for a single year, 2005, and because they come from converting the same local currency values but at different PPPs, another way of stating the change is that the PPP for China rose by a factor of 1.65, while the PPP for India rose by a factor of 1.55. Recall that GDP in international dollars is obtained by dividing a country’s own GDP by the PPP measured by the ICP, so that higher PPPs translate into lower estimates of GDP.

[wb13-deaton-benchmark] (World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP); 2013)
India and China are only two of the countries that moved farther apart from the United States in the 2005 ICP. Indeed, the effect was quite widespread, with many of the world’s poorest countries shrinking relative to the United States. There was relatively little change among the world’s richest countries (because many of them calculate PPPs every year, there is little opportunity for revision), so that the 2005 ICP caused a general widening of the dispersion of per capita incomes around the world. […] The upward revaluation of the PPPs for India and China turns out to be quite common, with many other countries in Africa and some in Asia experiencing similar or larger upward revisions. Indeed, the top left of the figure shows that some African countries had much larger upward revisions than India and China. A number of these had never been benchmarked in an ICP, and so the previous PPPs were little more than imputations or educated guesses.

[wb13-deaton-updating] (World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP); 2013)
In past rounds, when a country missed an ICP round, such as India in 1993, a guess could also be made by taking a previous PPP exchange rate, from the 1985 benchmark, and “updating” it from the relative rates of inflation in the United States and India. But the basket of goods in each country’s consumer price index (CPI) is not the same as the international baskets used in the ICP. Nor are domestic CPIs always constructed to the same principles. So this, too, is only a rough and ready substitute for collecting the data.

[bea-ch4-quality] (US Bureau of Economic Analysis, NIPA Handbook; December 2024)
There are several methods used to construct price indexes, and while most of these are designed to measure price change while holding quality constant, no method is perfect in every situation. Traditional matched model indexes, which hold quality constant by specifying each variety in the sample and ensuring that exactly the same variety of product is sampled each period, work well with relatively standardized products. However, these indexes are less accurate when the characteristics, quality, market shares, and prices are changing rapidly. In such cases, alternative methods for quality adjustment may yield more accurate measures. […] The hedonic method uses regression analysis to determine statistical relationships between observed price changes and changes in the characteristics and qualities of the products, and these relationships are used to hold quality constant; this method is used by BLS in many of its producer and consumer price indexes and by the Census Bureau in its housing construction and sales price indexes.
