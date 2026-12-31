# Chapter 14 — Checking answers

## 14.1 The purpose of this chapter

The purpose of this chapter is to show how an answer is checked before the user sees it. With this step, a question can be followed from start to finish in the demonstration version of the Governed RAG. The ontology pipeline behind it is explained in Chapter 16. A full-scale production version would extend the principles here (see the tables in Chapter 17).

Now the user can see where the whole answer comes from: the figures from the data, and each sentence of the explanation from a passage.

In plain RAG (retrieval-augmented generation), the language model's output is the answer, and it is not checked. Here, a reply has two parts:

- The **template part** (called `locked_block` in the code) is written in code. It has the figures, the comparisons between them, what each measure means and leaves out, the source, the edition and the data quality rating (DQR). A **template** is a fixed sentence with blanks, such as "[economy], [measure]: [value] in [year]".
- The **explanation** is the language model's output. It gives the reasons, and it is shown only if it passes every check in this chapter.

The data quality rating is in the template part. Therefore, it cannot be changed by the language model. The table compares the two parts.

| Part | How it is made | What is in it | What happens if something is wrong |
| --- | --- | --- | --- |
| Template part | In code | Figures, comparisons, definition lines, corrections of a wrong assumption, source, edition, DQR, flags, escalation | A test fails before the code is used |
| Explanation | By the language model | Reasons, with a passage cited for each sentence | It is tried once more, and then dropped |

In Chapter 13 (on figures from the NNI model), the whole reply was written by the language model, from figures that were correct. There were still errors. In a data business, this is a task for **issue management**, which has four steps: diagnose, formulate options, resolve and track (DAMA International, 2017, pp. 484–486). These steps are followed here.

**Diagnose.** It is not possible to see inside a language model, but the replies suggest why the errors were made:

- **A wrong sign.** A change was calculated, although the instructions said not to.
- **Two editions exchanged.** The user asked why the figures fell, and the reply agreed with the question instead of the figures.
- **Flags and escalations without a reason.** The instructions had the words "estimated", "proxy" and "Passed to an analyst", to be used only in some cases. They were often used in others too.

All three have the same cause: an instruction in a prompt makes the correct output more likely, but does not ensure it (Chapter 2, on a minimal RAG pipeline).

**Formulate options.** Better instructions can help, but errors remain (13.4). Every reply could be read by an expert, but this is slow and costly. Or the language model can be given less to do, and its output checked in code.

**Resolve.** The last option is chosen here. What can be decided with a rule, such as a change, a flag or an escalation, is written in code and tested before it is used. It is only as good as its rules, and one of them was wrong (14.2.4). What is left is the explanation, which no rule can write. It is checked each time, before the user sees it. Some errors will still get through, but they cannot change a figure.

**Track.** Every attempt and every failed check is recorded (Chapter 15, on token cost), so that the checks can be improved.

To remind the reader, a key feature of the Governed RAG is that the passages are chosen and every figure is supplied, with its data quality rating, by fixed rules before the language model is called. The language model's output is used only for an explanation, which is checked. Code is used before and after the language model:

- **Before:** the question is given a route (Chapter 12), the passages are filtered and found (Chapters 3 to 10), and the figures are taken from the NNI model (Chapter 13).
- **After:** the explanation is checked (this chapter), and each step is recorded (Chapter 15).

These are **closed-world checks**: a statement that cannot be matched to the template part or to a passage is counted as false, even if it may be true. This is strict on purpose.

The errors made by a check can be categorised as follows:

- A **miss** is a wrong explanation that is shown.
- A **false alarm** is a correct explanation that is dropped.

With a stricter check there are usually fewer misses and more false alarms (13.1 and the glossary, "False alarm"). Where to set the trade-off depends on the use case. In many business applications, a wrong answer with no sign that it may be wrong costs far more than no answer: it can lead to a wrong decision, while a question left unanswered takes an expert's time. This is why the checks here are strict. In other uses, such as a search through documents under investigation, what is not shown may be just as costly. A product team should decide this for each use.

The rules in this chapter were decided by the author, from proposals and examples by the AI coding assistant.

**The main results.** The checks were tested with 24 questions.

**The figures.** These are in the template part, the part of the reply that is written in code. For 19 of the 24 questions, the user got the figures in this way. The other five could not be answered with a figure from the data. An example is "Why do we adjust for depletion of natural resources in national account measures of output?" (question f-07).

**The explanations.** These are written by the language model, and they were much weaker. The test was run three times. In the first run, no useful explanation passed the checks. In the second and the third, two did.

So in this test, most users would get correct figures, but very few would get an explanation. The reasons are in 14.7 and 14.8.

**Would a larger language model help?** Probably, with the explanations. The one used here is small enough to run on a laptop, and many of its errors are simple ones, such as a missing citation. A larger one may follow the instructions better. This was not tested with the checks in this chapter.

This led to a wider question: if a language model is very capable and has good data, are written rules still needed? Six large language models, each from a different company, were asked five times how much of the growth in Japan's real net national income per head from 2000 to 2023 is due to growth in real GDP per head. They all had the same data. In 10 of the 30 answers there was no figure, and in the other 20 it was between 14% and 151%. With the author's written rules, it was about 223% in 29 of the 30. The rules did not help everywhere: on two other questions, the answers were no closer to each other. The results are in `data/outcome_test/round-3/RESULTS.md`.

The reason is that, without agreement on a rule, more than one answer can be valid, and a better language model cannot settle which one to use. So a larger language model may write a better explanation, but the rules are still needed.

The main sections of this chapter are:

1. **The template part** (14.2): what is written in code, and how large a change is.
2. **Numbers** (14.3): each number in the explanation must be in the question, the template part or a passage.
3. **Direction words** (14.4), such as "rose" and "fell": they are not allowed in the explanation.
4. **Citations** (14.5): each sentence must cite a passage that supports it.
5. **One retry** (14.6): what happens if an explanation fails.
6. **Results** (14.7 and 14.8): three runs with the same 24 questions, and what the demonstration version was useful for.

**Code file:** `ragbook/ch14_answer_checks.py`

## 14.2 The template part

### 14.2.1 Principles

The template part always comes first, and it cannot be changed by the language model. It has up to seven parts, in this order:

1. **The nearest measure:** a sentence that is shown if the exact measure asked for is not in the data.
2. **False-premise correction:** shown if the question assumes a rise or a fall, and the figures show the opposite.
3. **Figures,** as in Chapter 13, with the data quality rating and its reason.
4. **Comparisons,** calculated from the figures.
5. **Missing:** what is not in the data, and where the best data are.
6. **What the measures mean:** a definition line for each measure.
7. **Escalation:** shown only if the question is passed to an analyst.

**Definition lines.** A user may read a correct figure and still misunderstand it. Therefore, each measure has a short text, approved by the author, on what it means and, for all but one, what it leaves out. The ids of the passages with the definition follow (if the corpus has any). For example, for 12 of the 15 measures the user is told that they leave out "unpaid work at home, such as caring, cooking and cleaning, most of it done by women" (women do 76.2 per cent of the hours of unpaid care work; ILO 2018).

**Edition.** The date of the edition is the date of the release that was used. It is not the date when the figure was last revised. A figure in the edition of October 2026 may not have changed for ten years.

**Every figure has two dates:** the year it describes, and the edition it comes from. For example, India's GNI per head at PPP for 2016 is about 5,710 international dollars in the edition of March 2024, and about 5,570 in the edition of October 2026. Data stored with both dates are called **bitemporal**. Without the second date, it would not be possible to say what was known when a decision was made, or why an answer has changed.

In the demonstration version, there are only two editions and one figure a year. In a full-scale production version, time is one of the most complex parts of the design:

- **Every edition is kept,** so that an old answer can be rebuilt, for example for an audit.
- **The data do not end in the same year** for every economy and measure. This is the ragged edge (12.5.6).
- **The basis changes:** a new base year, or a new round of price comparisons for PPPs, makes a break in the series (13.5).
- **Frequencies differ:** annual, quarterly and monthly figures must not be mixed.
- **The rules have dates too.** Definitions and rating rules change, so the version in use has to be recorded with each answer.

**How large is a change?**

**The question.** A user wants to know if a change is large. If it is no larger than a usual revision, it may be only noise in the data. So each change is compared with past revisions to help give an answer.

**The data.** Every figure in both editions was compared. There are 778 revisions, for five economies (the euro area is not in the older edition), and 506 of them are upward. A change below 0.005 is shown as 0.00, so it is not counted as a revision, and the reply says "unchanged".

**The method.** Different types of revision may follow different distributions, so no distribution is assumed, such as the normal distribution. Instead, the limits are percentiles of the revisions themselves. Statisticians call this a **non-parametric** method. The third in the middle, from the 33rd to the 67th percentile, is called small. The sixth at each end, together another third, is called large. The rest is medium. These are the **size bands**. The table shows their limits.

| Size | Percentiles of the revisions | Change (log points, or percentage points for rates and shares) |
| --- | --- | --- |
| Large | below the 16.5th or above the 83.5th | below −0.24 or above 1.72 |
| Medium | in between | −0.24 to −0.01, and 0.68 to 1.72 |
| Small | 33rd to 67th, inclusive | −0.01 to 0.68 |

**How to read it.** Most revisions are upward, so the limits are not the same for a rise and a fall: a fall of 0.3 log points is large, and a rise of 0.3 is small. In the reply, the size is given in brackets, for example "revised down (a large revision, which happens about one third of the time)". For a change over time or a difference between economies, the words are "a large change: about one third of revisions are this large".

**The limits of the method.** All the measures are taken together. Of the revisions to growth in real GDP, only 4% are large; for real NNI per head, it is 63%. The same limits are also used for changes over many years, where a fall of 0.3 is very little. In a full-scale production version, there should be separate limits for each type of measure, and for revisions, changes over time and differences between economies.

**Ahead and behind.** Two economies are compared by the ratio of their figures, not by the difference in dollars. For example, GNI per head at PPP in the United Kingdom was 12,970 international dollars below the United States in 2007, and 23,050 below in 2024. It looks as if the gap has almost doubled. But the ratio is nearly the same, 73.2% and 73.0%, because prices and incomes rose in both. The ratio is given in log points too, the unit used for growth.

**Wrong assumptions in a question.** A user may ask why a figure fell when it rose. If the reply does not mention this, the user will take the assumption as confirmed. Therefore, the direction words in the question are compared with the figures:

- "fallen behind" is compared with the comparisons between economies;
- "fell" is compared with the changes over time and between editions.

If they disagree, the reply opens with a **false-premise correction**. When only two editions can be compared, the user is also told that an earlier revision may have gone the other way, because the older of the two editions is from March 2024.

### 14.2.2 Code

```python
# The size of a change: every non-zero revision between the two editions, pooled
# in one unit (log points for levels, percentage points for rates and shares)
# and divided into three groups of about the same number. The same limits are
# used for changes over time and for gaps between economies. They are written
# by tools/build_revision_bands.py.
BANDS_FILE = DATA_FOLDER / "series" / "revision_bands.csv"
ZERO = 0.005        # a smaller change shows as 0.00, so it counts as no change
SIZE_NOTE = "which happens about one third of the time"
SIZE_NOTE_OTHER = "about one third of revisions are this large"


def load_size_cuts(file_path=BANDS_FILE):
    """
    The four cuts, in order: the 16.5th, 33rd, 67th and 83.5th percentiles of
    the non-zero revisions.

    Example:
        load_size_cuts() returns [-0.24, -0.01, 0.68, 1.72] (rounded here)
    """
    with open(file_path, encoding="utf-8") as file:
        return [float(row["value"]) for row in csv.DictReader(file)]


SIZE_CUTS = load_size_cuts()
```

```python
def direction(change):
    """
    "up", "down" or "none": a change smaller than ZERO is none.

    Example:
        direction(-0.3) returns "down"
    """
    if abs(change) < ZERO:
        return "none"
    return "up" if change > 0 else "down"


def size(change, cuts=None):
    """
    "large", "medium" or "small": where a change falls among the revisions.
    Large below the 16.5th percentile or above the 83.5th; small from the
    33rd to the 67th, inclusive; medium in between.

    Example:
        size(-2.48) returns "large"
    """
    low_large, low_small, high_small, high_large = cuts or SIZE_CUTS
    if change < low_large or change > high_large:
        return "large"
    if low_small <= change <= high_small:
        return "small"
    return "medium"


def size_note(change, noun):
    """
    The size of a change over time or a gap, for the end of its brackets.

    Example:
        size_note(-31.2, "gap") returns "a large gap: about one third of revisions are this large"
    """
    return f"a {size(change)} {noun}: {SIZE_NOTE_OTHER}"


def sized(word, change, noun):
    """
    A direction word with the size of the change in brackets. For a revision
    the note gives how often a revision is that size; for a change over time
    or a gap, the size is still measured against revisions.

    Example:
        sized("revised down", -2.48, "revision")
        returns "revised down (a large revision, which happens about one third of the time)"
    """
    note = SIZE_NOTE if noun == "revision" else SIZE_NOTE_OTHER
    joiner = ", " if noun == "revision" else ": "
    return f"{word} (a {size(change)} {noun}{joiner}{note})"
```

```python
def premise_line(question, found):
    """
    The line that opens the locked block when the question assumes a
    direction that the figures contradict. A comparison
    between economies ("fallen behind") is checked against the calculated
    comparisons between economies; a change ("fell") against changes over
    time and between editions.

    Example:
        premise_line("Why did China's GDP per head fall ...?", [{"kind": "time", "direction": "up", ...}])
        returns "The question assumes a fall; the figures show a rise."
    """
    text = question.lower()
    compare = assumed(text, COMPARE_DOWN, COMPARE_UP)
    text = COMPARE_UP.sub(" ", COMPARE_DOWN.sub(" ", text))
    change = assumed(text, CHANGE_DOWN, CHANGE_UP)
    between_ways = {i["direction"] for i in found if i["kind"] in ("gap", "level")}
    change_ways = {i["direction"] for i in found if i["kind"] in ("time", "revision", "growth")}
    if compare == "down" and "down" not in between_ways and "up" in between_ways:
        return "The question assumes it fell behind; the figures show it gained ground or is ahead."
    if compare == "up" and "up" not in between_ways and "down" in between_ways:
        return "The question assumes it caught up or is ahead; the figures show it lost ground or is behind."
    if change and change_ways and {i["kind"] for i in found if i["kind"] in ("time", "growth")} == set():
        # Only a comparison of editions: it says nothing about earlier revisions.
        return EARLIER_REVISION[change] if change not in change_ways and change_ways != {"none"} else None
    if change == "down" and "down" not in change_ways and "up" in change_ways:
        return "The question assumes a fall; the figures show a rise."
    if change == "up" and "up" not in change_ways and "down" in change_ways:
        return "The question assumes a rise; the figures show a fall."
    return None
```

### 14.2.3 Annotations

- `direction` gives a direction to any change of 0.005 or more, and `size` places it among the revisions. A change of −0.3 log points is "down" and large; a rise of 0.3 is small.
- `load_size_cuts` reads the four limits from `data/series/revision_bands.csv`. They are calculated by `tools/build_revision_bands.py` from every revision in the NNI model (`data/series/revisions.csv`). A test checks that each size has about a third of the revisions.
- `premise_line` removes comparison phrases from the question before it looks for words on a change. Without that step, "Has the United Kingdom fallen behind?" would be read as a fall in the United Kingdom's figure, but both figures rose.
- If a question compares editions, there is no comparison with economies in the older edition. Such a question is about editions, not about one economy against another.

### 14.2.4 Results

Three examples show what the user sees. The first is a question that seems to have a wrong assumption: "Why did China's and India's GDP per head at PPP fall when new ICP results came out?" (question q4-02). The ICP is the International Comparison Program, in which prices are compared across countries. Between the two editions in the data, both figures rose. The template part starts as follows (some lines are left out):

```text
The question assumes a fall. The figures rose between the two editions in the data, but an earlier revision may have lowered them: see the passages.

Comparisons (calculated from the figures)
- China, GDP per head at purchasing power parities, 2022: revised up (a large revision, which happens about one third of the time), from about 21483 (edition WDI 2024-03) to about 23028 (edition WDI 2026-10-08; PWT 11.0); a change of about 1546, about 6.9 log points.
- India, GDP per head at purchasing power parities, 2022: revised up (a large revision, which happens about one third of the time), from about 8400 (edition WDI 2024-03) to about 8941 (edition WDI 2026-10-08; PWT 11.0); a change of about 541, about 6.2 log points.
```

**A rule in code can be wrong too.** At first, the correction was: "The question assumes a fall; the figures show a rise". But the user was correct. The question is about the 2005 ICP, when both figures did fall: China's from $6,757 to $4,088, and India's from $3,453 to $2,222 (Deaton, in a World Bank volume of 2013, with id wb13-deaton-revision; ids are explained in Chapter 2). Two editions from 2024 and 2026 cannot show what happened in an earlier revision. The error was found when the reply was compared with the expected answer in the question bank. No automated test had found it. The user is now told about the earlier revision, and the passage is quoted.

The second example is "Has the United Kingdom fallen behind the United States since 2007?" (question q5-02). A yes or no would hide how small the change is. In the template part, the user sees both years and the change:

```text
- The United Kingdom against the United States, GNI per head at purchasing power parities: in 2007 the United Kingdom was behind the United States (-31.2 log points, 73.2% of its level; a large gap: about one third of revisions are this large); in 2024 the United Kingdom was behind the United States (-31.5 log points, 73.0% of its level; a large gap: about one third of revisions are this large): the United Kingdom lost ground (-0.3 log points; a large change: about one third of revisions are this large).
```

The United Kingdom was already behind in 2007, and the ratio has hardly moved. It is called "a large change" only because it is compared with revisions (14.2.1).

The third example is the revision of India's GNI per head for 2016, from 5,710 to 5,570 international dollars. In Chapter 13, the language model's reply was that it "increased by 140". In the template part, it is "revised down", with the size and both figures. The sign comes from a subtraction in code, and a test checks it.

## 14.3 Numbers

### 14.3.1 Principles

The purpose of this check is to find an **unsupported number**: a number in the explanation that is not in the question, the template part or a passage given. The main differences are calculated in code before the language model is called, so there is little reason for a new number. This is the number check of Chapter 13, used here for the explanation only.

The check does not show that a number is used correctly. If the figures of two years are exchanged, both numbers are still in the template part, and the check is passed.

Passage ids are removed before the numbers are read: "[esa10-8.94]" contains 10 and 8.94, which are not figures.

### 14.3.2 Code

```python
def invented_numbers(explanation, allowed_text):
    """
    The numbers in an explanation that are not in the allowed text (the
    question, the locked block and the passages given). Passage ids in
    square brackets are left out first, so "[esa10-8.94]" is not a number.

    Example:
        invented_numbers("It fell by 140 [esa10-8.94].", "5710 and 5570")
        returns ["140"]
    """
    return sorted(numbers_in(BRACKETS.sub(" ", explanation)) - numbers_in(allowed_text))
```

### 14.3.3 Annotations

- The check compares the digits as they are written, so the same number written in another way is counted as new. In the first run, the ratio of India to China was "65.9% of its level" in the template part, and "0.659" in the explanation (question f-01). The value was correct, but it failed the check.
- The check does not prevent numbers from being repeated, if they are in the template part. This was done in eight of 21 explanations, although the instructions say "Do not repeat figures".

## 14.4 Direction words

### 14.4.1 Principles

A **direction word** states a change or a comparison: rose, fell, higher, lower, ahead, behind. Like a ranking, it is **maths in words** (13.1): no number is written, but a calculation has been made. "The economy fell behind" means that a ratio was worked out for two years, and that it went down.

An explanation can have only correct numbers and still state the wrong direction, as in one reply in Chapter 13. This cannot be found by the number check. Therefore, there is a separate rule: **no direction words are allowed in the explanation.** Every direction is stated in the template part, and the explanation gives only the reasons.

A less strict rule would be to compare each direction word with the figures. This is difficult in ordinary English. The table shows ten reasons why.

| # | Difficulty | Example |
| --- | --- | --- |
| 1 | Negation | "Neither fell" contains "fell" and means the opposite. |
| 2 | Reference | "It rose", "and India too": which economy, which measure? |
| 3 | Direction without the usual verbs | slowdown, recovery, catch-up, shortfall, narrowed, widened, outpaced, lagged |
| 4 | Growth against level | "Growth fell" while the level still rose. |
| 5 | Sign against meaning | A deficit that fell is an improvement; an income gap can become "less negative". |
| 6 | Basis | The ratio, log points and dollars can give different answers (14.2.1). |
| 7 | Size | When does a change count as a change? (the size bands, 14.2.1) |
| 8 | Time against edition | "Revised down" compares editions; "fell" compares years. |
| 9 | The question's premise | A question asks why figures fell; they fell in 2005 and rose between the two editions in the data. |
| 10 | Hedges and quantifiers | "broadly flat", "slightly", "most economies" |

A language model could be used for this check, but its output would then have to be checked too.

No list of words can include all ten. Therefore, there will be misses (a wrong direction that the user sees) and false alarms (a correct sentence that is dropped, because it has a word from the list). With a longer list there are fewer misses and more false alarms. Both are reported, because one without the other is misleading.

Two more groups of words are not allowed in the explanation:

- **Words on data quality, flags and escalation.** These are decided by rules, and only the template part states them. Otherwise, a figure rated Low could be described as reliable.
- **Remarks on the passages,** such as "the passage does not say". If the reason is not in the passages, the language model is asked to write only: "No explanation is available from the passages." In this chapter, this is called **the fixed sentence**.

### 14.4.2 Code

```python
DIRECTION_WORDS = re.compile(
    r"\b(rose|rise|rises|rising|risen|fell|fall|falls|falling|fallen|grew|grows|growing|grown|"
    r"increas\w*|decreas\w*|declin\w*|dropp?\w*|higher|lower|highest|lowest|ahead|behind|"
    r"faster|slower|slow\w*|narrow\w*|widen\w*|outpac\w*|lagg?\w*|recover\w*|improv\w*|"
    r"wors\w*|shr[iau]nk\w*|surg\w*|jump\w*|plung\w*|soar\w*|"
    r"caught up|catch up|catching up|lost ground|gained ground|revised up|revised down)\b")

# Words for flags, data quality and escalation, which only the locked block may state.
CODE_WORDS = re.compile(r"\b(passed to an analyst|dqr|data quality|proxy|stand-in|estimated|nowcast|flagg?\w*)\b")

# Remarks about the passages themselves are not allowed: when the passages do
# not explain a point, the reply should be NO_EXPLANATION only.
PASSAGE_TALK = re.compile(r"\b(passages?|the text|provided)\b")
NO_EXPLANATION = "No explanation is available from the passages."
```

### 14.4.3 Annotations

- `\w*` after a stem catches every ending: "increas\w*" matches increase, increased and increasing.
- **Known misses.** "More than" and "above the trend" are not found. Rankings are not found either: "The US ranks first and Japan last" passes both this check and the number check (13.1). "Up" and "down" are left out of the list on purpose, because "made up of" and "broken down" are common in the passages.
- **A known false alarm.** "Neither fell" fails the check, although it says that nothing fell.
- "Estimated" is not allowed, because in Chapter 13 it was used by the language model for a flag that did not exist. An explanation that quotes a passage about estimates also fails.

### 14.4.4 Results

In the first run (14.7), direction words were found in four explanations. In three of them, the direction was correct: for example, "the figures show a rise, not a fall" (question q4-02). In the fourth, it was stated that the UK "has not fallen behind" the US (question q5-02). By the size bands (14.2.1), that is wrong, but the change is very small (14.2.4).

The list of words also has a gap. The explanation for question q4-02 goes on to say that the revision "reduces the estimated GDP per head". This is correct for the results of 2005 (14.2.4). But "reduces" is not in the list, so a wrong direction with this word would not be found either.

Therefore, this rule gives more false alarms than true ones here. It is kept because a wrong direction would be a serious error, and because no information is lost: the direction is in the template part. All four explanations also failed the citation check.

*Demonstration version note: direction words are not allowed in the explanation, because they cannot be checked reliably. In a full-scale production version, the misses and false alarms of this check should be measured, the dropped explanations should be read by rule or by sample, and one person should be responsible for the size bands. Even then, some errors will remain.*

## 14.5 Citations, support and miscitation

### 14.5.1 Principles

The purpose of this section is to check that each sentence can be traced to a passage. In Chapter 11 (on prompts and settings), the language model was asked to put a passage id after each sentence. This was often not done. In the 32 full replies (with the limit of 800 tokens), 122 of 262 sentences (47%) have no citation, and only three replies have one in every sentence. In one reply, the id does not exist: "esa10-11.2.7" instead of "esa10-11.27".

Why is the rule not followed? It is not for lack of tokens: with twice the limit, the share is the same. The length of the reply seems to matter more. In the short replies, only 9% of the sentences have no citation. A larger language model may follow the rule better; this was not tested.

Each sentence of the explanation is checked in five ways:

- **Cited:** it has a passage id in square brackets.
- **Given:** the id is one of the passages that were sent to the language model.
- **Supported:** at least 20% of its search words (Chapter 3, on keyword search) are also in the passage. This share is the **word overlap**.
- **Not miscited:** no other passage has a word overlap that is higher by 20 percentage points or more. In a **miscitation**, the sentence may be true, but a user who opens the passage will not find it there.
- **Defining passage first:** for a definition question, the first sentence must cite the **defining passage**, which is the one linked to the concept in the knowledge graph (Chapter 16) by the relation `defined_in`.

A scope note (Chapter 11) was added for this book and is not part of the source. Therefore, it is not counted: a sentence must be supported by the text of the passage.

**Can the word overlap be trusted?** To test it, the author judged 20 sentences, drawn at random from the replies of Chapter 11, without seeing the word overlap. In a first round, there was one question for each sentence, and 16 of the 20 were marked as supported. The other four were true to their passage, but did not fully answer the question. One judgement could not show this. Therefore, the author judged all 20 again with two questions: does the passage support the sentence, and does the sentence help to answer the question? One more sentence was then marked down, after a discussion.

The table shows the second round.

| Question for the author | Yes (out of 20) | In part | No |
| --- | --- | --- | --- |
| Does the passage support the sentence? | 19 | 1 | 0 |
| Does the sentence help to answer the question? | 14 | 3 | 3 |

**The two questions have different results.** On support, the result is good: 19 of the 20 sentences are supported by the passage that they cite, and one is supported in part. On answering the question, it is weaker: 14 sentences do so, three do so in part, and three do not.

For example, one question was "What are the terms of trade?" (question q2-06). One sentence in the reply says that a manual on purchasing power parities does not define the terms of trade. This is true, and the passage supports it, but it does not help the reader. A citation check cannot find this kind of error, because it only compares a sentence with its passage.

The table below shows the errors seen in the replies of Chapter 11, and what is done about each. As a reminder, a **gold passage** is a passage that states all or part of the expected answer to a question. The gold passages were chosen by a person for each question, so that it is possible to check if the search finds them (Chapter 10, on measuring how good a search is).

| Error | Example | What is done |
| --- | --- | --- |
| A gold passage is not found | One of two gold passages for "What does the depletion of natural resources in the national accounts include?" (q2-03) | The defining passages are looked up in the knowledge graph. If there is none, the corpus has a gap to fill |
| Miscitation | A sentence on why market exchange rates are not used cites paragraph 1.17 of the PPP manual, but its words are in paragraph 1.13 (q2-09) | The word overlap is measured with every passage given |
| A claim made by the language model | Double deflation is said to "reflect true volume growth", which is not in the passage (q2-26) | The sentence fails if its word overlap is low. After one retry, the explanation is dropped |
| Remarks about the passages | "The passage does not define…" | Not allowed; the fixed sentence is used instead |
| Supported only by a scope note | A sentence on how US practice differs, in the reply on real gross domestic income (q2-25) | Scope notes are not counted, but this example still passes the check |
| True, but does not answer the question | The sentence on the terms of trade above (q2-06) | The first sentence must cite the defining passage |

### 14.5.2 Code

```python
def overlap(sentence, passage):
    """
    The share of a sentence's search words that are in a passage's text.
    Citations are left out first. Scope notes are not counted: they were
    added for this book and are not part of the source.

    Example:
        overlap("PPPs are statistical constructs [ppp23-1.31].", ppp23-1.31) returns 1.0
    """
    words = set(search_words(BRACKETS.sub(" ", sentence)))
    if not words:
        return 0.0
    return len(words & set(search_words(passage["text"]))) / len(words)
```

```python
# Abbreviations whose full stops do not end a sentence.
ABBREVIATIONS = re.compile(r"\b(i\.e\.|e\.g\.)")


def explanation_sentences(text):
    """
    Split an explanation into sentences. An id goes after its sentence, but if
    a reply starts with an id, every id is read as belonging to the sentence
    after it. "i.e." and "e.g." do not end a sentence.

    Example:
        explanation_sentences("[a-1] GDP is output. [b-2] GNI is income.")
        returns ["[a-1] GDP is output.", "[b-2] GNI is income."]
    """
    kept = ABBREVIATIONS.sub(lambda match: match.group(1).replace(".", "\x00"), text.strip())
    if kept.startswith("["):
        pieces = [piece.strip() for piece in SENTENCE_END.split(kept) if piece.strip()]
    else:
        pieces = sentences(kept)
    return [piece.replace("\x00", ".") for piece in pieces]
```

```python
def check_sentences(text, evidence, must_cite_first=()):
    """
    Check each sentence's citations against the passages given (evidence):
    a sentence with no id, an id not given, a sentence its passage does not
    support, a sentence whose words are in another passage given (miscited),
    and, for definition questions, a first sentence that does not cite the
    defining passage. Returns a list of problems in plain words.

    Example:
        check_sentences("GDI is income.", evidence)
        returns ["Sentence 1 has no passage id: 'GDI is income.'"]
    """
    by_id = {p["id"]: p for p in evidence}
    same_letters = {i.lower(): i for i in by_id}      # ids compared without capitals
    problems = []
    for number, sentence in enumerate(explanation_sentences(text), 1):
        ids = [same_letters.get(i.lower(), i) for i in cited_ids(sentence)]
        if not ids:
            problems.append(f"Sentence {number} has no passage id: '{sentence}'")
            continue
        unknown = [i for i in ids if i not in by_id]
        if unknown:
            problems.append(f"Sentence {number} cites {', '.join(unknown)}, which you were not given.")
            continue
        best_cited = max(overlap(sentence, by_id[i]) for i in ids)
        if best_cited < SUPPORT_MIN:
            problems.append(f"Sentence {number} is not supported by the passage it cites: '{sentence}'")
        others = [(overlap(sentence, p), p["id"]) for p in evidence if p["id"] not in ids]
        if others:
            share, better = max(others)
            if share >= best_cited + MISCITED_BY:
                problems.append(f"Sentence {number} cites {', '.join(ids)}, but its words are in "
                                f"{better}: cite {better} if that is the source.")
        if number == 1 and must_cite_first and not set(ids) & set(must_cite_first):
            problems.append(f"Sentence 1 must cite the defining passage: {', '.join(must_cite_first)}.")
    return problems
```

### 14.5.3 Annotations

- The problems are written as full sentences, because they are sent to the language model as they are for the retry (14.6).
- If an id is unknown, the other checks are not made for that sentence, because there is no passage to compare it with.
- The two limits, `SUPPORT_MIN` and `MISCITED_BY`, are both 0.2. They were chosen after reading the author's 20 judgements.

### 14.5.4 Results

The 32 full replies of Chapter 11 were checked with these rules, without running the language model again. **Only one passes:** the reply to "What is a price level index?" (question q2-10). A reply fails if one sentence fails, and these replies have about eight sentences each. In five of them, only one sentence has no citation.

**What does this mean for the design?** With these rules, almost none of the full replies could be shown to a user. The solution is not to make the rules weaker, but to depend less on the language model:

- **The answer does not depend on the explanation.** The figures, comparisons and sources are written by code in the template part, and are always shown.
- **The explanation is short,** at most 120 words, so there are fewer sentences that can fail.
- **If the explanation fails, it is tried once more.** If it fails again, it is not shown, and the user is told why.

Section 14.6 shows how this is done, and 14.7 and 14.8 how well it worked.

**The word overlap and the author's judgements.** The check and the author agree on 16 of the 20 sentences. There are three false alarms (supported, but the check fails) and one miss (only partly supported, but the check passes). This is a training score, because the two limits (14.5.3) were chosen after reading these sentences. The table shows the four.

| Question | Support, by the author | The check | Why they differ |
| --- | --- | --- | --- |
| "Why not compare GDP across countries with market exchange rates?" (q2-09) | Yes | Fails: miscitation. The word overlap is 0.15 with the passage cited (ppp23-1.17) and 0.65 with another (ppp23-1.13) | The sentence is true, but its words are in the other passage |
| "Why can GDP mislead for economies with large multinational companies?" (q2-23) | Yes | Fails: miscitation. The word overlap is 0.05 with the passage cited, from the Irish statistics office, and 0.59 with another (sna25-23.68) | The sentence is about the 2025 SNA, but the Irish statistics office is cited |
| "What is real gross domestic income, and how does it lead to real national income?" (q2-25) | In part | Passes: the word overlap is 0.43 | Its support comes from a scope note, but many of its words are also in the passage |
| "Does double deflation stop service firms' price rises being counted as output growth?" (q2-26) | Yes | Fails: the word overlap is 0.15 | Double deflation is defined in the passage, but "true volume growth" is not mentioned |

In two of the three false alarms, the sentence is true, but another passage would have been the better one to cite.

*Demonstration version note: support is measured by word overlap. A claim that uses the words of the passage, but goes further than the passage, is not found. In a full-scale production version, this check should be compared with experts' judgements, and a sample of what passes should be read.*

## 14.6 Evidence, one retry and the fall-back

### 14.6.1 Principles

**The passages are chosen in code.** Only the passages sent to the language model may be used in the explanation. There are at most five, after the licence filter (Chapter 8, on filters), in this order:

1. The passages that define the concepts mentioned in the question (the relation `defined_in` in the knowledge graph).
2. For questions answered from passages (route R4), the first three from the keyword search with BM25 (Chapter 3).
3. The passages that define the measures in the template part (`data/definitions.csv`).

Therefore, there is almost always a passage to cite, even for a question about figures only. The exception is the what-if question ("What if the yen had been 10% weaker against the dollar in 2024?", question q7-01), which has no measure in the template part. No passage was given, and the reply was the fixed sentence.

**Lookup questions (question type Q1) have no explanation.** Such a question asks for one figure, and it is answered fully by the template part.

**One retry, then the fall-back.** If an explanation fails a check, the language model is called once more, with a list of the problems in plain words. This is the **retry**. If the second explanation fails too, it is dropped. The user then sees the template part with this message, which is the **fall-back**:

"The written explanation came from a language model and did not pass our quality checks, so it is not shown. Please contact our analyst if you want to know more."

*Demonstration version note: here, no analyst receives the question. In a full-scale production version, the user could ask for a better explanation, and the question would be sent to a named analyst.*

There is only one retry. Each further call would take more time and tokens (Chapter 15, on token cost), and in the first run only one of the 15 retries passed (14.7.2).

A question is not escalated because a check has failed. Escalation is decided only by the escalation rule, from the data. Every attempt is recorded, so that the failures can be read later (Chapter 15).

Why is the whole explanation dropped, and not only the sentence that fails? The other sentences often depend on that sentence ("This method…"), and the user does not know that something is missing.

### 14.6.2 Code

```python
EXPLAIN_INSTRUCTIONS = """You explain answers about national accounts statistics. The figures, the comparisons between them, what each measure means, and the data quality are already given under LOCKED BLOCK. Explain why, using only the passages under PASSAGES.

- Put the id of the passage each sentence comes from in square brackets at the end of the sentence, before the full stop. Every sentence needs one. Example, with a made-up id: Gross national income is the total primary income received by residents [example-1.1]. Use only the ids under PASSAGES.
- Do not repeat figures or work out numbers.
- Do not use words for direction or comparison, such as rose, fell, grew, higher, lower, increase, decrease, ahead, behind, faster, slower, narrowed or widened. The locked block states every direction.
- Do not write about data quality, flags, estimates or proxies, and do not pass the question to an analyst. The locked block does that.
- Do not comment on the passages themselves. If they do not explain the point, write only: No explanation is available from the passages.
- At most 120 words. No headings."""
```

```python
def explain(question, question_class, locked, evidence, must_cite_first, ask):
    """
    Ask for an explanation, check it, retry once if it fails, and drop it if
    the retry fails too. Lookups (class Q1) get no explanation. Returns the
    status, the text shown, and every attempt.
    """
    if question_class == "Q1":
        return {"status": "lookup", "shown": None, "attempts": []}
    messages = explanation_messages(question, locked, evidence, must_cite_first)
    attempts = []
    for attempt in (1, 2):
        reply = ask(messages, EXPLAIN_SETTINGS)
        checks = check_explanation(reply["answer"], question, locked, evidence, must_cite_first)
        attempts.append({"reply": reply["answer"], "checks": checks,
                         "prompt_tokens": reply["prompt_tokens"],
                         "reply_tokens": reply["reply_tokens"], "seconds": reply["seconds"]})
        if passed(checks):
            status = "passed" if attempt == 1 else "passed on retry"
            return {"status": status, "shown": reply["answer"], "attempts": attempts}
        messages = retry_messages(messages, reply["answer"], problems_in_words(checks))
    return {"status": "dropped", "shown": None, "attempts": attempts}
```

### 14.6.3 Annotations

- `ask` is the function that calls the language model. It is an input, so that fixed replies can be used in the tests, and Ollama on the laptop (`ask_model_with_details`, Chapter 11).
- For the retry, the first explanation and its problems are added to the same conversation. Therefore, the language model is given what it wrote and why it failed.
- With a language model, the output can differ from one run to the next, even with the same settings. In the Governed RAG, this can change only the explanation. The figures, sources, data quality ratings and definitions come from code, and are the same each time.

### 14.6.4 The nearest measure

Sometimes the measure asked for is not in the data, but one close to it is. For example, three of the author's new questions are about real GDP per head, or about revisions to the level of GDP. The author chose the nearest measures: GDP per head at PPP, and revisions to growth in real GDP. The user has to be told that this is not the measure asked for.

The template part now has a sentence for this: "The exact measure asked for is not in the data. The nearest one is shown instead: …". It was added after the runs below, so it is not in the saved replies, but it is shown if these questions are asked again.

*Demonstration version note: the nearest measure was chosen in advance by the author. In a full-scale production version, it would be found by semantic search, and the user would also be told how near it is.*

## 14.7 Results

### 14.7.1 The run

The purpose of this test is to see how many explanations pass the checks, on known questions and on new ones. There are 24 questions:

- **14 known questions** from the question bank. The checks were written after reading the replies to them, so this is a training score.
- **10 new questions,** written by the author. The AI coding assistant did not see them until the checks had been saved (commit `9b1e82e`, 14 November 2026), so this is a fair score. Three are comparisons, three are about revisions, three ask "why", and one asks for a single figure.

The author ran a small language model (qwen3:4b-instruct, temperature 0) on a laptop. The run took 30.9 minutes. This is about a minute and a half for each of the 21 questions with an explanation, and about three minutes for the slowest. A user would not want to wait so long. But almost all of this time is for the explanation: the steps in Python take less than a tenth of a second for all 24 questions (Chapter 15). Therefore, the figures can be shown at once, and the explanation later.

In this first run, an earlier rule for the size of a change was used, with the words "about the same" for small changes.

The command is `python -m ragbook.ch14_answer_checks --explain`, and the replies are saved in `data/answers/ch14_explanations.jsonl`.

### 14.7.2 Results

**No explanation with any content passed.** In the table, "passed" means that the reply was only the fixed sentence, so the user learns nothing from it. The three questions that ask for a single figure get no explanation.

| Questions | Number of questions | No explanation asked for | Passed | Passed on retry | Dropped | Explanations shown, other than the fixed sentence |
| --- | --- | --- | --- | --- | --- | --- |
| Known questions (training) | 14 | 2 | 2 | 0 | 10 | 0 |
| New questions (fair) | 10 | 1 | 4 | 1 | 4 | 0 |

Of 21 first explanations, 15 failed. The retry changed the result in only one case, and that reply was the fixed sentence too. So no wrong explanation was shown, but no useful one either. Some explanations failed because of false alarms in the checks (14.7.3).

**Errors found in the 21 explanations.** Seven explanations are only the fixed sentence. The others have one or more of these errors, in the first reply or the second:

| Error | Explanations (out of 21) | Is it a real error? |
| --- | --- | --- |
| Figures repeated from the template part | 8 | Yes, this is against the instructions |
| All passage ids together at the end | 6 | Yes, the sentences before have no citation |
| Fixed sentence added after other sentences | 6 | Yes, it should be used alone |
| Id before its sentence, not after it | 5 | No, a false alarm of the check |
| Direction word used | 4 | In one only (14.4.4) |
| Id of a passage that was not given | 3 | Yes, for example, a misspelt id |
| Template part cited instead of a passage | 2 | Yes, only passages can be cited |

One explanation (question f-06) is counted twice: the first reply had errors, and the second was only the fixed sentence. The most common error is to repeat the figures instead of explaining them. Most of the others are about the form of the citation.

Three of the explanations for the new questions were nearly good enough:

- **"Why do we adjust for depletion of natural resources in national account measures of output?" (question f-07).** An id was misspelt: "sn25" instead of "sna25".
- **"Why is the modified Net National Income concept important for Ireland?" (question f-08).** This was mostly an error in the check. The ids were before the sentences, not after them, and "i.e." was read as the end of a sentence.
- **"Why is it important to adjust for PPP when comparing national income per head?" (question f-09).** One sentence had no citation.

Therefore, the check was corrected (14.8).

### 14.7.3 What this shows

- **The figures do not depend on the explanation.** If it is dropped, the user still has the figures, with their source and data quality rating.
- **A small language model repeats more than it explains.** With the figures and up to five passages, it repeated the figures or wrote the fixed sentence. A larger one may do better; this was not tested here (see "Would a larger language model help?" in 14.1).
- **The checks have errors too.** Some good sentences were dropped. In a full-scale production version, false alarms and misses should be counted separately.
- **The result is the same for the known and the new questions:** no explanation with any content.

### 14.7.4 Limits found with the new questions

The new questions also showed what is missing in the template part and in the knowledge graph:

- There is no highest or lowest value. Therefore, "When was USA real GDP by head highest relative to UK real GDP per head in the data in the sample?" (question f-03) is not fully answered.
- For a growth rate, the first and the last year are compared, which says very little about the years between.
- A question about revisions over many years gives about 24 lines, one for each year. This is too long to read.
- No passage in the corpus is marked as the definition of PPP.

*Demonstration version note: the explanations come from a small language model on a laptop, and each one that cannot be traced to a passage is dropped. In a full-scale production version, a larger language model would be used, the false alarms of the checks would be measured, and analysts would read the explanations that are dropped.*

## 14.8 Correcting the checks, and what was learned

In the first run, no explanation with reasons was shown to the user. This section is about what was done next, and what was learned from it:

1. **The checks were corrected** (14.8.1), because some of them were too strict.
2. **The 24 questions were asked a second time** (14.8.2), to see if more good explanations would be shown.
3. **They were asked a third time** (14.8.3), with a better example in the instructions. This run shows what the checks cannot find.
4. **The section ends with a judgement on the demonstration version itself** (14.8.4). Its purpose is to show what works, what does not and what to change, before a full-scale production version is built. Was it useful for that purpose, although it had errors?

### 14.8.1 How the checks were corrected

The purpose of this part is to show how the checks were corrected without making them too weak. In the first run, 29 of the 36 replies failed a check, retries included. With so many failures, the author asked if the checks were too strict for their purpose. Ideal checks would drop no good reply and show no wrong one. In practice, there is usually a trade-off between the two.

Three versions of the checks were compared on the 29 failed replies. The language model was not run again. Two of the 29 replies passed with one or both of the corrected versions. The author read both: one was good, and the other did not answer the question. The other 27 failed with every version, and were counted as wrong.

The table shows the two errors that each version made. For both, 0 is best.

| Version of the checks | Good replies dropped (out of 1) | Wrong replies shown (out of 28) |
| --- | --- | --- |
| 1. As in the first run | 1 (f-08) | 0 |
| 2. Corrected for ids at the start, "i.e." and capital letters | 0 | 0 |
| 3. As version 2, and a fixed sentence at the end is removed | 0 | 1 (f-09) |

The second version was the best, because it made neither error. With the third, one more reply was shown, but it did not answer the question. With only one good reply, this was a very small test.

The author chose the second version. Three rules were changed:

- **Where ids go.** The id goes at the end of its sentence, before the full stop. If a reply starts with an id, every id is read as belonging to the sentence after it.
- **"i.e." and "e.g."** do not end a sentence.
- **Capital letters in ids do not matter:** sna25-a4.59 is the same as sna25-A4.59.

Two other changes were considered and not made. If a fixed sentence at the end were removed, a reply that does not answer the question would be shown. To reject replies that repeat the figures changed no result.

An example of a correct explanation was also added to the instructions for the language model.

### 14.8.2 The second run

The purpose of the second run was to see if the corrected checks and the new example made a difference. The same 24 questions were asked on the same laptop on 16 November 2026, and the run took 32.4 minutes. All its scores are training scores, because the corrections were chosen after the replies to the new questions had been read. The table has the same form as in 14.7.2.

| Questions | Number of questions | No explanation asked for | Passed | Passed on retry | Dropped | Explanations shown, other than the fixed sentence |
| --- | --- | --- | --- | --- | --- | --- |
| Known questions (training) | 14 | 2 | 3 | 2 | 7 | 0 |
| The author's 10 questions (now training) | 10 | 1 | 5 | 2 | 2 | 2 |

**Two explanations were shown, other than the fixed sentence.** In the first run there were none. They were for "Why do we adjust for depletion of natural resources in national account measures of output?" (question f-07) and "Why is the modified Net National Income concept important for Ireland?" (question f-08). The second was close to its passages, but said nothing about Ireland.

Both questions are answered from passages. For the questions about figures, the reply was still the fixed sentence, or was dropped. A likely reason is that the passages are mostly definitions from manuals. They explain what a measure means, not why a figure rose or fell.

**An example in a prompt can be copied.** The example in the instructions had a real id. It was copied in two replies, although that passage had not been given. After this run, it was replaced with a made-up id.

The command is `python -m ragbook.ch14_answer_checks --explain --review`, and the replies are saved in `data/answers/ch14_explanations_review.jsonl`.

### 14.8.3 The third run, and what the checks cannot find

The purpose of the third run was to test the example with the made-up id. It was made on 22 November 2026, and the made-up id was not copied in any reply.

**One wrong explanation passed every check.** Again, two explanations were shown, other than the fixed sentence. The author judged one to be good (question f-09, on why PPP matters when income per head is compared) and one to be wrong (question f-08). The last sentence of the wrong one had a conclusion about Ireland that was not in any passage. The checks can show that a sentence uses the words of a passage. They cannot show that its conclusion follows from the passage.

**So what should be done?** An explanation that passes the checks is not always correct. Many wrong explanations are removed by the checks at little cost, but a person who knows the subject still has to judge the conclusion. Therefore, in a full-scale production version:

- the vertical domain expert should read the explanations that pass, or a sample of them, and not only the ones that fail;
- the share of wrong explanations among those that pass should be measured, and a limit agreed;
- if an explanation is used for an important decision, it should be read by the expert before it is shown.

The figures are not affected, because they do not come from the language model.

### 14.8.4 What was the demonstration version useful for?

A demonstration version is useful if it shows what works, what does not and what to change, while a change is still cheap. On that basis, this demonstration did the following:

- **It changed the design.** When the whole reply was written by the language model, there were errors in the figures' signs, editions and flags. Now the figures and flags are written in code, so those errors of the language model cannot reach them.
- **It showed what the checks can do.** In the third run, ten explanations were dropped and one wrong explanation was shown. The figures beside it were not affected.
- **It showed where people are needed.** Whether a conclusion follows from a passage has to be judged by an expert.

These results were found with 24 questions and a small language model on a laptop. The errors were part of the value: each one is recorded with its cause and what was changed. Chapter 17 (on the full-scale production version) shows how to go on from here.

## 14.9 Tests, glossary and links

### 14.9.1 Tests

The file `tests/test_ch14_answer_checks.py` has 38 tests. They can be run without the language model, because its saved replies are read, or fixed replies take its place. Run them with `python -m pytest tests/test_ch14_answer_checks.py -v`. Some rows of the table are about more than one test.

| Test | What is checked |
| --- | --- |
| Definitions | Every measure has an approved definition line, and all the passages in it exist. The words on unpaid work are in the 12 measures agreed by the author. |
| Direction and size | A change of 0.005 or more has a direction. Each of the three sizes has about a third of the revisions. |
| Figures on revisions | There are 778 revisions for five economies, and 506 are upward. Of the revisions to growth in real GDP 4% are large, and for real NNI per head it is 63%. |
| Revision of India's GNI per head | The change from 5,710 to 5,570 is "revised down", and it is large. A figure that has not changed is "unchanged". |
| The UK and the US | The ratio is 73.2% in 2007 and 73.0% in 2024, and the reply says that the UK "lost ground". |
| Comparisons of editions | A question on two editions has no comparison with economies in the older edition. |
| Wrong assumptions | The correction is shown if the figures disagree with the question, and only then. If only two editions are compared, an earlier revision is mentioned. "Fallen behind" is read as a comparison, not as a fall. |
| The first two examples in 14.2.4 | The template part for each question is as described there. |
| The nearest measure | The three new questions on a near measure have the label, and the reply opens with the sentence on the nearest measure. |
| Ids and sentences | Ids before their sentences are read correctly, and so are ids after them. "i.e." does not end a sentence, and capital letters in ids do not matter. |
| Numbers | A number that is not in the figures is found. The digits in a passage id are not counted as numbers. |
| Direction words | The words in the list are found. The known misses, rankings included, are not found, and the known false alarm is. |
| Words on data quality and escalation | Four such words in an example are all found. |
| Citations | A sentence without an id is found, and so is an id that was not given. |
| Word overlap | It is measured with the text of the passage only, not with the scope note. |
| Miscitation and defining passage | The miscitation in 14.5.1 is found, and so is a first sentence that does not cite the defining passage. |
| The fixed sentence | It passes the checks, and a remark about the passages fails. |
| Replies of Chapter 11 | Of the 32 full replies, only one passes. In 122 of 262 sentences there is no citation, and three replies have one in every sentence. |
| The author's judgements | The check and the author agree on 16 of the 20 sentences. |
| Choice of passages | The defining passage of a concept is found. There are at most five passages, and for commercial use all of them have an open licence. |
| Retry and fall-back | A lookup question has no explanation. The problems are sent with the retry. After two failures, the explanation is dropped and the fall-back is shown. |
| Settings | The longest prompt fits the limit of the language model, and the temperature is 0. |
| The three runs | The numbers of explanations that passed, passed on retry and were dropped are the same as in 14.7.2 and 14.8, and in the first run only the fixed sentence was shown. |

### 14.9.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Template, direction word, word overlap, miscitation, defining passage and non-parametric are explained where they are first used.

### 14.9.3 Links

- DAMA International (2017), *DAMA-DMBOK: Data Management Body of Knowledge*, 2nd edition, Technics Publications, pp. 484–486, on issue management
- [ILO, *Care work and care jobs for the future of decent work* (2018), news release](https://www.ilo.org/resource/news/ilo-calls-urgent-action-prevent-looming-global-care-crisis)
- [World Bank metadata, population (SP.POP.TOTL)](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.POP.TOTL)
- Code: `ragbook/ch14_answer_checks.py`; tests: `tests/test_ch14_answer_checks.py`
- Definitions and their record: `data/definitions.csv`, `data/DEFINITIONS.md`
- The author's 20 judgements: `data/answers/ch14_support_judgements.csv`
- The new questions: `data/question_bank/ch14_fair_test.jsonl`
- The saved runs: `data/answers/ch14_explanations.jsonl` (the first), `data/answers/ch14_explanations_review.jsonl` (the second) and `data/answers/a5_explanations.jsonl` (the third, 22 November 2026)
- The author's judgements of the two explanations shown in the third run: `data/answers/a5_judgements.csv`
- Revisions and size bands: `data/series/revisions.csv`, `data/series/revision_bands.csv`, `tools/build_revision_bands.py`
- The full replies of Chapter 11: `data/answers/ch11_answers_800.jsonl`; the replies of Chapter 13: `data/answers/ch13_replies.jsonl`
- The test with six large language models: `data/outcome_test/round-3/RESULTS.md`
- Repository: [github.com/lavanito/python-rag-textbook](https://github.com/lavanito/python-rag-textbook)
