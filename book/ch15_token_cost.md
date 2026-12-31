# Chapter 15 — Monitoring token cost

## 15.1 The purpose of this chapter

The purpose of this chapter is to show what an answer costs, and at which step the cost arises. The work of a language model is counted in **tokens**. A token is a word or part of a word. **Tokens in** are what is sent to the language model: the instructions, the question, the template part and the passages. **Tokens out** are its reply.

Every step is recorded, so it can also be shown afterwards how an answer was made, and what it cost.

How tokens are paid for depends on where the language model runs. If it runs on the provider's computers, each token costs money. If it runs on a laptop, as here, the cost is time.

**The main results,** for the 24 questions of Chapter 14 (on checking answers), in the third run:

- **Almost all the cost is in the explanations.** They took 34.9 minutes and 66,917 tokens. All the other steps together took less than a tenth of a second and no tokens.
- **A question with figures and an explanation took about two minutes** on the laptop.
- **Nearly half of the tokens (45%) were for retries.** Only one retry gave an explanation with reasons, and it was wrong.

So one more figure costs almost nothing to supply, and one more explanation is expensive. A business can therefore decide for which questions an explanation is worth its cost.

**What is not measured.** There are other costs: people's time, and the cost to build and run the calculation model, the ontology pipeline and the rules. They can be important, but they are not the subject of this chapter. For AI agents, one framework has 13 types of cost, and computing is only one of them (Wharton AI & Analytics and Accenture, 2026).

The same report found that more than 90% of tasks do not usually require the most advanced language models. In the Governed RAG (retrieval-augmented generation), most steps do not use a language model at all.

**Where the figures come from.** The language model is not run in this chapter. All the figures are from the replies saved in Chapters 11 to 14. The cost is given in tokens and seconds, not in money, because prices differ between providers and change often. To find the cost in money, multiply the tokens in and the tokens out by the provider's price for each.

The 24 questions are 14 from the question bank (ids that start with q) and ten new ones, written later as a fair test (ids that start with f). The ids are given only so that a result can be checked in the files. There is no need to look them up.

The main sections of this chapter are:

1. **The cost of each route** (15.2), in tokens and seconds.
2. **The trace** (15.3): one line for each step of each question.
3. **Two settings chosen by the user** (15.4): the use mode and the reply length.
4. **The review list** (15.5): what went wrong, for a person to read, and what should be monitored.
5. **The main scores of the demonstration version** (15.6), each marked as training or fair.

**Code file:** `ragbook/ch15_token_cost.py`

## 15.2 The cost of each route

### 15.2.1 Principles

The purpose of this section is to compare the cost of the tokens and the time for each route. Then a team can see where a cheaper method could be used. The cost of a route is the average for each question, retries included. A question that is answered without the language model counts as zero.

### 15.2.2 Code

```python
def model_calls(records):
    """
    Every call to the language model in a saved run, as a list of dicts
    with the question id, tokens in, tokens out and seconds. A Chapter 14
    record has one call per attempt; other chapters' records are one call
    each.

    Example:
        model_calls(load_answers(RERUN_FILE))[0]
        returns {"id": "q6-01", "tokens_in": 1506, "tokens_out": 9, "seconds": 60.5...}
    """
    calls = []
    for record in records:
        attempts = record["attempts"] if "attempts" in record else [record]
        for attempt in attempts:
            calls.append({"id": record["id"], "tokens_in": attempt["prompt_tokens"],
                          "tokens_out": attempt["reply_tokens"], "seconds": attempt["seconds"]})
    return calls
```

```python
def cost(calls, questions):
    """
    Tokens in, tokens out and seconds for a set of calls: the totals
    and the averages per question. Questions with no call (lookups) count
    in the averages, because they are answered at no cost in tokens.

    Example:
        cost([{"id": "a", "tokens_in": 800, "tokens_out": 200, "seconds": 50.0}], 2)
        returns {"questions": 2, "calls": 1, "tokens_in": 800, "tokens_out": 200,
                 "seconds": 50.0, "in_per_question": 400.0, "out_per_question": 100.0,
                 "seconds_per_question": 25.0}
    """
    tokens_in = sum(c["tokens_in"] for c in calls)
    tokens_out = sum(c["tokens_out"] for c in calls)
    seconds = sum(c["seconds"] for c in calls)
    per = max(questions, 1)
    return {"questions": questions, "calls": len(calls), "tokens_in": tokens_in,
            "tokens_out": tokens_out, "seconds": seconds, "in_per_question": tokens_in / per,
            "out_per_question": tokens_out / per, "seconds_per_question": seconds / per}
```

```python
def route_of(question):
    """
    The route a question is costed under: R2 lookups (class Q1) apart from
    R2 questions that get an explanation.

    Example:
        route_of({"route": "R2", "class": "Q1"}) returns "R2 lookup"
    """
    if question["route"] == "R2" and question["class"] == "Q1":
        return "R2 lookup"
    return question["route"]
```

```python
def retry_cost(records):
    """
    What retries added in a Chapter 14 run: tokens and seconds of first
    attempts, and of second attempts. A retry sends the first conversation
    again, with the reply and the problems, so it has more tokens in.
    """
    first = [r | {"attempts": r["attempts"][:1]} for r in records if r["attempts"]]
    second = [r | {"attempts": r["attempts"][1:]} for r in records if len(r["attempts"]) > 1]
    return {"first": cost(model_calls(first), len(first)),
            "retry": cost(model_calls(second), len(second))}
```

### 15.2.3 Annotations

- For every call to the language model, three values are saved with the reply: `prompt_tokens` (tokens in), `reply_tokens` (tokens out) and `seconds`. In `model_calls`, a saved reply of Chapter 14 has one call for each attempt; in the other chapters, each saved reply is one call.
- In `cost`, the totals are divided by the number of questions, not by the number of calls. So a retry raises the cost of the question.
- `r | {...}` makes a copy of a saved reply with only some of its attempts.
- The **context window** is the largest number of tokens that can be sent and written in one call. It is 4,096 in Chapters 11 to 13. In the third run of Chapter 14 it is 8,192, because the longest prompt has 4,114 tokens.

### 15.2.4 What each route costs

The table shows the cost of each route for one question, on average. The language model is small and runs on a laptop (qwen3:4b-instruct). Lower is better in the three columns on tokens and seconds.

| How the question is answered (route) | Questions in the run | Tokens in, per question | Tokens out, per question | Seconds per question (on a laptop) | Run |
| --- | --- | --- | --- | --- | --- |
| Title of a series, copied from a list (R1) | — | 0 | 0 | 0 | No language model |
| A question for the user, or a message that an expert is needed (clarify, escalate) | — | 0 | 0 | 0 | No language model |
| Single figure, without an explanation (R2, lookup) | 3 | 0 | 0 | 0 | Chapter 14, third run |
| Calculation with inputs read from the question, with an explanation (R5>R2) | 1 | 289 | 9 | 3.3 | Chapter 14, third run |
| Definition from the passages, short reply (R4) | 32 | 772 | 80 | 30.2 | Chapter 11 |
| Definition from the passages, full reply (R4) | 32 | 779 | 307 | 69.3 | Chapter 11 |
| Question answered from the passages, with a checked explanation (R4) | 3 | 1,446 | 209 | 59.4 | Chapter 14, third run |
| Figures and passages, with an explanation (R4+R2) | 6 | 3,286 | 165 | 99.1 | Chapter 14, third run |
| Figures, with an explanation (R2) | 11 | 3,573 | 150 | 119.7 | Chapter 14, third run |

The routes without a language model have no cost in tokens, and take less than a tenth of a second. The most expensive route is figures with an explanation: about two minutes, because the template part and up to five passages are sent each time. A short answer from passages takes less than half as much time as a full one.

In Chapters 12 and 13, a language model was also tried for routing and for reading the question. The next table shows what each call cost. Again, lower is better.

| What the language model was used for | Calls | Tokens in, per call | Tokens out, per call | Seconds per call (on a laptop) |
| --- | --- | --- | --- | --- |
| Choosing the route (Chapter 12) | 77 | 838 | 5 | 2.6 |
| Reading the economy, the year and the measure (Chapter 13) | 68 | 1,031 | 46 | 12.2 |
| Writing the whole reply (Chapter 13) | 14 | 347 | 88 | 21.7 |

Reading a question with the language model takes about 12 seconds, before any figure is found. The rules take less than a thousandth of a second, but they make more errors on new questions: 2 of 20 are correct with the rules, and 9 of 20 with the language model (13.4).

**A longer prompt and a longer reply both take more time.**

- **The reply:** in Chapter 11, almost the same prompts were sent for full and short replies. With short replies, tokens out fell from 307 to 80, and the time from 69 to 30 seconds.
- **The prompt:** for the question on the last revision to China's real NNI (f-05), 4,114 tokens were sent, because the figures for every year were listed. The reply had only 145 tokens, but it took 247 seconds.

**Rules use no tokens, but people have to maintain them.** For routing with the language model, 838 tokens were sent to get a reply of 5. With rules, no tokens are used, but a person has to write the rules, test them and keep them up to date.

**Was the retry worth its cost?** Not in this test. The 15 retries used 45% of the tokens and 21% of the time. Five explanations then passed, but four of them were only the fixed sentence ("No explanation is available from the passages"). The fifth had reasons, but its conclusion was wrong (14.8.3). In a full-scale production version, this should be measured again with a larger language model. If the result is the same, the retry should be dropped.

**What will more users cost?** To estimate, multiply the cost of each route by the number of questions. For example, 1,000 questions with figures and an explanation would use about 3.7 million tokens (3,573 in and 150 out for each). The point is that the cost of more use can be estimated before the money is spent.

## 15.3 The trace

### 15.3.1 Principles

The purpose of a **trace** is to show how each reply was made. It is a file with one line for each step of each question: what was done, the result, the time and the tokens. If a reply is wrong, the trace can be used to find the step where the error was made. This is part of "track", the last of the four steps of issue management (14.1). For an audit, it is also the evidence for an old answer.

This trace was made after the run, not during it. The steps in code were run again and timed. The explanations, with their tokens and seconds, were copied from the saved replies. For each question, the trace also shows if the steps in code still give the same result as in the run. In a full-scale production version, the trace would be written while the question is answered.

### 15.3.2 Code

```python
def step_line(question_id, step, settings, outputs, seconds, timed_on,
              tokens_in=0, tokens_out=0):
    """
    One line of the trace: the question, the step, the user's settings,
    what the step produced, its seconds and tokens, and where the seconds
    were measured.
    """
    return {"question_id": question_id, "step": step, "settings": settings, "outputs": outputs,
            "seconds": round(seconds, 4), "tokens_in": tokens_in, "tokens_out": tokens_out,
            "timed_on": timed_on}
```

```python
def trace_question(question, parameters, saved, settings, context):
    """
    The trace of one question: one line per step, in the order the reply
    is built. The steps in code are run again and timed here; the attempts
    at an explanation are copied from the saved laptop run, with their
    tokens and seconds.
    """
    qid, text = question["id"], question["question"]
    lines = []
    found, seconds = timed(route_question_graph, text, context["known_words"],
                           context["titles"], context["last_years"], context["economies"])
    lines.append(step_line(qid, "route", settings,
                           {"class": found[0], "route": found[1], "rule": found[2],
                            "route_used": question["route"]}, seconds, TIMED_HERE))
    lines.append(step_line(qid, "read question", settings,
                           {k: parameters[k] for k in ("economies", "years", "measures", "editions")},
                           0.0, "labelled parameters (Chapter 13); no reading step was run"))
    (kept, withheld), seconds = timed(licence_filter, context["corpus"], settings["use_mode"])
    lines.append(step_line(qid, "licence filter", settings,
                           {"kept": len(kept), "withheld": [w["id"] for w in withheld]},
                           seconds, TIMED_HERE))
    (groups, problems, _, escalated), seconds = timed(fetch, parameters, context["last_years"])
    lines.append(step_line(qid, "NNI model", settings,
                           {"figures": sum(len(g) for g in groups.values()), "problems": problems,
                            "escalate": escalated}, seconds, TIMED_HERE))
    locked, seconds = timed(locked_block, text, parameters, context["last_years"],
                            context["definitions"])
    lines.append(step_line(qid, "locked block", settings,
                           {"measures": locked["measures"], "premise": locked["premise"],
                            "same_as_saved_run": locked["text"] == saved["locked"]["text"]},
                           seconds, TIMED_HERE + " (includes the NNI model again)"))
    (evidence, _, _), seconds = timed(evidence_for, text, locked, question["route"],
                                      question["class"], context["corpus"], context["graph"],
                                      context["definitions"], settings["use_mode"])
    lines.append(step_line(qid, "evidence", settings, {"ids": [p["id"] for p in evidence],
                                                       "same_as_saved_run": [p["id"] for p in evidence]
                                                       == saved["evidence"]},
                           seconds, TIMED_HERE))
    for number, attempt in enumerate(saved["attempts"], start=1):
        lines.append(step_line(qid, f"explanation, attempt {number}", settings,
                               {"failed_checks": failed_checks(attempt["checks"])},
                               attempt["seconds"], LAPTOP_RUN, attempt["prompt_tokens"],
                               attempt["reply_tokens"]))
    lines.append(step_line(qid, "status", settings, {"status": saved["status"]}, 0.0, TIMED_HERE))
    return lines
```

### 15.3.3 Annotations

- `timed` runs a function, and returns its result and the seconds it took, measured with `time.perf_counter`.
- In the trace file, the step names are those of the code. For example, `locked block` is the template part, and `evidence` is the choice of passages.
- The questions of Chapter 14 were run with labelled parameters, so the step `read question` has zero seconds, and a note says so.
- `same_as_saved_run` shows if a step that is run again gives the same result as in the run.
- The step `route` has both the route given by the rules and the route used in the run. The final routing rules (12.5.7) give all 24 questions the route that was used in the run.
- The data of the NNI model are loaded once for all the questions, in about 0.03 seconds.
- The trace is saved in `data/traces/`, with the other results. The log of withheld passages (Chapter 8, on filters) is in `logs/`, which is not published.

### 15.3.4 What a trace shows

Each question has seven to nine lines: seven if no explanation is asked for, eight with one attempt at an explanation, and nine with a retry. The trace of the 24 questions has 204 lines. The table shows the nine lines of one question: "How has the estimate of India's GNI per head for 2016 changed between data vintages?" (question q4-01).

| Step | Result | Seconds | Tokens in | Tokens out |
| --- | --- | --- | --- | --- |
| 1. Choose the route | Figures, with an explanation (R2), by the rule for questions on revisions | less than 0.001 | 0 | 0 |
| 2. Read the question | India, 2016, GNI per head at PPP, two editions (already known in the test) | 0 | 0 | 0 |
| 3. Keep the passages with a suitable licence | 57 kept, none withheld | less than 0.001 | 0 | 0 |
| 4. Get the figures from the NNI model | Two figures | less than 0.001 | 0 | 0 |
| 5. Write the template part | The same as in the run | less than 0.001 | 0 | 0 |
| 6. Choose the passages for the explanation | Four passages | less than 0.001 | 0 | 0 |
| 7. Explanation, first attempt | Three checks failed: direction words, remarks about the passages, citations | 93.1 | 1,706 | 128 |
| 8. Explanation, retry | Two checks failed: remarks about the passages, citations | 28.2 | 2,031 | 73 |
| 9. Status | The explanation was dropped | 0 | 0 | 0 |

The figures were ready in less than a thousandth of a second. The two explanations took two minutes, and both failed. The user saw the figures and the message that no explanation could be shown.

**After a change, the trace shows which replies are different.** The passages are still the same for all 24 questions. The template part is the same for 17. For the other seven, something was corrected after the run: a data quality rating or its reason (four questions), the sentence that the measure is only the nearest one (three), or the correction of a wrong assumption (one). One question had two of these changes. This is useful in practice: a team can see the effect of a new rule before users do.

## 15.4 Two settings chosen by the user

### 15.4.1 Principles

The user chooses two settings, and both change what an answer costs and contains:

- **The use mode,** commercial or non-commercial, decides which passages may be used (Chapter 8).
- **The reply length,** full or short, decides how long the answer is (Chapter 11, on prompts and settings).

Both are recorded in every line of the trace, so that it is known how a reply was made. If a setting is not known, the program stops with an error. A default is not used, because the user would not know which setting was applied.

### 15.4.2 Code

```python
def user_settings(use_mode="non-commercial", role="analyst"):
    """
    The two settings a user chooses, in one dictionary. The use mode
    decides which passages may be used (Chapter 8's licence
    filter); the role decides how long a reply from passages may be
    (Chapter 11). An unknown value raises an error rather than falling
    back to a default.

    Example:
        user_settings("commercial", "executive")
        returns {"use_mode": "commercial", "role": "executive"}
    """
    if use_mode not in USE_MODES:
        raise ValueError(f"Unknown use mode {use_mode!r}: choose from {sorted(USE_MODES)}")
    if role not in ROLE_LENGTH:
        raise ValueError(f"Unknown role {role!r}: choose from {sorted(ROLE_LENGTH)}")
    return {"use_mode": use_mode, "role": role}
```

In the code, the reply length is called `role`, with the values `analyst` (full) and `executive` (short).

### 15.4.3 What the settings change

For commercial use, different passages are sent for 13 of the 24 questions, because the licences of some passages do not allow commercial use (Chapter 8). So a commercial user can get a different explanation, or none. The figures are the same for both.

A short reply takes less than half the time of a full one (15.2.4). The explanations of Chapter 14 have one limit, 120 words, for both reply lengths.

## 15.5 The review list

### 15.5.1 Principles

The purpose of the **review list** is to show a person what went wrong, in one place. It has one row for each problem that a check found, each dropped explanation and each question that was passed to an expert. For example, one row says that the first sentence of an explanation, on output per hour worked in India, has no citation. The horizontal domain expert reads the list, finds the problems that occur most often, and corrects their cause.

**The list has a limit.** It has only what the checks found. In the third run, two explanations with reasons were shown, and one of them was wrong (14.8.3). It passed the checks in the end, so the list does not show that it is wrong. Therefore, in a full-scale production version, a sample of the explanations that pass should be read too.

### 15.5.2 Code

```python
def review_list(saved_records):
    """
    Every problem the horizontal domain expert should see, one row each: each problem
    found by a check, in words, for each attempt; each dropped
    explanation; and each escalation. Rows for an attempt give its tokens
    and seconds, so a retry shows what it cost.
    """
    rows = []
    for record in saved_records:
        for number, attempt in enumerate(record["attempts"], start=1):
            for check, problems in attempt["checks"].items():
                for problem in problems:
                    rows.append({"question_id": record["id"], "attempt": number, "check": check,
                                 "problem": problem,
                                 "tokens": attempt["prompt_tokens"] + attempt["reply_tokens"],
                                 "seconds": attempt["seconds"]})
        if record["status"] == "dropped":
            rows.append({"question_id": record["id"], "attempt": None, "check": "dropped",
                         "problem": "explanation dropped after the retry", "tokens": 0, "seconds": 0})
        if record["locked"]["escalate"]:
            rows.append({"question_id": record["id"], "attempt": None, "check": "escalated",
                         "problem": "passed to the vertical domain expert", "tokens": 0, "seconds": 0})
    return rows
```

```python
def count_by_check(rows):
    """
    How many problems each check found, and on how many questions.

    Example:
        count_by_check([{"question_id": "a", "check": "numbers"},
                        {"question_id": "a", "check": "numbers"}])
        returns {"numbers": {"problems": 2, "questions": 1}}
    """
    counts = {}
    for row in rows:
        entry = counts.setdefault(row["check"], {"problems": 0, "questions": set()})
        entry["problems"] += 1
        entry["questions"].add(row["question_id"])
    return {check: {"problems": e["problems"], "questions": len(e["questions"])}
            for check, e in counts.items()}
```

### 15.5.3 What the list shows

For the third run of the test (14.8.3), the list has 107 rows. The table shows what they are, with the largest number first.

| What was found | Rows (out of 107) | Questions (out of 24) |
| --- | --- | --- |
| Problems with citations: none, an id that was not given, or a passage that does not support the sentence | 66 | 15 |
| Remarks about the passages | 13 | 8 |
| Direction words, such as "rose" | 12 | 4 |
| Explanation dropped | 10 | 10 |
| Numbers that were not given | 4 | 2 |
| Question passed to an expert | 2 | 2 |

Most of the rows are about citations, so this is where to start: better instructions, or a language model that follows them better. The table counts problems, not wrong explanations: some rows are false alarms (14.7.2).

Two questions were passed to an expert, because part of the data was missing: how public services are measured in each economy, and hours worked for 2024. This is decided by a rule, so it uses no tokens.

### 15.5.4 What should be monitored

Cost is only one thing to monitor. The table shows what a team should measure regularly in a full-scale production version, and who acts when a figure changes. The order is by importance.

| What is monitored | How it is measured (unit) | When to act | Who acts |
| --- | --- | --- | --- |
| 1. Data quality | Figures rated Low, and series that are late or fail their data contract (% of all) | More figures are rated Low, or more series are late or fail their contract | Vertical domain expert |
| 2. Reading of questions | Readings corrected by the user (% of questions) | Users correct the reading more often | Horizontal domain expert |
| 3. Explanations | Explanations dropped, and explanations judged wrong in a sample (% of each) | More are dropped, or more in the sample are wrong | Both experts |
| 4. Questions not answered | Questions with no answer (% of questions) | More questions have no answer, or the same question returns | Vertical domain expert |
| 5. Cost | Tokens and seconds (average per question, for each route) | A question takes more tokens or more time than before | Horizontal domain expert |

Data quality is primary, for two reasons. An error in reading a question usually affects one answer, but an error in the data affects every answer that uses that figure. For example, if Japan's GDP is wrong, so is every comparison with Japan. It is also harder to notice: the later checks compare the explanation with the figure, and do not ask if the figure itself is correct.

A change in these figures is not always a sign of an error. For example, the share of figures rated Low is higher after a new country with less detailed data is added. Nothing is wrong, but the users should know. Therefore, a person first finds the reason for the change, and only then decides what to do.

In the demonstration version, the data are fixed. So it is enough to check them once: each figure has a rating, and data that do not meet their data contract are stopped by a check. In a full-scale production version, new data arrive regularly and users ask new questions every day. Therefore, the same checks have to be repeated, and the results compared over time.

## 15.6 The main scores of the demonstration version

### 15.6.1 Training scores and fair scores

The purpose of this section is to show the main scores of the demonstration version in one place, so that it is clear where to improve first. A **training score** is on questions that were read while the rules were written, so it is too high as a guide to new questions. A **fair score** is on questions written after the rules were fixed, and scored once. It is the better guide to what a user would get.

### 15.6.2 The scores

The table shows what was scored in Chapters 8 to 14, with the fair scores first. Each score is a number of correct results out of the number tested, so higher is better.

| Chapter | What was scored | Score | Training or fair |
| --- | --- | --- | --- |
| 12 | Questions given the correct type and route: first test, first version of the rules | 19 of 32 | Fair |
| 12 | The same: second test, after a revision of the rules | 6 of 16 | Fair |
| 12 | The same: third test, the rules before the last change | 4 of 10 | Fair |
| 13 | Questions for which the correct figures were found, read with keyword rules | 2 of 20 | Fair |
| 13 | The same, read with the language model | 9 of 20 | Fair |
| 14 | Explanations with reasons that were shown, first run | 0 of 10 | Fair |
| 13 | Questions in which every part was read correctly, with the final method | 32 of 78 | New questions, written before the rules |
| 8 | Questions for which the vector database and the filter in code gave the same top three passages | 32 of 32 | Training |
| 10 | Definition questions with a gold passage in the top three | 31 of 32 | Training |
| 12 | Questions in the question bank given the correct type and route | 56 of 56 | Training |
| 12 | Questions of the third test given the correct type and route, final rules | 10 of 10 | Training |
| 13 | Whole replies by the language model without an unsupported number | 13 of 14 | Training |
| 14 | Cited sentences that the author judged to be supported (the check agreed with him on 16) | 19 of 20 | Training |
| 14 | Explanations with reasons that were shown, second and third runs | 2 of 10 in each | Training |

One score is neither fair nor training. The 78 questions were not used to write the final rules for reading a question, but they were written before those rules, not after.

**What do the scores show?** The lowest scores are at the start and at the end: reading and routing a new question, and writing an explanation. The search has high scores, but they are all training scores.

**So what?** The two low scores do not have the same effect on the user.

- **If a question is read wrongly,** every later step can be correct and the answer is still to a different question. This is the more serious error. Therefore, the user is shown how the question was read, and can correct it.
- **If an explanation fails the checks,** it is dropped. The user still gets the figures, with their sources and ratings, but without the reasons.

Hence, a full-scale production version should start with the reading of questions: more aliases in the controlled vocabulary (Chapter 16), and real questions from users. The whole order of steps is in Chapter 17 (17.8).

**Which scores can be trusted?** For routing, the rules gave the correct route for all 56 questions that were read while the rules were written, but for only 19 of 32 new ones. A training score shows that the rules do what they were written to do. Only a fair score shows how they work on new questions. So the first question to ask about any score of an AI application is: were these questions read before the rules were written?

## 15.7 Tests, glossary and links

### 15.7.1 Tests

The file `tests/test_ch15_token_cost.py` has 21 tests. They can be run without the language model, because its saved replies are read. Run them with `python -m pytest tests/test_ch15_token_cost.py -v`. Some rows of the table are about more than one test.

| Test | What is checked |
| --- | --- |
| Tokens and seconds | They are counted from every saved run. The third run of Chapter 14 has 36 calls and takes 34.9 minutes. |
| Average cost | A question without a call counts as zero in the average. |
| Single figures | A question that asks for a single figure uses no tokens. |
| Retries | There are 21 first attempts and 15 retries, and they are counted separately. |
| Reply length | A short reply has fewer than half the tokens of a full one. |
| Settings | An unknown use mode or reply length stops the program with an error. |
| Lines of the trace | There is one line for each step, and the two settings are in every line. The 24 questions have 204 lines. |
| Steps run again | The passages are the same as in the run for all 24 questions, and the template part for 17. |
| Tokens in the trace | Only the lines for an explanation have tokens. |
| Commercial use | The passages are different for 13 of the 24 questions. |
| Review list | It has 107 rows, with the counts in 15.5.3, and each row for an attempt has its tokens. |
| Scores | Every score in the code is marked as training or fair, and is in the table in 15.6.2. |

### 15.7.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Token, tokens in and tokens out are explained in 15.1.

### 15.7.3 Links

- *What Does Agentic AI Really Cost? A Task-Level Framework for Enterprise Investment*, [Wharton AI & Analytics and Accenture, 16 November 2026](https://knowledge.wharton.upenn.edu/special-report/wharton-accenture-agentic-cost-framework/). The 13 types of cost are in the appendix of the full report.
- [Ollama API: the counts returned with each reply](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Python `time.perf_counter`](https://docs.python.org/3/library/time.html#time.perf_counter)
- [JSON Lines](https://jsonlines.org/)
- Code: `ragbook/ch15_token_cost.py`; tests: `tests/test_ch15_token_cost.py`
- The trace: `data/traces/ch15_traces.jsonl`
- The saved runs: `data/answers/ch11_answers.jsonl`, `data/answers/ch12_router_replies.jsonl`, `data/answers/ch13_parameter_replies_second.jsonl`, `data/answers/ch13_replies.jsonl` and `data/answers/a5_explanations.jsonl` (the third run of Chapter 14)
- The reading of the 78 questions: `data/answers/a5_reading_scores_test.json`
- Repository: [github.com/lavanito/python-rag-textbook](https://github.com/lavanito/python-rag-textbook)
