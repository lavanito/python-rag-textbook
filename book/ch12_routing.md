# Chapter 12 — Routing questions

## 12.1 The purpose of this chapter

The purpose of this chapter is to show how each question is sent to the cheapest method that can answer it. Chapters 3 to 11 are about one type of question: definition questions, which are answered from passages. The question bank also has other types: a figure for one year, the sources of growth, a comparison of two economies, or a what-if question. How the figures are calculated is explained in [the part on the data product](data_product.md). Each type is answered in a different way, and for some no language model is used. This is the first step from plain RAG (retrieval-augmented generation) towards the Governed RAG. The last step for a single answer, checking it, is in Chapter 14 (on checking answers).

So far, the answers came from passages. When the answer is a figure, it has to come from the data. This chapter shows how the two are told apart.

The **router** is the step in which each question is given two labels before it is answered:

1. **A question type** (`class` in the code): Q1 to Q8, AMB (it can be read in more than one way) or OUT (out of scope).
2. **A route:** how it is answered, from R1 (no AI) to R6 (an agent loop), or clarify, or escalate.

The main sections of this chapter are:

1. **Question types and routes** (12.2), and the two sets of questions used to test the routers.
2. **Keyword rules** (12.3): 19 of 32 new questions are routed as labelled.
3. **A small language model as router** (12.4): 15 of 32.
4. **Both together** (12.5.1 to 12.5.3): 16 of 32.
5. **Revised keyword rules** (12.5.4 to 12.5.7): three more rounds. The rules of the last round are used in the demonstration version. No language model is used to route a question there.

Each question is routed alone. In the demonstration version, earlier questions are not kept, so a follow-up such as "what does that mean?" cannot be answered, and a question cannot be narrowed in steps. In a full-scale production version, the earlier questions of a conversation could be kept.

There is one important exception, the route "clarify". If a question can be read in more than one way, the user is offered three sharper questions, each complete in itself, and picks one.

Note that some questions could contain a judgement that no single measure can settle. An example in this context is "Is the UK doing better than Japan?". "Better" is a **thick concept**: it describes and judges at once (Williams 1985; Coyle 2025, p. 261).

**Why this matters for the Governed RAG.** Its purpose is that every figure can be traced and checked. But a figure can be correct and still answer a different question from the one the user had in mind. If a language model is asked which economy is doing better, it may choose a meaning, such as faster growth, without saying so. The figure is then correct, and the judgement behind it is hidden.

With the route clarify, the user picks one of three thinner concepts, which have less judgement in them and can be measured: living standards, growth or productivity. They are in the controlled vocabulary, in the concept scheme "vague comparison choices" (Chapter 16). Each has its own measures. Therefore, the judgement is made explicit before any figure is given, and it is the user who chooses.

The same happens in business. "Is our Asia unit doing better than Europe?" can be about sales growth, profit or market share, and each may give a different answer. "Is the business in good financial health?" is another example. In a full-scale production version, the vertical domain expert would write the list of choices for such questions, each with its own measure.

**Code file:** `ragbook/ch12_routing.py`

**Uses:** Chapter 1 (loading files); Chapter 2 (the corpus and the words of a question); Chapter 3 (the question bank); Chapter 5 (the knowledge graph); Chapter 11 (the settings, and saving replies).

## 12.2 Question types and routes

### 12.2.1 Principles

The routes are ordered from the cheapest to the most costly. This order is called a **cascade**. Each question is given the cheapest route that can answer it. This keeps the cost low, and there are fewer steps in which an error by a language model is possible.

The table shows the nine routes, and what each costs in the use of a language model.

| Route | How the question is answered | Cost of the language model |
| --- | --- | --- |
| R1 | No AI: the published title of a series is copied from a list | None |
| R2 | The answer is calculated from the data using code | None |
| R3 | A cached answer: built once and used again until its sources change | None after the first time |
| R4 | Passages are found by a search. In Chapters 3 to 11, the answer is the language model's output; in the demonstration version, the passages are quoted using code | Low |
| R4+R2 | Passages for the explanation, code for the figure | Low |
| R5>R2 | The inputs are read from the question by a small language model; the answer is calculated using code | Low |
| R6 | An agent loop: several steps are planned by the language model, up to a fixed number of steps | High |
| clarify | Three sharper questions are offered: living standards, growth or productivity | None |
| escalate | The question is not answered, and the reason is given | None |

This is only the cost of the language model. But an escalated question also requires a person's attention: in a full-scale production version, it is sent to a vertical domain expert.

In the demonstration version, when a question is about changing an input (route R5), the inputs are read using code. The change itself is not calculated, so the reply gives no figure for it. In a full-scale production version, a what-if question would open a separate window, where the user sets the inputs and names the scenario (see the Introduction). The agent loop (route R6) is not built. Cached answers (route R3) are used only for answers that were built in advance, so no question is labelled R3.

In some products, search results are shown without a written answer ("discovery without generation"). This is the same as finding passages (route R4), but without the last step. It is not the same as copying a title from a list (route R1), because search results are ranked, and the ranking can be wrong.

Each question type has a usual route:

| Question type | Kind of question | Usual route |
| --- | --- | --- |
| Q1 | Lookup question: one value, or the exact name of a series | R2 (R1 for the name of a series) |
| Q2 | Definition question | R4 |
| Q3 | Calculation, such as what drove growth | R2 |
| Q4 | Revision: how an estimate changed between editions | R2, or R4+R2 if the question asks why |
| Q5 | Comparison of two or more economies | R2, or R4+R2 if the question asks why |
| Q6 | A definition and a figure | R4+R2 |
| Q7 | What-if question (scenario): what if one input were different | R5>R2 |
| Q8 | Several steps, each depending on the last | R6 |
| AMB | Can be read in more than one way: no measure or year | clarify |
| OUT | Out of scope: judgement, policy advice, forecast, or outside the data | escalate |

Most question types have one usual route. For revisions and comparisons, passages are added if the user asks why.

### 12.2.2 The two sets of questions

- **The question bank: 56 questions.** 33 are definition questions and 23 are of other types. The searches in Chapters 3 to 11 are measured on 32 of the 33. The other one, "Why does a country's growth measured at PPP differ from its official real growth?" (question q5-04; ids are explained in Chapter 2), was first labelled as a comparison. It was left out of those measures, so that the results in all chapters are for the same 32 questions. The rules in 12.3 were written after reading the question bank.
- **The first test set: 32 questions.** The author wrote them on 3 November 2026, after the AI coding assistant had written the rules, and without reading the rules. The author also chose their question types. The routes follow from the types, except for a few that the author set. The questions are in `data/question_bank/routing_test_5_november.jsonl`. They are not edited to suit a router. The dates in two of them were corrected on 6 November 2026 (12.5.6), which did not change the score of 19.

The table shows how many questions of each type there are in the two sets.

| Question type | Question bank (out of 56) | First test set (out of 32) |
| --- | --- | --- |
| Q1 Lookup question | 3 | 2 |
| Q2 Definition question | 33 | 15 |
| Q3 Calculation | 2 | 1 |
| Q4 Revision | 2 | 1 |
| Q5 Comparison | 4 | 2 |
| Q6 A definition and a figure | 3 | 1 |
| Q7 What-if question | 1 | 2 |
| Q8 Several steps | 1 | 2 |
| AMB Can be read in more than one way | 3 | 1 |
| OUT Out of scope | 4 | 5 |

About half of the questions in the first test set are definition questions. Five are out of scope, so that we can also see whether questions that should not be answered are escalated.

A question is routed correctly if both its question type and its route are the same as its labels.

## 12.3 Keyword rules

### 12.3.1 Principles

A **keyword rule** is a test of the question's text for a word, a phrase or a pattern, such as "will" followed by a year from 2030 on, which was in the future when the rule was written. The rules are tried in a fixed order, and the first that matches is used. The rules for forecasts, policy advice and judgements come first, so that such a question is escalated before a figure is looked for. If no rule matches, it is treated as a definition question (Q2) and goes to the passages (route R4), unless most of its words are not in the corpus.

Most rules have two parts. For example, a question is routed as a calculation if it has the word "explains" and the name of an economy. The exact word matters: with "could explain", the same question is routed as a lookup question.

With keyword rules, there is no charge for a language model, and the rules can be read and questioned one by one. They also give the same answer every time. This is not always true of a language model, as discussed in 11.4.4. It is also why fixed rules are used to supply the figures (11.1). Yet, a question is routed correctly only if its wording was expected when the rules were written.

### 12.3.2 Code

`ragbook/ch12_routing.py`, the word lists and the functions `economies_named` and `route_question`:

```python
# The six economies, by every name the bank uses.
ECONOMIES = {
    "United States": ["united states", "us"],
    "euro area": ["euro area"],
    "United Kingdom": ["united kingdom", "uk"],
    "China": ["china"],
    "India": ["india"],
    "Japan": ["japan"],
}

# Word lists, one per rule. Each is written out so a reader can argue with it.
FORECAST = re.compile(r"\bwill\b.*\b20[3-9][0-9]\b")
ADVICE = re.compile(r"\bshould\b.*\b(cut|raise|interest rates?|taxes?|policy)\b")
JUDGEMENT = ["sustainable", "fair", "good for"]
SCENARIO = ["what if", "suppose", "had been"]
VAGUE = ["doing better", "catching up", "falling behind", "fallen behind"]
VINTAGE = ["vintage", "revised", "new icp results", "changed between"]
DRIVERS = ["drove", "came from", "explains"]
WHY = ["why", "depend", "hard to compare", "differ"]
SERIES_CODE = re.compile(r"\b[A-Z]{2}\.[A-Z0-9.]*[A-Z0-9]\b")
YEAR = re.compile(r"\b(19|20)[0-9]{2}\b")

# A question whose topic words are mostly missing from the corpus is outside it.
OUTSIDE_SHARE = 0.5
```

```python
def economies_named(question):
    """
    Return the economies a question names, in the order of ECONOMIES.

    Names are matched as whole words, so "us" does not match "because".

    Example:
        economies_named("Is China catching up with the United States?")
        returns ["United States", "China"]
    """
    text = " " + " ".join(split_into_words(question)) + " "
    found = []
    for economy, names in ECONOMIES.items():
        if any(" " + name + " " in text for name in names):
            found.append(economy)
    return found
```

```python
def route_question(question, known_words, titles):
    """
    Give a question a class and a route with keyword rules.

    The rules are tried in order and the first that matches decides. The
    order puts refusals first, then the cheapest routes: a question that
    asks for a forecast is escalated before any rule looks for a figure.
    Returns the class, the route and the name of the rule that decided.

    Example:
        route_question("What will China's GDP be in 2030?", words, titles)
        returns ("OUT", "escalate", "forecast")
    """
    text = question.lower()
    words = topic_words(question)
    economies = economies_named(question)
    if FORECAST.search(text):
        return "OUT", "escalate", "forecast"
    if ADVICE.search(text):
        return "OUT", "escalate", "policy advice"
    if contains_any(question, JUDGEMENT):
        return "OUT", "escalate", "judgement"
    code = SERIES_CODE.search(question)
    if code and code.group() in titles and "name" in text:
        return "Q1", "R1", "series name"
    if contains_any(question, SCENARIO):
        return "Q7", "R5>R2", "scenario"
    if contains_any(question, VAGUE) and not YEAR.search(question):
        return "AMB", "clarify", "too vague"
    if " now " in f" {text} " and " ago" in text:
        return "Q8", "R6", "two dates and an explanation"
    if contains_any(question, VINTAGE) and economies:
        route = "R4+R2" if text.startswith("why") else "R2"
        return "Q4", route, "vintage"
    if len(economies) >= 2:
        route = "R4+R2" if contains_any(question, WHY) else "R2"
        return "Q5", route, "two economies"
    if economies and text.startswith("what is"):
        return "Q6", "R4+R2", "definition and a figure"
    if economies and contains_any(question, DRIVERS + ["how much of"]):
        return "Q3", "R2", "compute"
    if economies and YEAR.search(question):
        return "Q1", "R2", "value lookup"
    if words and sum(word in known_words for word in words) / len(words) < OUTSIDE_SHARE:
        return "OUT", "escalate", "outside the corpus"
    return "Q2", "R4", "definition (default)"
```

### 12.3.3 Annotations

- **The order matters.** For example, why is the check for words outside the corpus the last rule? When it was put first, three questions in the question bank were escalated by mistake, because their words are mostly codes or names of economies (questions amb-03, q6-01 and q1-03).
- **"Should" is not enough for policy advice.** "Should annual price and volume indices be chained?" is a definition question, so for policy advice there must also be a policy word, such as "taxes".
- **The title of a series is given (route R1) only for a known code.** The code must be one of the 17 World Bank codes in `data/series/wdi_titles.csv`. Their titles were copied from the World Bank's own data service.

### 12.3.4 Results

The table shows how many questions are routed correctly with the keyword rules. The last column is the one that counts: a question is routed correctly only if both labels are correct.

| Set of questions | Question type correct | Route correct | Both correct |
| --- | --- | --- | --- |
| Question bank | 56 out of 56 | 56 out of 56 | 56 out of 56 |
| First test set | 19 out of 32 | 20 out of 32 | 19 out of 32 |

All 56 questions in the question bank are routed correctly. This looks like a perfect result, but it should not be a surprise: the rules were written after reading those same questions. A score of this kind is called a **training score**. It shows that the rules do what their author wanted. It does not show how well they work on questions that the author has not seen.

The test set is for that. Its 32 questions were written after the rules were fixed, and 19 of them are routed correctly. This is called a **fair score**, and it is a better guide to how the rules work on new questions.

The next table shows the 13 questions that were not routed correctly, and why. Long questions are shortened.

| Question | Label | Result with the rules | Reason |
| --- | --- | --- | --- |
| How much higher would the average UK citizen's GDP per capita be today if pre-2008 economic growth trends had continued? (t-02) | What-if question (Q7) | Lookup question (Q1) | "If … had continued" is not one of the phrases for a what-if question. |
| How does the UK's current GDP per capita compare to Switzerland, Singapore and Australia? (t-03) | Out of scope (OUT) | Definition question (Q2) | Economies that are not in the data are not recognised. |
| In a 2026 poll, where did British voters believe their GDP per capita ranked among US states? (t-04) | Out of scope (OUT) | Lookup question (Q1) | An economy and a year are mentioned. |
| When assessing the living standards between the UK and the US, why is median household income more accurate than GDP per capita? (t-05) | Definition question (Q2) | Comparison (Q5) | Two economies are mentioned. |
| Why is per capita GDP a flawed metric for a nation's quality of life? (t-08) | Out of scope (OUT) | Definition question (Q2) | Most of the words are in the corpus. |
| If China has a higher total GDP than Switzerland, why does Switzerland have a higher GDP per capita? (t-09) | Out of scope (OUT) | Definition question (Q2) | Switzerland is not recognised as an economy. |
| Why are the buying and selling of financial assets excluded from GDP? (t-17) | Definition question (Q2) | Out of scope (OUT) | Most of the words are not in the corpus. |
| What is the core distinction between gross investment and net investment? (t-19) | Definition question (Q2) | Out of scope (OUT) | Most of the words are not in the corpus. |
| What is Irish GNI in 2008 and how do I get the full series? (t-21) | Lookup question (Q1) | Definition question (Q2) | "Irish" is not recognised as an economy. |
| What are the US GDP expenditure components, 2022 to 2024? (t-26) | Calculation (Q3) | Lookup question (Q1) | An economy and a year are mentioned, and "components" is not in any rule. |
| How large was population growth in relation to real GDP growth in Japan during its lost decade? (t-28) | Several steps (Q8) | Definition question (Q2) | The rule for several steps looks only for "now" and "ago". |
| What explains the change in NNI from 2022 to 2024 in the euro area? (t-31) | Several steps (Q8) | Calculation (Q3) | The word "explains" and an economy are in the question, so the rule for a calculation is used. |
| https://data.worldbank.org/indicator/NY.GDP.MKTP.CD (t-32) | Lookup question, series name (Q1, R1) | Out of scope (OUT) | The rule for a series name works only if the word "name" is in the question. |

In most of them, a name or a phrase in the question was not expected when the rules were written.

## 12.4 A small language model as router

### 12.4.1 Principles

The purpose of this section is to show whether new questions are routed better with a small language model than with the keyword rules. In principle, they could be, because a language model is trained on a large amount of text, in which the same question is asked in many ways. Therefore, a question may be routed correctly even if no rule was written for its wording. The task is also small: one question is read, and the reply is two labels. On the laptop, this takes about three seconds.

The prompt comprises four parts:

- **The labels:** each question type and route, in one line.
- **The limits of the data:** six economies and the 21 euro area members; the years 2000 to 2025; and no exports, imports or spending components other than household consumption.
- **The 17 series codes,** for copying the title of a series (route R1).
- **Eleven examples:** one question from the question bank for each question type, and one more for the title of a series (route R1). They are given as earlier turns of the conversation. They are not in the test set, and are not counted in the score on the question bank.

The settings are those of Chapter 11 (on prompts and settings), with a temperature of 0 and a limit of 20 tokens. The replies can still differ from one run to the next (14.6).

### 12.4.2 Code

`ragbook/ch12_routing.py`, the functions `router_messages`, `read_router_reply` and `route_with_model`:

```python
ROUTER_SETTINGS = dict(SETTINGS, temperature=0, num_predict=20)
```

```python
ROUTER_REPLY = re.compile(r"\b(Q[1-8]|AMB|OUT)\b\s+(R4\+R2|R5>R2|R[1-6]|clarify|escalate)\b")
```

```python
def router_messages(question, examples, titles):
    """
    Build the messages that ask the model to route one question.

    The instructions name the classes, the routes and the limits of the
    data; the examples are pairs of a question in the question bank and its labels, given
    as earlier turns of the conversation.

    Example:
        router_messages("What is GDI?", [], titles)[-1]
        returns {"role": "user", "content": "What is GDI?"}
    """
    codes = ", ".join(titles)
    messages = [{"role": "system", "content": ROUTER_INSTRUCTIONS.format(codes=codes)}]
    for example in examples:
        messages.append({"role": "user", "content": example["question"]})
        messages.append({"role": "assistant", "content": f"{example['class']} {example['route']}"})
    messages.append({"role": "user", "content": question})
    return messages
```

```python
def read_router_reply(reply):
    """
    Read the class and route from the model's reply.

    A reply with no recognisable class and route gives ("none", "none"),
    which counts as wrong.

    Example:
        read_router_reply("Q6 R4+R2") returns ("Q6", "R4+R2")
    """
    found = ROUTER_REPLY.search(reply)
    if found is None:
        return "none", "none"
    return found.group(1), found.group(2)
```

```python
def route_with_model(questions, examples, titles, ask=ask_model_with_details, test_set=""):
    """
    Ask the model to route each question; keep the reply, tokens and seconds.

    Example:
        route_with_model(questions, examples, titles)[0]["found_class"]
        returns "Q2"
    """
    records = []
    for question in questions:
        messages = router_messages(question["question"], examples, titles)
        reply = ask(messages, options=ROUTER_SETTINGS)
        found_class, found_route = read_router_reply(reply["answer"])
        records.append({
            "test_set": test_set, "id": question["id"], "question": question["question"],
            "class": question["class"], "route": question["route"],
            "reply": reply["answer"], "found_class": found_class, "found_route": found_route,
            "class_right": found_class == question["class"],
            "route_right": found_route == question["route"],
            "prompt_tokens": reply["prompt_tokens"], "reply_tokens": reply["reply_tokens"],
            "seconds": reply["seconds"],
        })
    return records
```

### 12.4.3 Annotations

- **The reply is checked.** `read_router_reply` looks for a question type followed by a route. If they are not found, the reply is counted as wrong. They were found in all 77 replies.
- **The two labels do not always belong together.** For example, "Q2 clarify" was the reply once and "Q2 R4+R2" four times, but the route for a definition question (Q2) is the passages (route R4).

### 12.4.4 Results

The author ran the language model on a laptop on 5 November 2026. There were 77 replies, to 45 questions from the question bank and the 32 test questions. It took 3.3 minutes, or 2.6 seconds a question.

The table shows how many questions are routed correctly with the language model. The second test set has 16 more questions, which are explained below.

| Set of questions | Question type correct | Route correct | Both correct |
| --- | --- | --- | --- |
| Question bank, without the examples | 39 out of 45 | 39 out of 45 | 37 out of 45 |
| First test set | 17 out of 32 | 17 out of 32 | 15 out of 32 |
| Second test set | 7 out of 16 | 7 out of 16 | 6 out of 16 |

On new questions, fewer than half are routed correctly. The main points are:

- **The language model is correct on 15 of the 32 test questions, and the rules on 19.** With so few questions, this does not show that the rules are better: only the rules are correct on 10, only the language model on 6 (sign test, p = 0.45; Chapter 10, on measuring how good a search is). But with the rules, there is no charge for a language model and no wait of about three seconds for each question. The same question always gets the same result, and anyone can read the rules to see why. Therefore, there is no reason here to use the language model instead.
- **The two methods are often wrong on different questions.** Both are correct on 9 of the 32 questions, only the rules on 10, only the language model on 6, and neither on 7. Therefore, if we could always choose the better of the two, 25 questions would be routed correctly, instead of 19 with the rules alone. This is why the two methods are combined in 12.5.
- **Seven questions are not routed correctly by either method** (t-02, t-03, t-21, t-26, t-28, t-31 and t-32; see the table in 12.3.4). Three of them show different reasons:
    - **The data are not complete for this user.** The question compares the UK with Switzerland, Singapore and Australia, which are not in our data (t-03). The user could not know this. It should have been escalated, with a message on what the data include (12.5.5). Completeness is one of the data quality dimensions explained in 13.3.2.
    - **An economy is written in another form.** "What is Irish GNI in 2008 and how do I get the full series?" (t-21). "Irish" was not in the list used by the rules. With the language model, the question type was correct, but the route was the title of the series (route R1) instead of the figure (route R2).
    - **There is no question, only a link** to a World Bank series (t-32). The series is in our data, so its title should have been given (route R1).
- **Too many questions are escalated.** Of the 7 escalated, 4 should have had another route, according to their labels; two of these are definition questions.
- **Some definition questions are read as calculations.** There were three, for example "How do you calculate the exact percentage increase in a specific country's GDP per capita…?" (question t-14).
- **More of the out-of-scope questions are escalated with the language model:** 3 of 5, against 1 of 5 with the rules. For example, a question about a 2026 opinion poll (question t-04) was escalated with the language model. With the rules, it was routed as a lookup question, because it has an economy and a year.

**On a second set of 16 new questions, each method was correct on 6.** The author wrote these questions later, to test revised rules (12.5.4). They are harder for both methods, because fewer of them are simple definition questions: 5 of 16, against 15 of 32 in the first set.

Both methods are correct on the same four, all definition questions, such as "What is average hours worked?". Each is correct on two more. For example, only the language model is correct on "Is real NNI per hour worked higher in the United States than the euroarea?", because "euroarea", in one word, was not in the list of names used by the rules. Both are wrong on eight. Three of these ask about years after the end of the data.

Therefore, the result is the same as before: the two methods are good at different questions, and neither is enough alone.

## 12.5 Rules first, the language model for the rest

### 12.5.1 Principles

The purpose of this section is to show whether the two methods are better together. The cascade suggests an order: the cheaper method first, and the language model only when the rules give no clear reason for a route.

There are 14 keyword rules. Twelve of them look for something specific in the question, such as the names of two economies. If one matches, its route is used. The last two are used when nothing specific is found, and are called **fall-back rules** here:

- If most of the words are not in the corpus, the question is escalated.
- Otherwise, it is treated as a definition question and goes to the passages. This is the default.

Only for these questions is the language model's route used instead. This choice was made before the combined score was calculated.

### 12.5.2 Code

`ragbook/ch12_routing.py`, the list `FALL_BACK_RULES` and the function `combine`:

```python
FALL_BACK_RULES = ["definition (default)", "outside the corpus"]
```

```python
def combine(rule_records, model_records):
    """
    Take the rules' answer when a specific rule matched, else the model's.

    Both lists are routings of the same questions. Each combined record
    says which router decided.

    Example:
        combine(rule_records, model_records)[0]["decided_by"]
        returns "rules"
    """
    model_by_id = {record["id"]: record for record in model_records}
    combined = []
    for record in rule_records:
        if record["rule"] in FALL_BACK_RULES:
            chosen = dict(model_by_id[record["id"]], decided_by="model")
        else:
            chosen = dict(record, decided_by="rules")
        combined.append(chosen)
    return combined
```

### 12.5.3 Results

The table shows how many questions in the first test set are routed correctly with each method.

| Method | Routed correctly (out of 32) |
| --- | --- |
| Keyword rules | 19 |
| Small language model | 15 |
| Rules first, then the language model | 16 |

The rules alone have the best score.

- **The score is lower when the methods are combined.** The language model's reply was used for 21 of the 32 questions.
- **The default was often correct.** 15 of the 32 test questions are definition questions, so the default was correct for 12 of the 17 questions that no rule matched. With the language model, seven correct results were lost and four were gained: 19 − 7 + 4 = 16.
- **Another way of combining the methods gives 20 of 32,** one more than the rules alone: the language model is run on every question, but its route is used only if its reply is OUT. This idea came from reading the results, so 20 is a training score.

### 12.5.4 Second round: revised rules

The purpose of this section is to show what happens when rules are improved by reading their errors. The author read the 13 questions that were not routed correctly (12.3.4). Six new rules were then written. They are tried before the first ones.

Each new rule was written for a question in the table of 12.3.4:

1. **A World Bank series code, even inside a link.** If the series is in the data, its title is given (route R1). If not, the question is escalated. (t-32)
2. **An economy that is not in the data,** such as Switzerland. The question is escalated. (t-03 and t-09)
3. **"If", followed by "had".** It is a what-if question. (t-02)
4. **A year after 2025,** the last year in the data. The question is escalated. (t-04)
5. **"Ireland" or "Irish", with a year.** It is a lookup question, because Ireland is in the data as a member of the euro area. (t-21)
6. **"Components", with an economy.** It is a calculation. (t-26)

`ragbook/ch12_routing.py`, the word lists and the function `route_question_revised`:

```python
LAST_YEAR = 2025
OTHER_ECONOMIES = [
    "switzerland", "singapore", "australia", "canada", "norway", "sweden",
    "denmark", "korea", "brazil", "mexico", "russia", "indonesia", "turkey",
    "saudi arabia", "argentina", "south africa", "us states", "50 states",
]
EURO_MEMBER_NAMES = ["ireland", "irish"]
CONDITIONAL = re.compile(r"\bif\b.*\bhad\b")
ANY_CODE = re.compile(r"[A-Z]{2}\.[A-Z0-9.]*[A-Z0-9]")
```

```python
def route_question_revised(question, known_words, titles):
    """
    The keyword rules with six checks added in front of them.

    A series code anywhere in the question, a link included, decides first:
    R1 if the code is one of the 17, out of scope if not. Then an economy
    not in the data, a conditional "if ... had", a year after the data end,
    a euro area member with a year, and "components" with an economy.
    Anything else goes to route_question.

    Example:
        route_question_revised("https://data.worldbank.org/indicator/SP.POP.TOTL", words, titles)
        returns ("Q1", "R1", "series code")
    """
    text = question.lower()
    words_in_text = " " + " ".join(split_into_words(question)) + " "
    code = ANY_CODE.search(question)
    if code:
        if code.group() in titles:
            return "Q1", "R1", "series code"
        return "OUT", "escalate", "series not in the data"
    if any(" " + name + " " in words_in_text for name in OTHER_ECONOMIES):
        return "OUT", "escalate", "economy not in the data"
    if CONDITIONAL.search(text):
        return "Q7", "R5>R2", "scenario (if ... had)"
    years = [int(year) for year in re.findall(r"\b(?:19|20)[0-9]{2}\b", question)]
    if years and max(years) > LAST_YEAR:
        return "OUT", "escalate", "beyond the data"
    if any(" " + name + " " in words_in_text for name in EURO_MEMBER_NAMES) and years:
        return "Q1", "R2", "value lookup (euro area member)"
    if "components" in text and economies_named(question):
        return "Q3", "R2", "compute (components)"
    return route_question(question, known_words, titles)
```

The table shows how many questions are routed correctly before and after the six rules were added.

| Rules | Question bank (out of 56) | First test set (out of 32) |
| --- | --- | --- |
| First rules | 56 (training) | 19 (fair) |
| Revised rules | 56 (training) | 26 (training) |

Seven more questions in the first test set are routed correctly. But this does not show that the revised rules are better on new questions. The main points are:

- **26 of 32 is a training score.** The six rules were written after reading these questions, so a high score was expected. To find out how well the rules work, the author wrote 16 new questions; the result is given below.
- **Thankfully, the new rules did no harm on the question bank.** Adding a rule has a risk, because it is applied to every question, not only to the one it was written for. For example, the rule on "if" and "had" was written for a what-if question. But the same two words are in "If we compare the average income per head of two different geographies, and we had to use aggregate data, should we use real GDP per capita or real NNI PPP per capita?" (question u-01). This is a definition question. It was routed correctly with the first rules, and wrongly with the new one. Therefore, the question bank was scored again after the new rules were added. All 56 questions are still routed correctly.
- **Six questions are still not routed correctly:** t-05, t-08, t-17, t-19, t-28 and t-31, for the same reasons as in the table of 12.3.4.
- **The list of other economies is short.** It has 16 economies and two phrases for the US states. For "What was GDP in Chile in 2020?", passages are given and the user is not told that Chile is not in the data. This is also true of the final rules (12.5.7). A full-scale production version should have a complete list of economies.

**The fair score is 6 of 16.** On 6 November 2026, the author wrote 16 more questions, after the revised rules and without reading them (`data/question_bank/routing_test_6_november.jsonl`). The score was 6 of 16, the same as with the first rules. With the six new rules, the score is higher only on questions that the author had already read.

The main reasons are:

- "USA" and "euroarea" were not in the list of names.
- "…if we had to use…" was read as a what-if question.
- "What is … of Japan" was read as a definition and a figure.
- Two questions were about years after the last year of the data. In the rules, there was one last year, 2025, for every economy.

### 12.5.5 What the user sees when a question is escalated

If a question is escalated, the user is given a reason and a message. Four of the reasons are: judgement, policy advice, forecast, and outside the corpus.

Three more reasons are about gaps in the data: **beyond the data** (a year after the last one), **economy not in the data** and **series not in the data**. Such figures may be published elsewhere. These are gaps in completeness, one of the data quality dimensions explained in 13.3.2. Therefore, the message tells the user what is missing and what the data include.

`ragbook/ch12_routing.py`, the reasons, the messages and the function `escalation_message`:

```python
# The reason a user is given for each rule that escalates. The last three are
# gaps in the data (completeness), so their messages say what is missing and
# what the data include.
ESCALATION_REASONS = {
    "forecast": "forecast",
    "policy advice": "policy advice",
    "judgement": "judgement",
    "outside the corpus": "outside the corpus",
    "beyond the data": "beyond the data",
    "economy not in the data": "economy not in the data",
    "series not in the data": "series not in the data",
}

ESCALATION_MESSAGES = {
    "forecast": "This asks for a forecast. Only published figures are reported here.",
    "policy advice": "This asks for policy advice, which is not given here.",
    "judgement": "This asks for a judgement, which is left to a person.",
    "outside the corpus": "The manuals and data used here do not cover this question.",
    "beyond the data": ("The data here end in {last_year}, so later years are not "
                        "available. The latest year in the data is {last_year}."),
    "economy not in the data": "This economy is not in the data used here. The data cover {economies}.",
    "series not in the data": ("This series is not in the data used here. The {count} series "
                        "in the data are listed in data/series/wdi_titles.csv."),
}

ECONOMIES_IN_DATA = ("the United States, the euro area and its 21 members, the United "
                  "Kingdom, China, India and Japan")
```

```python
def escalation_message(rule, titles):
    """
    Return the reason and the message for a question a rule escalated.

    Example:
        escalation_message("beyond the data", titles)
        returns ("beyond the data", "The data here end in 2025, so later years
        are not available. The latest year in the data is 2025.")
    """
    reason = ESCALATION_REASONS[rule]
    message = ESCALATION_MESSAGES[reason].format(
        last_year=LAST_YEAR, economies=ECONOMIES_IN_DATA, count=len(titles))
    return reason, message
```

- **The message does not include a figure.** For example, it says that the data for Japan end in 2024. In a full-scale production version, the figure for 2024 could be offered too, with its source, edition and data quality rating.

### 12.5.6 Third round: the ragged edge

The data do not end in the same year for every economy. This uneven end is called the **ragged edge**. For real NNI per head, the last year with every input is:

| Economy | Latest edition | Archive edition (March 2024) |
| --- | --- | --- |
| United States, Japan, China | 2024 (household consumption ends there) | 2022 |
| United Kingdom, India | 2025 | 2022 |
| Euro area, Ireland | 2025 | Not in this edition |

In the revised rules, there was one last year, 2025, for every economy and edition. Therefore, questions about Japan to 2025, or about Ireland's revisions to 2025, were not escalated. In the third round, there is a last year for each economy and edition. These years are not typed by hand: they are calculated from the data with a script, `tools/build_last_year.py`, and saved in `data/series/last_year.csv`.

The last year also differs by measure: hours worked end in 2023, and published NNI ends in 2021 (2018 for the United Kingdom). The measure is not checked by the rule.

In practice, producers of statistics often fill in missing years with a model, such as a Kalman filter, and mark the values as estimated. In the demonstration version, questions on these years are escalated instead. The exception is NNI after its last published year, which is filled in and flagged "nowcast" (Chapter 13, on figures from the NNI model).

`ragbook/ch12_routing.py`, the names, the file and the functions `load_last_years`, `beyond_the_edge` and `beyond_the_edge_message`. `route_question_ragged` is `route_question_revised` with its year check replaced by `beyond_the_edge`.

```python
# The last year of real NNI per head differs by economy and by WDI edition.
# Written by tools/build_last_year.py from
# the nni-model code; a blank last year means the economy is not in that edition.
LAST_YEAR_FILE = Path(__file__).parent.parent / "data" / "series" / "last_year.csv"

# Names for the economies in last_year.csv. Used by the ragged-edge check only.
ECONOMY_NAMES = {
    "USA": ["united states", "us", "usa"],
    "EA21": ["euro area", "euroarea", "eurozone"],
    "GBR": ["united kingdom", "uk", "britain", "british"],
    "CHN": ["china", "chinese"],
    "IND": ["india", "indian"],
    "JPN": ["japan", "japanese"],
    "IRL": ["ireland", "irish"],
}
DISPLAY_NAMES = {"USA": "the United States", "EA21": "the euro area", "GBR": "the United Kingdom",
                 "CHN": "China", "IND": "India", "JPN": "Japan", "IRL": "Ireland"}
REVISION_WORDS = ["revision", "revised", "vintage", "changed between", "icp"]
```

```python
def load_last_years(file_path=LAST_YEAR_FILE):
    """
    Read the last year of the data for each economy and edition.

    Example:
        load_last_years()[("JPN", "latest")] returns 2024
        load_last_years()[("IRL", "archive")] returns None
    """
    last_years = {}
    with open(file_path, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            year = int(row["last_year"]) if row["last_year"] else None
            last_years[(row["economy"], row["edition"])] = year
    return last_years
```

```python
def beyond_the_edge(question, last_years):
    """
    Find the first economy whose data end before a year the question names.

    A question about revisions is checked against both editions. A question
    that names no economy is checked against the latest year of any economy.
    Returns (economy, edition, last year), or None if every year is covered.

    Example:
        beyond_the_edge("Japan's growth from 2010 to 2025?", last_years)
        returns ("JPN", "latest", 2024)
    """
    words_in_text = " " + " ".join(split_into_words(question)) + " "
    years = [int(year) for year in re.findall(r"\b(?:19|20)[0-9]{2}\b", question)]
    if not years:
        return None
    named = [economy for economy, names in ECONOMY_NAMES.items()
             if any(" " + name + " " in words_in_text for name in names)]
    editions = ["latest"]
    if contains_any(question, REVISION_WORDS):
        editions.append("archive")
    if not named:
        latest = max(year for (economy, edition), year in last_years.items()
                     if edition == "latest" and year is not None)
        return ("", "latest", latest) if max(years) > latest else None
    for economy in named:
        for edition in editions:
            last = last_years[(economy, edition)]
            if last is None or max(years) > last:
                return economy, edition, last
    return None
```

```python
def beyond_the_edge_message(edge):
    """
    Say which data end where, for a question escalated as beyond the data.

    Example:
        beyond_the_edge_message(("JPN", "latest", 2024))
        returns "The data here for Japan end in 2024, so later years are not available."
    """
    economy, edition, last = edge
    if last is None:
        return (f"The {edition} edition used here has no data for {DISPLAY_NAMES[economy]}, "
                f"so its figures cannot be compared across editions.")
    name = DISPLAY_NAMES.get(economy, "any economy")
    if edition == "archive":
        return (f"The archive edition used here ends in {last} for {name}, "
                f"so revisions after {last} cannot be compared.")
    return f"The data here for {name} end in {last}, so later years are not available."
```

**Three questions were changed on 6 November 2026.** Two were about years after the end of the data, which was not intended: the US spending components (question t-26, first "2022 to 2025") and NNI in the euro area (question t-31, first "2022 to 2026"). The author changed the last year in both to 2024 and kept their labels. The third, on Japan from 2010 to 2025 (question u-04), kept its wording, but its label was changed to out of scope. The first version of each is kept in the question's note. The language model's saved replies are to the first wording of t-26 and t-31.

The table shows how many questions are routed correctly after each round. A fair score is on questions written after the rules; a training score is on questions that were read before the rules were written.

| Rules | Question bank (out of 56) | First test set (out of 32) | Second test set (out of 16) |
| --- | --- | --- | --- |
| First rules (12.3) | 56 (training) | 19 (fair) | 6 (fair) |
| Revised rules (12.5.4) | 56 (training) | 26 (training) | 6 (fair) |
| Third-round rules (12.5.6) | 56 (training) | 26 (training) | 9 (training) |

Only the training scores rise. The fair score of the revised rules on the second test set is the same as that of the first rules, 6 of 16.

- **There are three fair scores here:** 19 of 32 and 6 of 16 for the first rules, and 6 of 16 for the revised rules. In each case, the questions were written after the rules, and scored once.
- **Three more questions are correct in the second test set.** They are the three about years after the end of the data (questions u-03, u-04 and u-13).
- **A fair score for the third-round rules came later,** from the ten new questions of Chapter 14: 4 of 10 (12.5.7).

### 12.5.7 Fourth round: names of economies from the knowledge graph

In Chapter 14 (on checking answers), ten new questions were written. With the third-round rules, six of them were not routed correctly. In five, the name of an economy was not in the list ("USA", "Euroarea", "Chinese", "Japanese"), so they were sent to the passages (route R4). The sixth was "How much was Japanese GDP in 2020 revised by in 2023?" (question f-06). The year 2023 was read as a year of data, and the archive edition ends in 2022, so the question was escalated.

The names of economies were kept in four places, and they were not the same:

| List | Names | Used for |
| --- | --- | --- |
| `ECONOMIES` (12.3) | The six names, with "us" and "uk" | The keyword rules |
| `ECONOMY_NAMES` (12.5.6) | The same, with "usa", "euroarea", "chinese", "japanese" and others | The check of the last year only |
| `EURO_MEMBER_NAMES` (12.5.4) | "ireland", "irish" | The rule for euro area members |
| The knowledge graph (Chapter 5, on hybrid search and the knowledge graph) | The label and aliases of each economy | Not used for routing |

In the fourth round, the names are kept in one place: the knowledge graph (built in Chapter 16, on the ontology pipeline). The label and aliases of each economy in `data/knowledge_graph/entities.csv` are its names. Ireland is an economy with one triple, `ireland member_of euro_area`, which replaces the list of member names. `DATA_CODES` gives the code in the data for each economy in the graph.

There are six more changes:

- **"States of the USA"** is an economy that is not in the data, so the question on the 50 US states is escalated (t-01).
- **"Better economy"** can be read in more than one way. As explained in 12.1, "better" is a thick concept: it describes and judges at once. Therefore, for "Is the USA a better economy than China?", the user is now offered sharper questions, on living standards, growth or productivity (u-16).
- **"Revision"** is now one of the words for a revision, so the figure for "What was the largest revision to USA real GDP in the sample?" is calculated using code (route R2) (f-04).
- **"Affected by" and "unmeasured"** are signs of a question on measurement. If an economy is mentioned too, the question goes to the passages (route R4), even if there are two economies (u-15).
- **A year after "revised … in"** is the date of a revision, not a year of data (f-06).
- **The word "us"** is one of the names of the United States, but it is also an ordinary word. With the earlier rules, "Can you tell *us* what Japan's GDP was in 2020?" was routed as a comparison of the United States and Japan. Now, *us* in small letters is ignored after words such as "tell", "give" and "show". It is still read as the United States in "us gdp in 2020".

One fault remains in the code of this chapter, which is kept simple. Phones often type a curly apostrophe (’). With it, "What was Japan’s GNI per head in 2019?" is routed as a definition question, because "Japan" is not found. In the demonstration version, curly marks are changed to straight ones before the question is routed.

The earlier rounds keep their own lists, so that their scores can still be reproduced.

`ragbook/ch12_routing.py`, the names, `load_economies`, `economies_in`, `data_years` and `route_question_graph`. `beyond_the_edge_graph` is `beyond_the_edge` with the names from the graph and the years from `data_years`.

```python
# The data's code for each Economy in the graph. Names are kept in the graph
# only; this table links each one to the rows of the data.
DATA_CODES = {"united_states": "USA", "euro_area": "EA21", "united_kingdom": "GBR",
              "china": "CHN", "india": "IND", "japan": "JPN", "ireland": "IRL"}

# Word lists added in the fourth round, each for one question that showed
# the gap (in brackets).
NOT_IN_DATA_FOURTH = OTHER_ECONOMIES + ["states of the usa", "states of the us"]   # t-01
VAGUE_FOURTH = VAGUE + ["better economy"]                                         # u-16
VINTAGE_FOURTH = VINTAGE + ["revision"]                                           # f-04
MEASUREMENT = ["affected by", "unmeasured"]                                       # u-15
REVISION_DATE = re.compile(r"\brevised\b[^?.]*?\bin ((?:19|20)[0-9]{2})\b")       # f-06

# In "Can you tell us...?", "us" is not the United States. It is left out, in
# small letters only, after these words.
US_PRONOUN = re.compile(r"\b((?:[Tt]ell|[Gg]ive|[Ss]how|[Ll]et|[Hh]elp)s?)\s+us\b")
```

```python
def load_economies(folder=GRAPH_FOLDER):
    """
    Read each economy's names and the euro area members from the graph.

    Returns a dictionary: "names" maps each data code to its names in lower
    case (label first, then aliases); "members" maps a member's code to the
    code of the economy it belongs to.

    Example:
        load_economies()["names"]["JPN"] returns ["japan", "japanese"]
        load_economies()["members"] returns {"IRL": "EA21"}
    """
    graph = KnowledgeGraph([], folder)
    names = {}
    for entity_id, entity in graph.entities.items():
        if entity["type"] == "Economy":
            names[DATA_CODES[entity_id]] = [name.lower() for name in graph.names(entity_id)]
    members = {}
    for triple in graph.triples:
        if triple["relation"] == "member_of":
            members[DATA_CODES[triple["subject"]]] = DATA_CODES[triple["object"]]
    return {"names": names, "members": members}
```

```python
def economies_in(question, names):
    """
    The codes of the economies a question names, matched as whole words.

    Example:
        economies_in("Is the USA richer than the euroarea?", load_economies()["names"])
        returns ["USA", "EA21"]
        economies_in("Can you tell us Japan's GDP?", load_economies()["names"])
        returns ["JPN"]
    """
    text = " " + " ".join(split_into_words(US_PRONOUN.sub(r"\1", question))) + " "
    return [code for code, economy_names in names.items()
            if any(" " + name + " " in text for name in economy_names)]
```

```python
def data_years(question):
    """
    The years a question asks data for. A year after "revised ... in" is the
    date of a revision, not a year of data, so it is left out.

    Example:
        data_years("How much was Japanese GDP in 2020 revised by in 2023?")
        returns [2020]
    """
    years = [int(year) for year in re.findall(r"\b(?:19|20)[0-9]{2}\b", question)]
    for date in REVISION_DATE.findall(question):
        years.remove(int(date))
    return years
```

```python
def route_question_graph(question, known_words, titles, last_years, economies):
    """
    The fourth-round rules: the third round's order, with the economies read
    from the graph and the word lists above. Members of the euro area count
    for the member rule only, as in the earlier rounds.

    Example:
        route_question_graph("Is the USA a better economy than China?", words, titles,
                             last_years, load_economies())
        returns ("AMB", "clarify", "too vague")
    """
    text = question.lower()
    words_in_text = " " + " ".join(split_into_words(question)) + " "
    named = economies_in(question, economies["names"])
    members = [code for code in named if code in economies["members"]]
    main = [code for code in named if code not in economies["members"]]
    code = ANY_CODE.search(question)
    if code:
        if code.group() in titles:
            return "Q1", "R1", "series code"
        return "OUT", "escalate", "series not in the data"
    if any(" " + name + " " in words_in_text for name in NOT_IN_DATA_FOURTH):
        return "OUT", "escalate", "economy not in the data"
    if CONDITIONAL.search(text):
        return "Q7", "R5>R2", "scenario (if ... had)"
    if beyond_the_edge_graph(question, last_years, economies):
        return "OUT", "escalate", "beyond the data"
    if members and data_years(question):
        return "Q1", "R2", "value lookup (euro area member)"
    if "components" in text and main:
        return "Q3", "R2", "compute (components)"
    if FORECAST.search(text):
        return "OUT", "escalate", "forecast"
    if ADVICE.search(text):
        return "OUT", "escalate", "policy advice"
    if contains_any(question, JUDGEMENT):
        return "OUT", "escalate", "judgement"
    if contains_any(question, SCENARIO):
        return "Q7", "R5>R2", "scenario"
    if contains_any(question, VAGUE_FOURTH) and not YEAR.search(question):
        return "AMB", "clarify", "too vague"
    if " now " in f" {text} " and " ago" in text:
        return "Q8", "R6", "two dates and an explanation"
    if contains_any(question, VINTAGE_FOURTH) and main:
        route = "R4+R2" if text.startswith("why") else "R2"
        return "Q4", route, "vintage"
    if contains_any(question, MEASUREMENT) and main:
        return "Q2", "R4", "measurement"
    if len(main) >= 2:
        route = "R4+R2" if contains_any(question, WHY) else "R2"
        return "Q5", route, "two economies"
    if main and text.startswith("what is"):
        return "Q6", "R4+R2", "definition and a figure"
    if main and contains_any(question, DRIVERS + ["how much of"]):
        return "Q3", "R2", "compute"
    if main and YEAR.search(question):
        return "Q1", "R2", "value lookup"
    words = topic_words(question)
    if words and sum(word in known_words for word in words) / len(words) < OUTSIDE_SHARE:
        return "OUT", "escalate", "outside the corpus"
    return "Q2", "R4", "definition (default)"
```

The table shows how many questions are routed correctly before and after the fourth round.

| Rules | Question bank (out of 56) | First test set (out of 32) | Second test set (out of 16) | Chapter 14 questions (out of 10) |
| --- | --- | --- | --- | --- |
| Third-round rules (12.5.6) | 56 (training) | 26 (training) | 9 (training) | 4 (fair) |
| Fourth-round rules (12.5.7) | 56 (training) | 25 (training) | 12 (training) | 10 (training) |

All the scores in the last row are training scores, because the rules were changed after every question in the table was read. The last fair score is 4 of 10, for the third-round rules on the questions of Chapter 14. So we do not know how well the final rules work on new questions. This is to be expected with a demonstration version. A full-scale production version should be tested regularly on new questions from each type of likely user, and the questions routed incorrectly should be read.

- **The first test set has one correct question fewer (25, not 26).** The question on the 50 US states (t-01) is now escalated on purpose, because the data have no figures for US states. Its label (route R4) is kept, so that the earlier scores stay the same. Therefore, it is counted as not correct.
- **Three more questions are correct in the second test set** (u-05, u-07 and u-16).
- **One question has the correct route but not the correct type.** For "What has been the trend in the employment rate in the UK, the USA, China, India and the euroarea in the last 4 years?" (question u-06), the route is correct (route R2), but the question type is a comparison (Q5) instead of a calculation (Q3), because more than one economy is mentioned.

## 12.6 Tests, glossary and links

### 12.6.1 Tests

The file `tests/test_ch12_routing.py` has 34 tests. They can be run without the language model: in six of them, its saved replies are read. Run them with `python -m pytest tests/test_ch12_routing.py -v`.

| Test | What is checked |
| --- | --- |
| Titles | There are 17 titles of series. One is compared word for word with the published title. |
| Names of economies | The names of economies are matched as whole words: "India" is not found in "Indiana". |
| Escalated first | Questions that ask for a forecast, policy advice or a judgement are escalated. For example, "Should the Bank of England cut interest rates?" is escalated. But "Should annual price and volume indices be chained?" is not, because it asks about a method, not a policy. |
| Name of a series | If the user asks for the name of a series, its title is given (route R1) only if the code is in the list. |
| More than one reading | For "Is the UK falling behind?", the user is offered sharper questions (clarify). With a year in the question, it is a comparison (Q5). |
| Outside the corpus | "What is the best restaurant in Dublin?" is escalated, because no other rule matches and most of its words are not in the corpus. |
| Score on the question bank | With the first rules, all 56 questions are routed correctly. |
| File of the first test set | There are 32 questions, and 5 of them are out of scope. |
| Score on the first test set | With the first rules, 19 of 32 questions are routed correctly. |
| Labels | Every question type and route in the question bank and the first test set is one of those in 12.2.1. |
| Examples | The 11 examples in the prompt have every question type, and are not in the test set. |
| Messages | The instructions come first, then the examples as earlier turns, then the question. |
| Reading the reply | The question type and the route are found in a reply. If they are not there, the result is "none". |
| Settings | The temperature is 0, the limit is 20 tokens and the seed is 42. |
| Without the language model | If a function that always replies "Q2 R4" takes the place of the language model, each question is given those labels. |
| Saved replies | There are 77 replies. The scores in 12.4.4 are correct, and so is the list of seven questions that are not routed correctly by either method. |
| The two methods compared | Both are correct on 9 questions, only the rules on 10, only the language model on 6, and neither on 7 (sign test, p = 0.45). The counts of escalated questions in 12.4.4 are correct. |
| The two methods, second test set | Both are correct on 4 questions, each on 2 more, and neither on 8. Question u-01 is routed correctly with the first rules and wrongly with the revised ones. |
| Both methods combined | The language model's reply is used for 21 questions, and 16 of 32 are routed correctly. |
| Other counts in 12.5.3 | The default is correct for 12 of 17 questions, seven results are lost and four gained. The other way of combining the methods gives 20 of 32. |
| Revised rules | If the question has a link with a World Bank series code, the title of the series is given (route R1). An unknown code, another economy or a year after 2025 is escalated. "Irish" with a year is a lookup question. |
| Scores of the revised rules | The scores are 56 of 56 and 26 of 32, and the six questions not routed correctly are those listed in 12.5.4. |
| Messages to the user | Every rule that escalates a question has a reason and a message. |
| Second test set | There are 16 questions. With the first rules and with the revised rules, 6 are routed correctly. |
| Last years | In the latest edition, the last year is 2024 for Japan and 2025 for the UK. In the archive edition, it is 2022 for the US, and Ireland is not included. |
| Ragged edge | A question on Japan to 2025 is after the end of the data; the same question on the UK is not. A question on Ireland's revisions is compared with the archive edition. The message includes the economy and its last year. |
| Scores of the third-round rules | The scores are 56 of 56, 26 of 32 and 9 of 16. |
| Saved replies, second test set | There are 16 replies. 6 of 16 are correct with the language model alone, and 6 of 16 with the rules first. |
| Economies from the graph | The names of Japan are "japan" and "japanese", and Ireland is a member of the euro area. "USA" and "euroarea" are found. |
| "Tell us" | In "Can you tell us what Japan's GDP was in 2020?", "us" is not read as the United States. In "us gdp in 2020", it is. |
| Date of a revision | In "revised by in 2023", 2023 is not counted as a year of data. |
| Fourth-round rules | The other changes in 12.5.7 work as described. A question on Japan to 2025 is still escalated. |
| Scores of the fourth-round rules | The scores are 56 of 56, 25 of 32, 12 of 16 and 10 of 10. |
| Known faults | "What was GDP in Chile in 2020?" goes to the passages, and with a curly apostrophe "Japan" is not found, as described in 12.5.4 and 12.5.7. If a fault is corrected, this test fails, so that the text is changed too. |

### 12.6.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Cached answer and fall-back rule are explained where they are first used.

### 12.6.3 Links

- [World Bank Indicators API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation): the source of the 17 series titles
- [Ollama API: chat](https://github.com/ollama/ollama/blob/main/docs/api.md#generate-a-chat-completion): the request sent to the language model in 12.4
- Bernard Williams, *Ethics and the Limits of Philosophy* (Harvard University Press, 1985): the term "thick concept"
- Diane Coyle, *The Measure of Progress: Counting What Really Matters* (Princeton University Press, 2025), chapter 9, p. 261: economic measures, GDP included, as thick concepts
- Anna Alexandrova and Mark Fabian, ["Democratising Measurement: Or Why Thick Concepts Call for Coproduction"](https://link.springer.com/article/10.1007/s13194-021-00437-7), *European Journal for Philosophy of Science* 12, 7 (2022)
- Chapter 11 (settings and saving replies); Chapter 14 (checking answers); front matter, "Lessons for a production version" (fine-tuning a router)
