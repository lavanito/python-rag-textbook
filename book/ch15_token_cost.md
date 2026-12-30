# Chapter 15 — Monitoring token cost

## 15.1 The purpose of this chapter

This chapter monitors token cost. Every call to a language model is paid for in tokens: on a hosted language model in money, on the laptop in time. So the chapter counts the tokens and seconds each answer uses, at each step and on each route.

A **token** is a word or part of a word: the unit of a language model's input and output. **Tokens in** are what the language model is sent (instructions, question, template part, passages); **tokens out** are its output. Ollama reports both for every call, and Chapters 11 to 14 saved them with the seconds each call took.

The canvas, from the saved runs:

- The language model uses every token and almost all the time. For the 24 questions of Chapter 14, rerun on 22 November 2026, the language model's 36 calls took 34.9 minutes and 66,917 tokens; the steps in Python took under a tenth of a second.
- Lookup questions, series titles, clarifying and escalation cost no tokens. They are answered by code.
- A question with figures and an explanation (route R2) cost about 3,600 tokens in and 120 seconds on the laptop.
- Retries were 15 of the 36 calls and 45 per cent of the tokens. They gave one more explanation that was not the fixed sentence (f-08), which the vertical domain expert judged a fault.

What the chapter builds:

1. **Tokens and seconds per route** (15.2), from the saved runs.
2. **One line per step** (15.3): a file with one line for each step of each question.
3. **The user's two settings** (15.4): use mode and reply length, recorded on every line.
4. **The list for review** (15.5): every failed check, retry, dropped explanation and escalation, with what each retry cost.
5. **The scores already measured** (15.6), each labelled training or fair.
6. **Lessons for a production version** (15.7).

Cost is shown in tokens and laptop seconds only, with no hosted price (the horizontal domain expert, 16 November 2026). No language model is run in this chapter: the lines of the trace are built from the saved runs (the horizontal domain expert, 16 November 2026). The Chapter 14 questions were rerun on 22 November 2026 with the current code, before the demonstrator is built (decision 20); this chapter uses that run.

Tokens and seconds measure one part of the cost: running the language model. People's time is not counted: building the system, maintaining the rules and data, reading the review list and answering escalations (see "Who does what" in the front matter).

A study of agent costs in large firms counts the language model as one of 13 cost parts. It finds that most tasks can use a smaller, cheaper language model (*What Does Agentic AI Really Cost?*, Wharton AI & Analytics and Accenture, November 2026); here, most steps use no language model at all.

## 15.2 Tokens and seconds per route

### 15.2.1 Principles

Each saved run records, for every language model call, `prompt_tokens` (tokens in), `reply_tokens` (tokens out) and `seconds`. A Chapter 14 record has one call per attempt: one, or two with a retry.

The cost of a route is the sum over its questions, divided by the number of questions. A question that makes no call counts with zero, so a route of lookup questions costs nothing per question.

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
    Tokens in, tokens out and seconds for a set of model calls: the totals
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

- `model_calls` treats every saved run the same way: a record either has attempts or is one call.
- `cost` divides by the number of questions, not calls, so retries raise the cost per question.
- `r | {...}` makes a copy of a record with only some of its attempts.

### 15.2.4 Results

By route, on the laptop (qwen3:4b-instruct). The rows for R2, R4+R2, R5>R2 and R4 with figures are the rerun of the Chapter 14 questions (22 November 2026, 24 questions, a context of 8,192 tokens); the rows for answers from passages are Chapter 11's run (30 October 2026, 400-token limit).

| Route | What answers it | Questions | Tokens in per question | Tokens out per question | Seconds per question |
| --- | --- | --- | --- | --- | --- |
| R1 | Code copies the published series title | — | 0 | 0 | 0 |
| R2, lookup question (question type Q1) | Code calculates the figure; no explanation | 3 | 0 | 0 | 0 |
| R2 | Code; the language model's explanation | 11 | 3,573 | 150 | 119.7 |
| R4+R2 | Code and passages; the language model's explanation | 6 | 3,286 | 165 | 99.1 |
| R5>R2 | Code; the language model's explanation | 1 | 289 | 9 | 3.3 |
| R4, Chapter 14 | Passages; the language model's explanation | 3 | 1,446 | 209 | 59.4 |
| R4, full reply (Chapter 11) | Language model's answer from three passages | 32 | 779 | 307 | 69.3 |
| R4, short reply (Chapter 11) | The same, at most two sentences | 32 | 772 | 80 | 30.2 |
| clarify, escalate | Code fills in the message | — | 0 | 0 | 0 |
| R6 | Agent loop: not built in this demonstrator | — | — | — | — |

The trials of earlier chapters, per call:

| Saved run | Calls | Tokens in | Tokens out | Seconds |
| --- | --- | --- | --- | --- |
| Chapter 12: routing by language model | 77 | 838 | 5 | 2.6 |
| Chapter 13: reading the question by language model (rounds 1 and 2) | 68 | 1,031 | 46 | 12.2 |
| Chapter 13: whole reply from the language model | 14 | 347 | 88 | 21.7 |

- R2 sends the most tokens. The prompt contains the instructions, the template part and up to five passages, and a template part over a span lists every year (f-04, f-05).
- Tokens in and tokens out both add seconds. With almost the same tokens in, the short reply's two-sentence limit cut tokens out from 307 to 80 and seconds from 69 to 30 (R4 answers). f-05's first attempt sent 4,114 tokens in and took 247 seconds for 145 tokens out. That prompt no longer fits the 4,096-token context of the earlier runs, which Ollama refuses, so the rerun uses 8,192.
- The routing rules of Chapter 12 cost no tokens. The language model router sent 838 tokens per question to produce 5. The same study advises choosing the language model when the system is designed, because a choice made while it runs is hard to track.
- Retries: 21 first attempts used 36,830 tokens and 27.6 minutes; 15 retries used 30,087 tokens and 7.3 minutes. A retry sends the whole first conversation again, with the reply and the problems, so it has more tokens in than the first attempt. It took less time: there were fewer tokens out, and Ollama likely reused its work on the opening text it had just read (its prompt cache).

## 15.3 One line per step

### 15.3.1 Principles

A **trace** is a file with one line for each step of each question, in the order the reply is built. Each line has the question, the step, the user's settings, what the step produced, its seconds and tokens, and where the seconds were measured.

The steps for a question routed to code: route; read the question; licence filter; NNI model; `locked block` (the template part); evidence; each explanation attempt; status.

The trace is built from the saved Chapter 14 run, with no new laptop run. The steps with no language model are run again and timed when the trace is built; the language model's attempts are copied from the saved run with their tokens and seconds. A step run again must give what the run gave, and the trace records whether it does. The trace is saved in `data/traces/`, not in `logs/` (Chapter 8): it is built from committed runs, so it is committed with them.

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
    is built. The steps with no model are run again and timed here; the
    model's attempts are copied from the saved laptop run, with their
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

- `timed` runs a function and returns its result and the seconds it took, measured with `time.perf_counter`.
- The read-question step uses the labelled parameters, as the Chapter 14 run did; it records zero seconds and says so. Reading typed questions is the demonstrator's job (decision 24).
- `same_as_saved_run` on the template part and the evidence checks that the rebuilt steps match the run.
- The route step records the route the rules give and the route the run used.

### 15.3.4 Results

The trace of the 24 questions has 204 lines (`data/traces/ch15_traces.jsonl`). The lines for q4-01:

| Step | Output | Seconds | Tokens in | Tokens out |
| --- | --- | --- | --- | --- |
| route | Q4, R2, rule "vintage" | 0.0001 | 0 | 0 |
| read question | India, 2016, GNI per head at PPP, latest and archive | 0 | 0 | 0 |
| licence filter | 57 kept, none withheld | 0.0000 | 0 | 0 |
| NNI model | 2 figures, no problems, no escalation | 0.0001 | 0 | 0 |
| `locked block` (the template part) | same as the saved run | 0.0001 | 0 | 0 |
| evidence | esa10-8.94, ppp23-1.13, esa10-11.05, ppp23-4.16 | 0.0004 | 0 | 0 |
| explanation, attempt 1 | failed: directions, passage talk, citations | 93.1 | 1,706 | 128 |
| explanation, attempt 2 | failed: passage talk, citations | 28.2 | 2,031 | 73 |
| status | dropped | 0 | 0 | 0 |

- The evidence is the same as in the saved run for all 24 questions, and the template part for 23. The exception is q4-02, whose false-premise correction was reworded on 17 December 2026 (14.2.4).
- Over the 24 questions, the steps in Python took under a tenth of a second here; the language model's 36 attempts took 2,093 seconds on the laptop. The NNI model's data load once, in about 0.03 seconds.
- The third-round routing rules (Chapter 12) gave 6 of the vertical domain expert's 10 questions a route other than the one the run used. Five went to R4, the default for definitions, because the rules did not know "USA", "Euroarea", "Chinese" or "Japanese" as economy names (f-02 to f-05, f-10); f-06 ("revised by in 2023") was escalated as beyond the data. The Chapter 14 run used the labelled routes, so its figures are right.
- The fourth-round rules (12.5.7) read the economy names from the knowledge graph and route all 10 as labelled, a training score. The trace uses the fourth round.

## 15.4 The user's two settings

### 15.4.1 Principles

A user chooses two settings. The **use mode** (non-commercial or commercial) decides which passages may be sent to the language model, through Chapter 8's licence filter. The **reply length** (full or short; called role in the code, with the values analyst and executive) decides how long an answer from passages may be, through Chapter 11's length rule. Both are kept in one dictionary, passed to each step and recorded on every line of the trace.

An unknown value stops the program with an error, rather than falling back to a default the user did not choose.

### 15.4.2 Code

```python
def user_settings(use_mode="non-commercial", role="analyst"):
    """
    The two settings a user chooses, in one dictionary. The use mode
    decides which passages may be sent to the model (Chapter 8's licence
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

### 15.4.3 Results

- Commercial use changes the evidence for 13 of the 24 questions: the licence filter withholds the passages whose licence class allows only non-commercial use or quotation (Chapter 8), and the evidence takes the next passages.
- The reply length changes tokens out, not tokens in: 307 tokens out and 69 seconds for full replies, 80 and 30 for short replies (Chapter 11's run). Explanations in Chapter 14 have one limit, 120 words, for both reply lengths.

## 15.5 The list for review

### 15.5.1 Principles

The horizontal domain expert needs every problem in one plain list: each failed check of each attempt, with the problem in words; each dropped explanation; each escalation. Each attempt's row gives its tokens and seconds, so the list shows what each retry cost. The counts per check say which check fails most.

### 15.5.2 Code

```python
def review_list(saved_records):
    """
    Every problem the horizontal domain expert should see, one row each: each failed
    check of each attempt (with the problem in words), each dropped
    explanation and each escalation. Rows for an attempt give its tokens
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

### 15.5.3 Results

The rerun of 22 November 2026 gives 107 rows.

| Check | Problems | Questions |
| --- | --- | --- |
| Citations | 66 | 15 |
| Direction words | 12 | 4 |
| Remarks about the passages | 13 | 8 |
| Numbers | 4 | 2 |
| Dropped | 10 | 10 |
| Escalated | 2 | 2 |

- Citation problems are most of the list: a sentence with no id, an id not given, a sentence its passage does not support, or a miscitation.
- Retries: 15 questions were retried, for 30,087 tokens and 7.3 minutes. Five passed on retry; four of them wrote only the fixed sentence ("No explanation is available from the passages."). One retry gave an explanation that was not the fixed sentence: f-08, judged a fault by the vertical domain expert.
- The two escalations (q5-03, f-02) are written by code and cost no tokens.

## 15.6 The scores already measured

### 15.6.1 Principles

One table gathers the scores of Chapters 8 to 14. Nothing new is measured. A **training score** comes from questions the code or rules were written or chosen while reading; a **fair score** comes from questions written before the code they score and opened once.

The tests use data frozen as of 8 October 2026, from published editions of the World Bank WDI and the Penn World Table. They test the methods, so they are not run again when the data is revised.

### 15.6.2 Results

| Chapter | Score | Result | Label |
| --- | --- | --- | --- |
| 8 | Chroma's filtered top three equal to the hand-written filter, both use modes | 32 of 32 | Training |
| 10 | Definition questions with a gold passage in the top three, filtered search | 31 of 32 | Training |
| 12 | Questions routed as labelled, bank, ragged-edge rules | 56 of 56 | Training |
| 12 | Questions routed as labelled, first test set, first-round rules | 19 of 32 | Fair |
| 12 | Questions routed as labelled, second test set, revised rules | 6 of 16 | Fair |
| 12 | Questions routed as labelled, Chapter 14 fair questions, fourth-round rules | 10 of 10 | Training |
| 13 | Parameters read right (same figures), keyword rules, new questions | 2 of 20 | Fair |
| 13 | Parameters read right (same figures), language model round 2, new questions | 9 of 20 | Fair |
| 13 | Replies with no unsupported number (language model output used as the whole reply) | 13 of 14 | Training |
| 14 | The vertical domain expert's sentences judged supported; the check agreed on 16 | 19 of 20 | Training |
| 14 | Explanations shown, other than the fixed sentence, first run, new questions | 0 of 10 | Fair |
| 14 | Explanations shown, other than the fixed sentence, after the review, the vertical domain expert's 10 | 2 of 10 | Training |
| 14 | Explanations shown, other than the fixed sentence, rerun of 22 November 2026, the vertical domain expert's 10 | 2 of 10 | Training |

- The fair scores are lower than the training scores wherever both exist: routing 56 of 56 against 19 of 32; reading parameters 21 of 28 against 2 of 20 (keyword rules, Chapter 13).
- Retrieval scores are training scores: the searches were chosen while reading the 32 definition questions.

## 15.7 Lessons for a production version

### What worked

1. Every figure is calculated by Python from WDI and PWT data. The JavaScript version gives the same numbers for all 147 economy-years tested.
2. The template part gave an answer to all 24 questions in the Chapter 14 run. Three of them gave a nearby measure in place of the one asked for, and one called a true premise false; all four were corrected on 17 December 2026 (13.5.1, 14.2.4).
3. The four kinds of mistake in the language model's output in Chapter 13 (wrong sign, swapped editions, added flags, escalation not called for; F15 to F18) cannot occur in the template part: each of those lines comes from a tested function.
4. In the run of 16 November, the checks dropped all 28 faulty explanations and showed none.
5. The vertical domain expert judged 19 of 20 cited sentences supported; the word-overlap check agreed on 16.
6. Routing: 56 of 56 questions in the question bank (training); 19 of 32 new questions in the first fair test.
7. Definition questions: a correct passage in the top three for 31 of 32.
8. The licence filter in the vector database kept the same passages as the hand-written filter on all 32 questions.
9. Every score is labelled training or fair; fair tests were frozen in a commit before the questions were opened.
10. After the review, two explanations passed, other than the fixed sentence (f-07, f-08), training scores. In the rerun of 22 November, the vertical domain expert judged f-09 good.
11. Only the steps that call the language model use tokens: the explanation and, for definition questions, the answer extracted from passages. Lookup questions, series titles, clarifying and escalation are answered by code at no cost in tokens, and the steps in Python took under a tenth of a second for 24 questions.

### What a production version needs

1. More accurate reading of typed questions in parts (economy, measure, year and edition). With keyword rules alone, the right figures were found for 2 of 20 new questions, and with a small language model for 9 of 20. In the page, each part is read separately, with rules and, for the measure, semantic search, and the reading is shown for the user to correct: every part was right for 32 of 78 new questions, and the measure for 39 of 78. This can be improved by many more aliases for each measure in the controlled vocabulary, written by the vertical domain expert; and by a classifier trained on thousands of real users' questions, each labelled part by part. The demonstration version has only 134 questions written by us.
2. A larger language model, with sentence and id requested as separate fields.
3. Counts of both kinds of check error: good replies dropped and bad replies shown.
4. A check that a reply answers the question and that its conclusion follows from the passages. On 16 November f-09's retry did not answer the question; on 22 November the checks showed f-08, whose last sentence draws a conclusion about Ireland that no passage given supports.
5. A named horizontal domain expert who sets and reviews the size bands, consulting the vertical domain expert.
6. New questions from real users, scored before any rule changes.
7. More data and passages (a passage defining PPP; the production boundary for unpaid work at home).
8. Explanations and their cited passages in a form the vertical domain expert can review quickly.
9. The review list in a form the horizontal domain expert can read quickly.
10. A token and time limit for each route. On the laptop, an R2 question with an explanation took about 3,600 tokens in and 120 seconds; a retry added about 2,000 tokens and 29 seconds, and gave content only once out of 15 retries, an explanation judged a fault.

    Cost per route times the number of questions asked gives the total, so a team can price a rise in use.

## Tests

`tests/test_ch15_token_cost.py`, 19 tests; with the earlier chapters, 348 pass. No language model is called. They check:

- tokens and seconds are counted from every saved run, retries counted apart, and the rerun of the Chapter 14 questions totals 36 calls and 34.9 minutes;
- lookup questions cost no tokens;
- short replies have fewer than half the tokens out of full replies;
- unknown settings stop with an error;
- the trace has one line per step, the steps with no language model reproduce the saved template parts and evidence, and only the language model uses tokens;
- commercial use changes the evidence;
- the review list counts dropped explanations, and every attempt row gives its tokens;
- every score is labelled training or fair.

## Glossary additions

- **Token cost:** the tokens a step or a route uses per question; on a hosted language model it is paid in money, on the laptop in time.
- **Trace:** a file with one line for each step of each question, with its output, seconds and tokens.
- **Review list:** every failed check, retry, dropped explanation and escalation, one row each, for the horizontal domain expert.
- **Reply length:** how long an answer from passages may be: full, or at most two sentences (short). Called `role` in the code, with the values `analyst` and `executive`.

## Links

- Code: `ragbook/ch15_token_cost.py`; tests: `tests/test_ch15_token_cost.py`
- Trace: `data/traces/ch15_traces.jsonl`
- Saved runs: `data/answers/ch11_answers.jsonl`, `data/answers/ch12_router_replies.jsonl`, `data/answers/ch13_parameter_replies_second.jsonl`, `data/answers/ch13_replies.jsonl`, `data/answers/ch14_explanations_review.jsonl`, `data/answers/a5_explanations.jsonl`
- Repository: [github.com/lavanito/python-rag-textbook](https://github.com/lavanito/python-rag-textbook), branch `ch15-token-cost`
- [Ollama API: the counts each reply returns](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Python `time.perf_counter`](https://docs.python.org/3/library/time.html#time.perf_counter)
- [JSON Lines](https://jsonlines.org/)
- *What Does Agentic AI Really Cost? A Task-Level Framework for Enterprise Investment*, [Wharton AI & Analytics and Accenture, 16 November 2026](https://knowledge.wharton.upenn.edu/special-report/wharton-accenture-agentic-cost-framework/)
