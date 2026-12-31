# Chapter 13 — Calling figures from a calculation model instead of having the language model write them

## 13.1 The purpose of this chapter

The purpose of this chapter is to show how the figures in a reply are taken from the calculation model, instead of being written by the language model. A language model's output is produced one token at a time, so a figure in it is a guess, unless it is copied from the prompt. Why this matters to a business is explained in the Introduction. Here we see how it is done.

When a user sees a figure, they want to know where it comes from. In this chapter, every figure is given its source, its edition and a data quality rating before it is shown.

In Chapter 12 (on routing questions), each question was given a question type and a route. We now follow the questions that ask for a figure:

- one value, such as the population of India in 2022;
- what drove growth, such as growth in Japan last year;
- how an estimate was revised;
- a comparison of two economies.

With one function, `call_model`, we ask the NNI model for one figure, and get it with its unit, source, edition, flags and data quality rating (DQR). The rating is explained in 13.3.2.

**This separation cannot be complete.** Suppose that a user asks: "In which of these economies was income per head most stable over the last ten years?" The NNI model is used to calculate income per head for each year, but it has no measure of stability. The language model may try to calculate one, and get it wrong.

If a new figure is written in the reply, it is found by the number check (13.6). But the reply may be only "Economy A was the most stable, and economy B the least". It has no new figure, so the error is not found by the number check, or by the check on direction words in Chapter 14 (on checking answers). Yet the language model has still calculated an answer.

This is maths in words. Direction words are another example. In "Economy A is catching up with economy B" there is no number, but the reader is told that a ratio has risen. If the language model got this wrong, no number would show it. The check on direction words is explained in Chapter 14.

The most common statistics and rankings can be prepared in code. For the rest, there is a trade-off. If only the questions that are recognised are answered, there are fewer wrong answers, but some questions are refused that could have been answered. If more are answered, the opposite is true. In the Governed RAG, a product team can set this balance and tell the user what it is. It can also read the replies regularly, to find new cases.

In the demonstration version, a user can type a question or choose one from the question bank. For a typed question, no text is written by a language model, so this error cannot occur. A question from the question bank may have a short explanation that was written earlier by the language model, and there it can.

The main sections of this chapter are:

1. **The tool contract** (13.2): what is sent to the NNI model, and what comes back.
2. **Calling the NNI model** (13.3), with the data quality rules and ratings.
3. **Reading the question** (13.4): which economy, year and measure the user asks about. This is the hardest step. With the best method here, 6 of 20 new questions are read fully correctly.
4. **Flags and messages** (13.5): what the user is told if a figure is filled in, is only close to the one asked for, or is missing.
5. **A reply written by the language model** (13.6): the errors in 14 replies, although all the figures supplied were correct.

**Code file:** `ragbook/ch13_model_tool.py`

## 13.2 The tool contract

### 13.2.1 Principles

A **tool** is a function that can be called by a program, with fixed inputs and outputs. The list of its inputs and outputs is called the **tool contract**. It is different from a **data contract**, which states what a data series must contain before it can be used in the calculation model.

The first table shows what is sent to the tool.

| Input | What it is |
| --- | --- |
| economy | A name ("United Kingdom") or a code ("GBR"). Members of the euro area are given by code ("IRL" for Ireland). |
| year | A whole year, such as 2024 |
| measure | One of 15 measures, such as GNI per head at PPP, population, or growth in real NNI per head |
| edition | "latest" (World Bank data of 8 October 2026) or "archive" (March 2024) |

The second table shows what comes back. There is more than the figure, because a user who asks "Where does this data come from?" should get the answer with it.

| Output | What it is |
| --- | --- |
| value, shown | The figure, and the figure as the user sees it. The number of digits depends on its data quality rating. |
| unit, source, edition | What the figure measures, and where it comes from |
| flags | A warning about the figure, with the reason: "nowcast", "break" or "proxy" (explained in 13.5) |
| DQR band and reason | High, Medium or Low, and the data series that decided it |
| parts | For growth only: the parts that add up to the total. For Japan in 2024, growth in real NNI per head was 1.1 log points: income gap 0.3, deflator mix 0.6, and real GDP per head 0.2. |
| message | If there is no figure: what is missing, and what the data include |

**A figure is an object, not text.** In object-oriented programming, a class defines what belongs to each object. The class here is `ToolResult`. Each reply from `call_model` is one object of this class, with a value, a unit, a source, an edition, flags and a data quality rating.

In plain RAG (retrieval-augmented generation), a figure is only characters in a sentence. It has no fixed place for its unit or its source, so it is hard to check in code whether one is missing. For an object, this is easy. A rule can also be written for one part of it, such as "a figure that is filled in is rated at most Medium".

There are two ways to call a tool:

- **By code.** This is what we do here. The economy, the year and the measure are read from the question first (13.4), and then the function is called.
- **By the language model.** The language model is given a description of the tool. Its reply is the name of the function and the inputs, and the program then runs the function. This is called **tool calling**.

The first way is used in the demonstration version, because the inputs can be checked, and shown to the user, before any figure is fetched.

### 13.2.2 Code

`ragbook/ch13_model_tool.py`, the first of the measures, the reply, and the start of the description of the tool:

```python
MEASURES = {
    "gni_per_head_ppp": {
        "description": "GNI per head at purchasing power parities",
        "unit": "current international dollars",
        "source": "World Bank WDI, series NY.GNP.PCAP.PP.CD",
        "purpose": "P2",
        "inputs": ["gni_nni", "ppp", "population"],
    },
```

```python
@dataclass
class ToolResult:
    """One reply from the model: the number and everything needed to report it."""
    economy: str
    year: int
    measure: str
    edition: str
    value: float = None
    shown: str = None            # the value as the page shows it, digits set by DQR band
    unit: str = None
    source: str = None
    flags: list = field(default_factory=list)
    dqr_band: str = None         # High, Medium or Low
    dqr_reason: str = None
    parts: dict = field(default_factory=dict)   # growth measures split into parts (SPLITS)
    message: str = None          # set when value is None
```

```python
TOOL = {
    "type": "function",
    "function": {
        "name": "call_model",
        "description": "Get one value from the NNI model, with its unit, source, "
                       "data edition, flags and data quality rating.",
```

### 13.2.3 Annotations

- **Each measure has a purpose and a list of data series.** Only these series are used for its rating (13.3.2). For example, the rating for the population of India depends only on the population series. It is Medium, because the last census was in 2011.
- **The number of digits depends on the rating.** A figure with many digits looks exact. Therefore, a figure rated High has one decimal place, a figure rated Medium is a whole number, and a figure rated Low is a whole number after the word "about". Growth rates and shares have one more decimal place. Counts, such as population, are always whole numbers.
- **Only the listed measures and economies are accepted.** For any other, a message is returned instead of a figure.

## 13.3 Calling the NNI model

### 13.3.1 Principles

The purpose of this section is to show how one figure is fetched and rated. The NNI model is a separate program in its own repository. Its formulas, inputs and checks are documented in [the part on the data product](data_product.md), before Chapter 1. It is installed from GitHub at one fixed commit (one saved version of its code). Therefore, the book and the demonstration version use the same code and the same data.

The function `call_model` has four steps:

1. The economy and the measure are checked.
2. The edition of the data is loaded.
3. The figure is calculated with the NNI model.
4. The figure is given a data quality rating.

If there is no figure, the message tells the user what is missing and what the data include, as in 12.5.5.

### 13.3.2 Data quality: dimensions, rules and ratings

The purpose of this part is to explain how the quality of the figures is checked, and how the data quality rating is decided. In plain RAG, a figure is only part of the text of a passage, and its quality is not checked. In the Governed RAG, each figure is checked by rules that are written down before any question is asked, and is shown with a rating and the reason for it.

Data quality has many dimensions, and there is no series that is the best in all of them. An early estimate is timely, but it will be revised; a later one is more accurate, but it may come after the decision. The question is always what a figure is good enough for.

Two terms are used throughout:

- **A data quality dimension** is one aspect of quality, such as whether the data are complete.
- **A data quality rule** is a test for one dimension. For example: "there is a value for every economy and every year that is required".

The rules are the author's own. They are organised by a published framework, the eleven Conformed Dimensions of Data Quality of Dan Myers, from his book *Data Quality Techniques* (2026), and adapted to economic statistics. The table shows the author's question for each dimension, and where it is checked: when the data are loaded, in the rating, or when a source is chosen.

| Dimension (Myers) | The author's question | Where it is checked (name of the rule in the code) |
| --- | --- | --- |
| Completeness | Is there a value for every economy and year that is needed? | Loading (C-complete); rating (C-coverage) |
| Validity | Is each value a number, in the allowed range, with an allowed economy and year? | Loading (C-valid) |
| Integrity | Is there only one row for each economy, series and year, and one stated source for each series? | Loading (C-integrity) |
| Representation | Are the units, the price basis and the base year stated? | Loading (units test); rating (C-representation) |
| Accuracy | Does the series measure what the question is about? Are early estimates close to later ones? | Rating (C-concept, C-revision) |
| Consistency | Is the definition the same in all economies? Is the series free of breaks over time? | Rating (C-across, C-time) |
| Precision | Is there enough detail: digits, years and breakdown? | Rating (C-precision) |
| Lineage | Is it documented where the values come from, and whether they are measured or estimated? | Rating (C-measured) |
| Timeliness | Are the data published when they are expected? | Rating (C-timely) |
| Currency | Do the data describe the present situation? | Rating (C-currency) |
| Accessibility | Can the data be obtained, and does the licence allow this use? | Choice of source (C-access) |

Two of these questions are additions by the author: whether a definition is the same in all economies, and what the licence allows. They are included because the figures are compared between countries and are published.

The rules are applied in three steps.

**Step 1: checks when the data are loaded.** These are yes or no tests on every row, and the pass mark is 100%. If a series fails one of them, the results of the NNI model cannot be exported until it is corrected. All 13 series pass.

**Step 2: a rating for each series.** Whether a series is good enough depends on what it is used for. Hours worked, for example, could be good enough to compare two years but not two countries. Therefore, each series is rated for each purpose and each economy. The four purposes are growth, living standards, productivity, and the parts of growth in real NNI per head. The ratings are judgements by the author, written down with their reasons. The table shows what each rating means.

| Rating | Meaning |
| --- | --- |
| High | Every rule that matters for the purpose is met. |
| Medium | At least one rule is not met, but the effect on the answer is known and limited. |
| Low | A rule is not met, and the effect is unknown or could change the answer: for example, growth instead of a fall, or a different order of countries. |

There are 84 ratings: 41 High, 30 Medium and 13 Low. The next table shows which dimension decided the 43 that are not High.

| Dimension | Medium (out of 30) | Low (out of 13) | Example |
| --- | --- | --- | --- |
| Lineage | 24 | 8 | Hours worked in China and India are estimated from indirect sources. |
| Accuracy | 5 | 0 | GNI for the euro area includes the profits of multinational companies in Ireland. |
| Consistency | 1 | 5 | The base year of India's GDP was changed, so there is a break in the series. |

Most of them, 32 of 43, were decided by lineage: something in the series is estimated instead of measured. This is normal in national accounts, and the figures are still useful. But the user should know it. No other dimension is recorded as a reason.

**Step 3: a rating for each answer.** The rating of an answer is decided in code:

1. The answer has the lowest rating among the series it uses. In a comparison, it has the lowest rating among the economies.
2. Flags can lower it further (13.5). For example, a figure with the flag "nowcast" is rated at most Medium.
3. For the parts of growth, if the sum of the parts differs from the total by more than 1 percentage point, the rating is Low.

For example, the rating for the question "Is productivity higher in India or China?" is Low. The reason is shown with its rule and its dimension:

> IND real_gdp: C-time (Consistency: Temporal Consistency): base year changed from 2011-12 to 2022-23 (MoSPI, Feb 2026); nominal GDP about 3-4% lower; break in the series

IND is India, and MoSPI is India's statistics ministry. The words after the colon in the brackets are Myers's term for the part of the dimension that is tested.

A single rating is a simplification. One word next to a figure is easy to read, but data quality has many dimensions, and there is no correct way to add them up. How much each one counts is a judgement, and it depends on the purpose. Therefore, no average is taken here. The lowest rating is used, and the user is shown the dimension and the reason behind it. The user is not shown how the figure does on the other dimensions: it may be timely and complete, for example. In a full-scale production version, a rating could be shown for each dimension, so that users can make their own trade-offs.

The language model is not used in any of these steps. The rules are in the repository of the NNI model: the checks in step 1 in `nni_model/contracts.py`, and the ratings in `nni_model/dqr.py`.

### 13.3.3 Code

`ragbook/ch13_model_tool.py`, the rating, the number of digits, and the function `call_model`:

```python
# Only the six economies have ratings of their own. A euro area member is given
# the euro area's rating. This is an assumption: the members' statistical
# offices follow one standard, ESA 2010.
MEMBER_ASSUMPTION = ("Assumption: rated as the euro area, because its members "
                     "follow one standard (ESA 2010)")
# One exception: Ireland's GNI and NNI are rated Low.
MEMBER_EXCEPTIONS = {("IRL", "gni_nni"): (dqr.LOW, dqr.why(
    "C-concept", "Agree with Real-world",
    "unadjusted Irish GNI includes multinational companies' profits; "
    "modified GNI (GNI*) is the measure of domestic income"))}


def rating(measure, code, flags=(), chk=None):
    """The DQR band and the reason that set it.

    A measure with more than one purpose has the lowest of its ratings. A
    proxy is rated at most Low.
    """
    rated_as = "EA21" if code in EURO_MEMBERS else code
    words = [flag.split(":")[0] for flag in flags]
    m = MEASURES[measure]
    results = [dqr.rate(purpose, rated_as, flags=words, chk=chk, inputs=inputs)
               for purpose, inputs in [(m["purpose"], m["inputs"])] + m.get("also", [])]
    result = min(results, key=lambda r: r.band)          # lowest; the first listed if equal
    band, reason = result.band, result.reason
    if "proxy" in m:
        band, reason = dqr.LOW, f"proxy, rated at most Low; also {reason}"
    if rated_as != code:
        reason = f"{MEMBER_ASSUMPTION}; {reason}"
    for series in [s for p in [m["inputs"]] + [i for _, i in m.get("also", [])] for s in p]:
        if (code, series) in MEMBER_EXCEPTIONS:
            band, why = MEMBER_EXCEPTIONS[code, series]
            reason = f"{code} {series}: {why}"
    return dqr.NAMES[band], reason
```

```python
# Rates (log points, per cent) get one more decimal place than levels:
# High 2, Medium 1, Low "about" and 1.
RATE_DECIMALS = {dqr.HIGH: 2, dqr.MEDIUM: 1, dqr.LOW: 1}

# A figure for one of the last two years in the latest edition is rated at most
# Medium, except population. The author chose two years.
RECENT_YEARS = (2024, 2025)
RECENT_REASON = "recent year: later releases may revise it"


def is_rate(unit):
    """A growth rate or a share: its unit is log points or per cent."""
    return "log points" in unit or unit.startswith("per cent")


def show(value, band, count=False, rate=False):
    """The value as the page shows it. Counts, such as population, have no
    decimal places; rates have one more decimal place than levels; other values follow the digits rule by band. A Low
    band always says "about".

    Example:
        show(1.234, dqr.MEDIUM, rate=True) returns "1.2"
    """
    if rate:
        text = f"{value:.{RATE_DECIMALS[band]}f}"
    elif count:
        text = f"{value:.0f}"
    else:
        return dqr.show(value, band)
    return f"about {text}" if band == dqr.LOW else text
```

```python
def call_model(economy, year, measure, edition="latest"):
    """Ask the NNI model for one value. Returns a ToolResult."""
    code = economy_code(economy)
    reply = ToolResult(economy=economy, year=year, measure=measure, edition=edition)
    if measure not in MEASURES:
        reply.message = f"Measure {measure!r} is not in the model. It offers: {', '.join(MEASURES)}."
        return reply
    if code is None:
        reply.message = (f"{economy} is not in the data. The data contain "
                         f"{', '.join(ECONOMY_CODES)} and the 21 euro area members.")
        return reply
    snapshot = load_edition(edition)
    reply.edition = snapshot.edition
    reply.unit = MEASURES[measure]["unit"]
    reply.source = MEASURES[measure]["source"]

    chk = None
    if measure in SERIES:
        reply.value = snapshot.get(code, SERIES[measure], year)
    elif measure == "gdp_per_hour":
        try:
            reply.value = output_per_hour(snapshot, code, year)
        except TypeError:          # a value is missing, so the division fails
            reply.value = None
    elif measure == "nni_growth":
        result = NNIDecomposition(snapshot, code).year(year)
        if result is not None:
            reply.value = result.total
            reply.flags = list(result.flags)
            chk = result.chk
            reply.parts = {"C1a": result.c1a, "C2": result.c2, "C4": result.c4,
                           "C4a": result.c4a, "C4b": result.c4b, "C4c": result.c4c,
                           "CHK": result.chk}
    elif measure == "gdp_growth_split":
        parts = gdp_growth_parts(snapshot, code, year)
        if parts is not None:
            reply.parts = parts
            reply.value = sum(parts.values())
    elif measure in COMPUTE:
        reply.value, reply.flags = COMPUTE[measure](snapshot, code, year)
    if "proxy" in MEASURES[measure]:
        proxy = MEASURES[measure]["proxy"]
        reply.flags.append(f"proxy: {proxy['differs']}. Best data: {proxy['best_data']}")

    if reply.value is None:
        reply.message = (f"No value for {measure} in {economy} in {year} "
                         f"in the {reply.edition} edition.")
        return reply
    reply.dqr_band, reply.dqr_reason = rating(measure, code, reply.flags, chk)
    if (reply.dqr_band == "High" and edition == "latest" and year in RECENT_YEARS
            and measure != "population"):
        reply.dqr_band, reply.dqr_reason = "Medium", RECENT_REASON
    band = {"High": dqr.HIGH, "Medium": dqr.MEDIUM, "Low": dqr.LOW}[reply.dqr_band]
    reply.shown = show(reply.value, band, MEASURES[measure].get("count", False),
                       is_rate(MEASURES[measure]["unit"]))
    return reply
```

### 13.3.4 Annotations

- **Two editions of the data are used,** so that questions on revisions can be answered. The latest is the World Bank's World Development Indicators (WDI) of 8 October 2026. The archive edition is from March 2024, and does not include the euro area. For example, India's GNI per head at PPP in 2016 was about 5,710 international dollars in the archive edition, and is about 5,570 in the latest. Hours worked and employment are from the Penn World Table (PWT 11.0).
- **A member of the euro area has the same rating as the euro area.** This is an assumption: the statistical offices of all the members follow one standard, ESA 2010. The assumption is shown to the user in the reason for the rating. There is one exception: Ireland's GNI and NNI are rated Low for accuracy, because they include the profits of multinational companies. For example, Ireland's GNI per head at PPP was about 105,767 international dollars in 2024, against 65,935 for the euro area.
- **GNI per head at PPP for the euro area is calculated from its members.** The GNI of each member, in euros, is converted to international dollars with its own PPP. The results are added up and divided by the population. To test the method, it was also used for the other economies. For the United States, the United Kingdom, Japan and China, the result is the same as the World Bank's figure, within its rounding to 10 dollars. For India, it is about 3% higher before 2022. The likely reason is that India's GDP was revised.

### 13.3.5 Results

The table shows five figures as the user sees them, with the reason for each rating. The first three are in the worked example, `python -m ragbook.ch13_model_tool`.

| Economy, year | Measure | Figure | DQR band | Reason for the rating |
| --- | --- | --- | --- | --- |
| United Kingdom, 2024 | GNI per head at PPP | 62,220 current international dollars | Medium | Lineage: from 2022 on, PPPs are extrapolated from 2021, the last year in which prices were compared (ICP 2021) |
| India, 2022 | Population | 1,425,423,212 people | Medium | Lineage: projected from the census of 2011 |
| Japan, 2024 | Growth in real NNI per head | 1.1 log points | Medium | Lineage: depreciation and depletion are estimated; flag "nowcast" |
| United States, 2023 | GDP per hour worked | 84 constant 2021 international dollars per hour | Medium | Lineage: PPPs, as for the United Kingdom |
| euro area, 2023 | GDP per hour worked | 75 constant 2021 international dollars per hour | Medium | Lineage: PPPs, as for the United Kingdom |

All five are rated Medium, and always for the same dimension. This does not mean that they should not be used. It tells the user what to say if a client asks where the figure comes from.

## 13.4 Reading the parameters from the question

### 13.4.1 Principles

The purpose of this section is to show how the economy, the year and the measure are read from a question. A figure can be calculated perfectly and still be the wrong one, if the question is read wrongly.

This is the hardest step in the demonstration version. Of 78 new questions, 32 are read fully correctly (Chapter 15, on token cost). Therefore, the user is shown how the question was read, for example "Read as: Japan · GNI per head at PPP · 2024", and can correct each part.

Each input that is read from a question is called a **parameter**. There are five.

| Parameter | What it contains |
| --- | --- |
| economies | Codes: USA, EA21 (the euro area), GBR, CHN, IND, JPN, or a member of the euro area such as IRL |
| years | Four digits; "latest" for the last year in the data; "latest-5" for five years before it |
| measures | One or more of 13 measures, one of three figures that are not in the data (13.5), or "other" |
| editions | latest, or both latest and archive for a question about revisions |
| change | Whether the user asks what would happen if something had been different (a what-if question) |

"Last year" is not the same year for every economy: for Japan it is 2024, the last year in our data, and for the United Kingdom it is 2025. This is the ragged edge (12.5.6). Therefore, "latest" is kept as a word until the economy is known, and then it is replaced with the year.

Two methods are compared, as in Chapter 12:

- **Keyword rules:** lists of phrases for the measures, the names of economies from Chapter 12, and patterns for years such as "since 2007" and "the last two decades".
- **The language model:** the small language model qwen3:4b-instruct at temperature 0, given the five parameters, the list of measures and five made-up examples. The format of the reply is fixed with a setting in Ollama.

Then each parameter is checked against the data, in code. If the data include it, a call to `call_model` is prepared. If not, there is a message instead.

### 13.4.2 Code

`ragbook/ch13_model_tool.py`, the format of the reply, reading the reply, and the checks:

```python
PARAMETER_SCHEMA = {
    "type": "object",
    "properties": {
        "economies": {"type": "array", "items": {
            "type": "string", "enum": list(ECONOMY_CODES) + EURO_MEMBERS + ["other"]}},
        "years": {"type": "array", "items": {"type": "string"}},
        "measures": {"type": "array", "items": {
            "type": "string", "enum": MEASURES_7_NOVEMBER + list(GAPS) + ["other"]}},
        "editions": {"type": "array", "items": {"type": "string", "enum": ["latest", "archive"]}},
        "change": {"type": "boolean"},
    },
    "required": ["economies", "years", "measures", "editions", "change"],
}
```

```python
def read_model_reply(reply):
    """
    Turn the model's JSON reply into parameters, with economies as codes.

    A reply that is not valid JSON, or lacks a field, gives None, which
    counts as wrong.

    Example:
        read_model_reply('{"economies": ["Japan"], "years": [], "measures": [],
                           "editions": ["latest"], "change": false}')["economies"]
        returns ["JPN"]
    """
    try:
        found = json.loads(reply)
        return {"economies": [ECONOMY_CODES.get(e, e) for e in found["economies"]],
                "years": [str(year) for year in found["years"]],
                "measures": list(found["measures"]), "editions": list(found["editions"]),
                "change": bool(found["change"])}
    except (ValueError, KeyError, TypeError):
        return None
```

```python
def plan_calls(parameters, last_years):
    """
    Check the parameters against the data and list the calls to make.

    Years are resolved from the ragged edge: "latest" is the last year with
    data for every economy named. A year outside the data, an economy or a
    measure not in the model, gives a problem message instead of a call.
    A span of years calls every year in it; for nni_growth, every year's
    growth, so the parts can be added up.

    Example:
        plan_calls({"economies": ["JPN"], "years": ["latest"], "measures": ["nni_growth"],
                    "editions": ["latest"], "change": False}, load_last_years())
        returns ([("JPN", 2024, "nni_growth", "latest")], [])
    """
    calls, problems = [], []
    codes = []
    for economy in parameters["economies"]:
        code = economy_code(economy)
        if code is None:
            problems.append(f"{economy} is not in the data. The data contain "
                            f"{', '.join(ECONOMY_CODES)} and the 21 euro area members.")
        else:
            codes.append(code)
    for measure in parameters["measures"]:
        if measure in GAPS:
            gap = GAPS[measure]
            problems.append(f"{gap['description']} is not in the data used here. "
                            f"Best data: {gap['best_data']}. {ESCALATION_NOTE}")
        elif measure not in MEASURES:
            problems.append(f"That measure is not one the model gives. It gives: "
                            f"{', '.join(m['description'] for m in MEASURES.values())}. "
                            f"{ESCALATION_NOTE}")
    measures = [m for m in parameters["measures"] if m in MEASURES]
    if not codes or not measures:
        return calls, problems
    for edition in parameters["editions"]:
        # A euro area member without its own row in last_year.csv uses the euro area's.
        rows = {code: code if (code, edition) in last_years else "EA21" for code in codes}
        lasts = {code: last_years[(rows[code], edition)] for code in codes}
        if None in lasts.values():
            missing = [code for code, last in lasts.items() if last is None]
            problems.append(beyond_the_edge_message((rows[missing[0]], edition, None)))
            continue
        last = min(lasts.values())
        years = [resolve_year(text, last) for text in parameters["years"]] or [last]
        if None in years:
            problems.append(f"Could not read the years {parameters['years']}.")
            continue
        for year in years:
            if year > last:
                code = min(lasts, key=lasts.get)
                problems.append(beyond_the_edge_message((rows[code], edition, lasts[code])))
            elif year < FIRST_YEAR:
                problems.append(f"The data here start in {FIRST_YEAR}.")
        years = sorted({year for year in years if FIRST_YEAR <= year <= last})
        if not years:
            continue
        for measure in measures:
            # A span fetches every year in it. Growth in a year is growth from the year before, so for nni_growth a span
            # from 2004 to 2024 is the growth of 2005 to 2024: 20 years.
            start = years[0] + 1 if measure in SPLITS else years[0]
            span = range(start, years[-1] + 1) if len(years) > 1 else years
            calls += [(code, year, measure, edition) for code in codes for year in span]
    return calls, problems
```

### 13.4.3 Annotations

- **A fixed format prevents some errors.** With it, the reply is always valid JSON (Chapter 1), and a measure that is not in the list cannot be chosen. But the wrong measure can still be chosen from the list.
- **In a comparison, both economies have the same year.** The data for the United States end in 2024 and those for the United Kingdom in 2025, so "latest" is 2024 for both.
- **If no year is mentioned, the latest year is used.** An example is "How does the euro area compare with the United States on GNI per head at PPP, and on GDP per hour worked?" (question q5-01).
- **A member of the euro area without its own last year has that of the euro area.** The table of last years has rows only for Ireland and the six economies.
- **One fault remains in the code of this section.** In "Can you tell *us* what Japan's population was in 2020?", the United States is found too (12.5.7). This is corrected in the router and in the page's code. The code here is not changed, so that the scores below can be reproduced.

### 13.4.4 Results

To test the two methods, we have to know the correct reading of each question. For the 28 questions that ask for a figure (14 from the question bank and 14 from the two test sets of Chapter 12), the AI coding assistant proposed the correct readings. The author checked them and changed five.

The table shows how many of the 28 questions are read correctly, in total and for each part. A question is read correctly only if all five parts are correct. Both are training scores, because the rules and the instructions were written after reading all 28 questions.

| Method (training scores, out of 28) | All five parts | Economies | Years | Measures | Editions | Change |
| --- | --- | --- | --- | --- | --- | --- |
| Keyword rules | 21 | 27 | 27 | 22 | 28 | 28 |
| Language model | 12 | 28 | 23 | 15 | 26 | 28 |

The economy is almost always read correctly. The measure is the difficult part: 22 of 28 with the rules, and 15 with the language model.

The next table shows the seven questions that are not read correctly with the rules. In five of them, only the measure is wrong. The words in the question are not in the lists of phrases, or no measure is mentioned at all.

| Question | Part | Reason |
| --- | --- | --- |
| Has the United Kingdom fallen behind the United States since 2007? (q5-02) | Measure | No measure is mentioned. GNI per head at PPP was meant. |
| How much does the change in average hours contribute to the difference in NNI per head? (u-05, shortened) | Measure | The question is about the parts of growth, but in words that are not in the lists. |
| What would real NNI per head in India have grown in 2023, if the GDP deflator had changed like consumer prices? (u-14, shortened) | Measure | Growth is meant, but in words that are not in the lists. |
| What if euro area GDP had grown at the same rate as the US since 2021? (t-25) | Measure | The author chose growth in real NNI per head, after the rules were written. |
| Can different price measurement make US and euro area real growth hard to compare? (q5-05) | Measure | No figure is asked for. |
| What if the yen had been 10% weaker against the dollar in 2024? (q7-01) | Economy and measure | The yen is mentioned, but not Japan. No figure in the list is asked for. |
| Based on 2026 IEA analysis, how much higher would the average UK citizen's GDP per capita be today? (t-02, shortened) | Year | 2026 is the year of the report, not of the data. |

The author ran the language model on a laptop. The 28 replies took 5.6 minutes, or about 12 seconds a question. Every reply had the correct format.

- **The language model is correct on fewer questions than the rules: 12, against 21.** All 12 are also read correctly with the rules, so in this case nothing would be gained by combining the two methods. In Chapter 12, the two were often correct on different questions.
- **In 13 of the 16 errors, the measure is wrong.** The words in the question are not the words in the list of measures. For example, "How much of the United Kingdom's growth came from prices rather than volumes?" (q3-02) is about the split of growth, but the reply was "terms of trade".
- **The name of a measure can mislead.** For "Has the United Kingdom fallen behind the United States since 2007?" (q5-02), the reply was `trend_gap_2007`. That measure is about something else, but 2007 is in its name.
- **In a few cases, the error does not matter.** For "2022 to 2024" (t-26), the reply was all three years instead of the first and the last, and the same figures are fetched.

### 13.4.5 Better instructions, and a fair test

The purpose of this section is to show whether better instructions help on new questions. If the instructions are changed after reading the 28 questions, the score on those 28 will rise, but this is a training score. To get a fair score, new questions have to be written after the change. There were three steps:

1. **The AI coding assistant wrote new instructions,** and they were saved before the new questions were written. The main changes are:
    - first decide if the question is about a level or about growth;
    - for a period such as "since 2007", give the first and the last year;
    - words such as "revised" mean that both editions are used;
    - the parts of growth in real NNI per head are listed, such as the deflator mix.
2. **The author wrote 20 new questions,** and did not show them to the AI coding assistant until the instructions were saved. The assistant then proposed the correct readings, and the author agreed them.
3. **The author ran the language model once,** with the new instructions on the 28 questions, and with both the first and the new ones on the 20.

There is also a second, less strict score, called "same figures". A reading is correct on this score if the same figures are fetched as with the correct reading. For example, a reading with no year and a reading with "latest" are different, but the figures are the same.

```python
def same_calls(found, expected, last_years):
    """
    Say whether found parameters would fetch the same figures as the
    expected ones: the same calls, a problem message in both or neither,
    and the same answer on "what if". A second, looser score: no year and
    "latest" fetch the same figures, so they count as the same here.
    """
    if found is None:
        return False
    calls, problems = plan_calls(found, last_years)
    expected_calls, expected_problems = plan_calls(expected, last_years)
    return (set(calls) == set(expected_calls) and bool(problems) == bool(expected_problems)
            and found["change"] == expected["change"])
```

The table shows both scores, on the known questions and on the new ones. The two columns on the right are the ones to look at, because they are fair.

| Method | Known questions, all five parts (training, out of 28) | Known questions, same figures (training, out of 28) | New questions, all five parts (fair, out of 20) | New questions, same figures (fair, out of 20) |
| --- | --- | --- | --- | --- |
| Keyword rules | 21 | 21 | 1 | 2 |
| Language model, first instructions | 12 | 13 | 2 | 6 |
| Language model, new instructions | 15 | 17 | 6 | 9 |

- **With the keyword rules, 21 of the 28 known questions were read correctly. Of the 20 new ones, only one was.** The rules had been written for the words of the first 28, and the new questions used other words: the measure was found in only 3 of 20. This is why a training score can mislead so much.
- **With the new instructions, 6 of the 20 new questions are read correctly, against 2 with the first ones.** Four more are correct, and no question is lost. This is a good sign, but with so few questions it could be chance (sign test, p = 0.125).
- **No method here is good enough to be used without a check by the user.** In the demonstration version, each part is read separately, using code, and the reading is shown to the user, who can correct it. In a full-scale production version, the controlled vocabulary should have many more names for each measure, written by the vertical domain expert (Chapter 16 explains how a new name is agreed), and the reading should be tested on questions from real users.

The 14 errors with the new instructions have a few causes:

- **A level instead of growth, or both, or growth instead of a level** (n-01 to n-04, n-09 and n-18). For "How much has Germany's real NNI per head grown since 2015, and what drove it?" (n-01), the reply had the level as well as growth.
- **The reply was "other", although a measure was meant, or no figure was asked for** (n-06, n-13, n-14 and n-16), such as "How long will it take for the UK real NNI per head to catch up with Japan's if it grew at 1% a year faster?" (n-13, shortened).
- **No year for "the latest data"** (n-05, n-07 and n-08). The same figures are fetched.
- **A what-if question was seen where there was none** (n-20).

## 13.5 Flags and messages

### 13.5.1 Principles

The purpose of this section is to show what the user is told when a figure is not exactly what was asked for. A **flag** is a warning that is shown with the figure. Most figures have no flag. With each of the three flags in the table, the data quality rating cannot be High.

| Flag | When it is used | Dimension | Highest rating possible |
| --- | --- | --- | --- |
| nowcast | NNI is not yet published for the year. It is filled in: GNI for that year, times the last published ratio of NNI to GNI. | Lineage: the value is filled in, not measured | Medium |
| break | The source or the base year of a series changes, such as India's GDP in 2022. | Consistency: the series changes over time | Low |
| proxy | The figure is close to the one asked for, but not the same. | Accuracy: the measure is not the one in the question | Low |

These three flags are enough for the demonstration version. In a full-scale production version there would be more, such as a flag for a provisional or an unusual value. One figure could then have several flags, for different dimensions.

Users will always ask for figures that are not in the data. A plain "no" is better than a wrong figure, but a good analyst would do more. Therefore, there are three possible answers:

1. **The figure is in the data:** it is given.
2. **Only a figure close to it is in the data:** this figure is given with the flag "proxy". The user is told how it differs, and where the best data are.
3. **There is no such figure:** the user is told so, and where the best data are.

In the second and third cases, the question is also escalated. In a full-scale production version, it is sent to the vertical domain expert. The user sees the words "passed to an analyst", because "vertical domain expert" is our own term.

The table shows 12 of the figures asked for in the 28 questions, and which of the three answers each one gets.

| Figure asked for | Question | Answer |
| --- | --- | --- |
| Real GDP growth (total) | q5-03 | Given: growth per head plus growth in population |
| GDP per head at PPP, both editions | q4-02 | Given |
| GNI, total | t-21 | Given |
| Average hours worked | u-09 | Given, up to 2023 |
| Real NNI per head in international dollars | u-02 | Given (the method is in 13.5.2) |
| Real NNI per hour worked | u-07 | Given, up to 2023 |
| Employment rate | u-06 | Proxy: people in work divided by the whole population |
| GDP by type of spending | t-26 | Proxy: the share of household consumption only |
| UK GDP per head against its trend before 2008 | t-02 | Proxy: the trend from 2000 to 2007 |
| Effect of the terms of trade | t-30 | No figure: price indices for exports and imports are not in the data |
| Net trade | t-24 | No figure |
| How public services are measured | q5-03 | No figure: a study that compares countries is required |

**A test finds only the errors that it looks for.** In three questions, a measure close to the correct one was used, and no test failed. The reason is that each reply was compared with its label, and the label itself was wrong. The errors were found when every reply was read next to its question. The table shows the three questions.

| Question | The figure given at first | The figure given now |
| --- | --- | --- |
| What is output per hour worked, and how did it change for India in 2023? (q6-02) | The level only | The level, and the change (3.0 log points) |
| What is the gap between GDP and national income, and how large is it for the euro area? (q6-03) | The effect of the gap on growth | NNI as a share of GDP: 79.3 per cent in 2025, so a gap of 20.7 per cent |
| How much of the United Kingdom's growth came from prices rather than volumes? (q3-02) | The split of growth in real NNI per head | Growth in GDP at current prices in 2025: 5.0 log points, made up of prices 3.6 and volumes 1.4 |

The saved replies in 13.4 and 13.6 are from before this correction.

If only a close measure is in the data, the reply opens with: "The exact measure asked for is not in the data. The nearest one is shown instead."

### 13.5.2 Code

For a proxy, the code has a note on how it differs and where the best data are:

```python
    "employment_rate": {
        "description": "Employment rate",
        "unit": "per cent of total population",
        "source": "Penn World Table 11.0 persons engaged / World Bank WDI population",
        "purpose": "P3",
        "inputs": ["employment"],
        "proxy": {"differs": "persons engaged divided by total population; the usual rate divides "
                             "by the population aged 15 to 64",
                  "best_data": "ILOSTAT employment-to-population ratio; OECD employment rate, 15 to 64"},
    },
```

Real NNI per head in international dollars:

```python
def real_nni_per_head_ppp(s, code, y, base=2021):
    """Real NNI per head in constant 2021 international dollars.

    In 2021: NNI in local currency / the 2021 household PPP / population.
    Other years: the 2021 level moved by the model's own real NNI per head,
    so growth matches the decomposition exactly.
    """
    model = NNIDecomposition(s, code)
    at_base, now = model.levels(base), model.levels(y)
    ppp, gdp = household_ppp(s, code, base), s.get(code, "NY.GDP.MKTP.CN", base)
    if None in (at_base, now, ppp, gdp):
        return None, []
    base_level = at_base.nni_to_gdp * gdp / ppp / at_base.population
    return base_level * now.real_nni_per_head / at_base.real_nni_per_head, list(now.flags)
```

When a question is passed to an analyst:

```python
def escalate(calls, problems):
    """
    Say whether a question is passed to an analyst: when any figure asked
    for is missing, or is given only as a stand-in (proxy).

    Example:
        escalate([("GBR", 2023, "employment_rate", "latest")], []) returns True
    """
    return bool(problems) or any("proxy" in MEASURES[call[2]] for call in calls)
```

### 13.5.3 Annotations

- **The level of real NNI per head is fixed in 2021, and moved with the growth from the NNI model.** Its growth from one year to the next is the same as the total in the NNI model. A test checks this for the six economies.
- **The PPP for household consumption in the euro area is an average of its members,** weighted by their consumption: the members' consumption in euros, divided by the same consumption in international dollars.
- **Growth in real GDP is exact, not a proxy:** it is growth in real GDP per head plus growth in population. A test checks the sum.

### 13.5.4 Results

The table shows examples of these measures, with the reason for each rating.

| Economy, year | Measure | Figure | DQR band | Reason for the rating |
| --- | --- | --- | --- | --- |
| United States, 2024 | Growth in real GDP | 2.8 log points | Medium | Recent year: it may be revised |
| China, 2016 | GDP per head at PPP, latest and archive editions | about 14,157 and about 13,483 current international dollars | Low | Lineage: PPPs are extrapolated, with wide error margins |
| Ireland, 2008 | GNI | about 238,433,636,292 current US dollars | Low | Accuracy: the profits of multinational companies are included |
| China, 2021 | Average hours worked | about 2,292 hours a year | Low | Lineage: estimated from indirect sources |
| Japan, 2024 | Real NNI per head | 31,756 constant 2021 international dollars | Medium | Lineage: depreciation and depletion are estimated; flag "nowcast" |
| United States, 2023 | Real NNI per hour worked | 68 constant 2021 international dollars per hour | Medium | Lineage: as for Japan; flag "nowcast" |
| United Kingdom, 2023 | Employment rate | about 49.0 per cent of the whole population | Low | Proxy |
| United Kingdom, 2025 | GDP per head against the trend from 2000 to 2007 | about -23.3 per cent | Low | Proxy |

All the figures rated Low have "about", so that the user sees at once that they are less certain. The dimension is not the same for each: a proxy can be made from very good data, and still not be the figure that was asked for.

A figure for one of the last two years in the data (2024 or 2025) is rated at most Medium, because it may be revised later. The author chose two years; official revisions can go back further. Population is an exception.

### 13.5.5 Beyond the data

If a user asks about a year after the end of the data, it is helpful to give the latest figure too. The function below does this, with the source, edition and data quality rating. It is not yet used for typed questions in the demonstration version, where the user is told only when the data end (12.5.5).

```python
def beyond_the_data(parameters, last_years):
    """
    The latest figure for each economy and measure whose question asks for
    a year after the data end: the year asked for, and a ToolResult for the
    last year with data, with its source, edition and DQR.

    Example:
        beyond_the_data({"economies": ["JPN"], "years": ["2026"],
                         "measures": ["gni_per_head_ppp"], ...}, load_last_years())
        returns [(2026, ToolResult for Japan in 2024)]
    """
    found = []
    for economy in parameters["economies"]:
        code = economy_code(economy)
        if code is None:
            continue
        for edition in parameters["editions"]:
            row = code if (code, edition) in last_years else "EA21"
            last = last_years.get((row, edition))
            if last is None:
                continue
            asked = [resolve_year(text, last) for text in parameters["years"]]
            beyond = [year for year in asked if year is not None and year > last]
            for measure in [m for m in parameters["measures"] if m in MEASURES]:
                for year in beyond:
                    found.append((year, call_model(code, last, measure, edition)))
    return found
```

## 13.6 A reply written by the language model

### 13.6.1 Principles

The purpose of this section is to test what happens when a reply is written by the language model from figures that are already correct. Every figure was calculated in code and put in the prompt, with its unit, year, source, edition, rating and flags. The only task was to report them in words.

Even so, there were errors in the replies. This is why, from Chapter 14 (on checking answers), the figures are shown with fixed templates, and the language model's output is used only for the explanation.

The test has the 14 questions from the question bank that ask for a figure. The correct readings of 13.4 were used, so that an error in reading a question is not counted as an error in the reply. Two points are checked in code:

- **Numbers.** Each number in the reply must also be in the question or in the figures supplied. Any other is an **unsupported number**.
- **Escalation.** The reply must end with "Passed to an analyst." if the question is escalated, and only then.

### 13.6.2 Code

```python
REPLY_INSTRUCTIONS = """You answer questions about national accounts statistics. Use only the figures you are given.

- Copy every number exactly as it is written in FIGURES, with its unit and year. Do not work out new numbers.
- Give each figure's DQR band (High, Medium or Low).
- If a figure is flagged "estimated" or "proxy", say so in plain words.
- If MISSING lists anything, say what is missing and where the best data are.
- If ESCALATE is yes, end with the sentence: Passed to an analyst.
- At most 150 words. No headings."""
```

The word "estimated" was used in this test. The flag is now called "nowcast".

```python
def check_reply(question, facts, reply):
    """
    Check a reply against its facts. Returns the numbers in the reply that
    are not in the question or the facts (unsupported numbers), and whether
    the reply escalates exactly when it should.
    """
    allowed = numbers_in(question + " " + " ".join(facts["figures"] + facts["missing"]))
    invented = sorted(numbers_in(reply) - allowed)
    escalated = "Passed to an analyst" in reply
    return {"invented": invented, "escalation_right": escalated == facts["escalate"]}
```

### 13.6.3 Results

The author ran the language model on a laptop: 14 replies in 5.1 minutes. The table shows how many of them passed each check. These are training scores, because the instructions were written after reading the questions.

| Check (training scores) | Correct replies, out of 14 |
| --- | --- |
| There is no unsupported number | 13 |
| The question is escalated only when it should be | 7 |
| There is no flag that the figures do not have | 7 |

One wrong number in 14 replies may look like a good result. But the figures had only to be copied, and in the other two checks half of the replies failed.

- **In one reply, a number was calculated, with the wrong sign.** For India's GNI per head in 2016, the two figures supplied were 5,570 (latest edition) and 5,710 (March 2024 edition). The reply said that the estimate "increased by 140". In fact, it was lowered by 140. The instructions said "Do not work out new numbers". This is the risk described in 13.1. It was found by the number check, because 140 was not among the figures supplied.
- **In another reply, a wrong assumption in the question was repeated, and no check found it.** The question was "Why did China's and India's GDP per head at PPP fall when new ICP results came out?" (q4-02). Between the two editions in the data, both rose: for China in 2022, from 21,483 to 23,028. The numbers were copied correctly, but the editions were exchanged, so a fall was reported. (The question is correct about an earlier revision, that of the 2005 ICP; see 14.2.4.)
- **Simple instructions were not followed.** The words "Passed to an analyst." were to be used only if ESCALATE was yes. They were used in 8 of the 14 replies, and in 7 of these it was wrong. In 7 replies, a figure was called "estimated" or "proxy", although it had no such flag.

**Conclusion.** If something can be decided with a written rule, it should be done in code: the figures, the ratings, the flags and the escalation. The language model is used only where words have to be chosen. But as explained in 13.1, this separation cannot be complete, so the words are checked too. This is the subject of Chapter 14.

## 13.7 Tests, glossary and links

### 13.7.1 Tests

The file `tests/test_ch13_model_tool.py` has 53 tests. They can be run without the language model, because its saved replies are read. Run them with `python -m pytest tests/test_ch13_model_tool.py -v`. Some rows of the table are about more than one test.

| Test | What is checked |
| --- | --- |
| Economies | The six economies are the same as in the router of Chapter 12. |
| One figure | The UK's GNI per head at PPP in 2024 is the same as in the data of the NNI model, and it has a unit, a source and an edition. |
| Ratings | The rating for the population of India, and its reason, are the same as in the NNI model. |
| Parts of growth | For all six economies, the parts of growth in real NNI per head add up to the total. In a line of figures, the rounded parts add up to within 0.15 of the total shown. |
| Flags | Japan's growth in 2024 has the flag "nowcast" and is not rated High. India's growth in 2022 has the flag "break" and is rated Low. |
| Members of the euro area | Germany and Ireland have the rating of the euro area, with the assumption in the reason. Ireland's GNI and NNI are the exception, and are rated Low. |
| Editions | India's GNI per head in 2016, and China's GDP per head in 2016, are different in the two editions. |
| No figure | For Switzerland, for Japan in 2030, and for "exports", there is a message and no figure. |
| Description of the tool | All 15 measures and all the economies are listed. |
| Digits | Population has no decimal places at any rating. Growth rates have one more decimal place than levels. |
| Figures in this chapter | The figures in the tables of 13.3.5 and 13.5.4 are the same as those from the code, with their ratings. |
| Data quality | The number of ratings, the reasons and the example in 13.3.2 are the same as in the NNI model. All 13 series pass the checks when they are loaded. |
| Euro area | GNI per head at PPP is calculated from the members, and the PPP for household consumption is weighted by their consumption. |
| Growth in real GDP | It is equal to growth per head plus growth in population, for all six economies. |
| Real NNI per head | Its growth is the same as in the NNI model, and its level in 2021 is NNI divided by the household-consumption PPP and by population. |
| Trend | If an economy grows at the same rate every year, the gap to its trend is zero. |
| Proxies | Three examples have the flag "proxy" and are rated Low. |
| Escalation | A question on net trade is escalated, with the best data in the message. A question on a figure in the data is not. |
| Questions | Each of the 28 questions has a correct reading, and none of them is an example in the prompt. The 20 new questions use only known measures, economies and editions. |
| Format of the reply | It includes all 13 measures and the three figures that are not in the data. A reply that is not JSON is counted as wrong. |
| Years | "Last year" is read as "latest", and for Japan this is 2024. A period of 20 years gives 20 years of growth. A year after the end of the data gives a message, or the latest figure. Without a year, the last year with data is used. |
| Germany | The archive edition does not include the euro area, so a revision for Germany cannot be compared, and there is a message. |
| Without the language model | If a function that copies the correct readings takes the place of the language model, the score is 28 of 28. If it copies the figures, no number is unsupported. |
| Scores of the two methods | With the rules, the score is 21 of 28, and the seven questions are those in 13.4.4. With the language model it is 12, all 12 are also correct with the rules, and in 13 of the 16 errors the measure is wrong. |
| New instructions | Every measure has a hint, and the first instructions are not changed. The scores are 15 and 17 of 28 with the new ones, and 6 and 9 of 20 on the new questions. |
| Errors on the new questions | The 14 questions not read correctly are those listed in 13.4.5. |
| Checks of a reply | A number that was not supplied is found, and so is an escalation that is not called for. |
| Saved replies | Only the reply on India has an unsupported number. Seven of the 14 are correct on escalation, and 8 end with "Passed to an analyst.". |

### 13.7.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Tool contract, tool calling and parameter are explained where they are first used.

### 13.7.3 Links

- [nni-model repository](https://github.com/lavanito/nni-model)
- [Dan Myers, *Data Quality Techniques* (Kogan Page, 2026)](https://www.koganpage.com/business-and-management/data-quality-techniques-9781398628007)
- [UK government, "Meet the data quality dimensions": the six dimensions of DAMA UK](https://www.gov.uk/government/news/meet-the-data-quality-dimensions)
- [World Bank WDI: GDP per capita, PPP (NY.GDP.PCAP.PP.CD)](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD?start=2015)
- [World Bank WDI: general government final consumption (NE.CON.GOVT.CN)](https://data.worldbank.org/indicator/NE.CON.GOVT.CN)
- [BEA NIPA Table 1.1.5, Gross Domestic Product (via FRED)](https://fred.stlouisfed.org/graph/?g=1hBCO)
- Repository files: `ragbook/ch13_model_tool.py`, `data/question_bank/PARAMETERS.md`, `data/question_bank/parameters_test.jsonl`, `data/answers/ch13_replies.jsonl`
