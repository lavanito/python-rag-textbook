# Chapter 11 — Prompts, context and language model settings

## 11.1 The purpose of this chapter

The purpose of this chapter is to show how the passages, the instructions and the settings are chosen before a question is sent to the language model, and how the replies can be checked with simple counts. In Chapters 3 to 10, passages were found and the searches were measured. Here, the passages are used to answer the questions.

Each sentence of an answer should end with its source. This chapter shows how often that rule is followed.

**Why this chapter is only about questions and passages.** The answers in this book are made from two kinds of source: passages, and figures with their metadata (such as the unit, source, edition and data quality rating). They are handled differently:

- **Passages** are put in the prompt, and the answer is written by the language model. Therefore, the choice of passages, instructions and settings affects the answer. This is the subject of this chapter.
- **Figures and their metadata** are supplied with fixed rules in code and shown to the user directly, so that they cannot be changed by the language model. They are also put in the prompt, but only so that they can be explained. This is a key feature of the Governed RAG (retrieval-augmented generation). The supply of the figures is the subject of Chapter 13 (on figures from the NNI model); their display, with a checked explanation, is the subject of Chapter 14 (on checking answers).

The simpler case comes first. All 32 questions used here are definition questions, which can be answered from passages alone. Until we get to Chapter 14, what we are demonstrating is plain RAG: the language model's output is the answer, and it is not checked before it is shown.

The main sections of this chapter are:

1. **Context** (11.2): which passages are put in the prompt, in what order, and with what labels.
2. **Instructions** (11.3): the rules that guide the answer.
3. **Settings** (11.4): the values that control how much randomness there is in a reply and how long it can be. They are also called inference parameters.
4. **Checking whether the rules are followed** (11.5): how often this is the case in the replies to the 32 definition questions.

Only what can be counted without judgement is counted here: for example, how many sentences have no citation. Whether an answer is correct is checked in Chapter 14.

## 11.2 Assembling the context

### 11.2.1 Principles

The purpose of this section is to show how passages are chosen and labelled before they are sent to the language model. The **context** is the part of the prompt with the facts for the answer: in this chapter, the passages. The language model is instructed to use only these passages. Therefore, if a fact is left out here, it should not be in the answer.

Three choices are made here:

- **Which passages.** The first three from the filtered search (Chapter 8, on filters), in the same order, for non-commercial use.
- **How much text.** At most 600 words of passages. Three passages always fit: for the 32 questions, the three passages have at most 494 words together. The limit is useful when more passages are sent.
- **What label each passage has.** The label has the id, the source and the reference (Chapter 1, on Python basics), and then the edition. If the passage is about the practice of one country or organisation, there is also a **_scope line_**, which gives the country or organisation and a short note. It is copied from the `scope` and `scope_note` fields of the corpus.

The source is already in the label, for example "Central Statistics Office Ireland". The *scope line* makes clear what this means: modified GNI is an Irish measure, not an international standard. For the US Bureau of Economic Analysis (BEA), it makes clear that GDI is not the same as real GDI in the SNA.

### 11.2.2 Code

`ragbook/ch11_prompts.py`, the constant `WORD_BUDGET` and the functions `format_evidence` and `assemble_context`

```python
WORD_BUDGET = 600
```

```python
def format_evidence(passage):
    """
    Turn one passage into a labelled block for the prompt.

    The first line is Chapter 1's label: id, source and reference. The
    second gives the edition. If the passage describes one body's practice,
    a third line gives its scope and scope note, so the model can say whose
    practice it is. The quoted text comes last.

    Example:
        format_evidence(passage)   # passage cso-gnistar-1
        returns
            "[cso-gnistar-1] Central Statistics Office Ireland, Modified GNI, paragraph 1\\n"
            "Edition: ...\\n"
            "Scope: national practice: Ireland. Modified GNI (GNI*) is an Irish measure, ...\\n"
            "..."
    """
    lines = [f"[{passage['id']}] {passage['source']}, {passage['reference']}"]
    lines.append(f"Edition: {passage['edition']}")
    if passage["scope_note"] != "":
        lines.append(f"Scope: {passage['scope']}. {passage['scope_note']}")
    lines.append(passage["text"])
    return "\n".join(lines)
```

```python
def assemble_context(ranked, how_many=3, word_budget=WORD_BUDGET):
    """
    Keep passages in rank order until how_many are kept or the next would
    take the quoted text over word_budget words.

    Returns the passages kept and the passages left out. The first passage
    is always kept, so the model never receives an empty context because
    one passage is long.

    Example:
        kept, left_out = assemble_context(ranked, how_many=3, word_budget=600)
        [passage["id"] for passage in kept]
        returns the ids of the first three passages, if they fit
    """
    kept = []
    left_out = []
    words_used = 0
    for passage in ranked:
        words = len(passage["text"].split())
        fits = words_used + words <= word_budget
        if len(kept) < how_many and (fits or kept == []):
            kept.append(passage)
            words_used = words_used + words
        else:
            left_out.append(passage)
    return kept, left_out
```

### 11.2.3 Annotations

- `"\n".join(lines)` puts each part of the label on its own line, above the text of the passage.
- `passage["scope_note"] != ""` is true if the passage has a note. There is one for 31 of the 57 passages: all 14 from ESA 2010, all 6 from BEA, all 5 from the Irish statistics office (CSO), 3 from the Eurostat-OECD PPP manual, both from the UK's Office for National Statistics (ONS) and 1 from the OECD textbook.
- `fits or kept == []` keeps the first passage even if it is over the limit by itself. Otherwise, there would be no passage to cite.
- If a passage is left out because it is too long, the loop continues, because a shorter passage lower down may still fit.

## 11.3 The instructions

### 11.3.1 Principles

The purpose of this section is to show how the rules for an answer are written as instructions.

A prompt is usually sent in two parts. The **system message** has the instructions, which are the same for every question. The **user message** has what changes: here, the question and the passages.

In Chapter 2 (on a minimal RAG pipeline), there were four rules in the system message: answer questions about national accounts; use only the passages; give the id of a passage after each sentence; and do not guess if the answer is not in the passages. Here, three rules are added.

- **Scope.** If a passage has a *scope line*, what it states should be presented as the practice of that country or organisation, for example "in US practice (BEA)".
- **Editions.** If the 2008 SNA and the 2025 SNA differ, the answer should make clear which edition is meant. Usually, only the passages from one edition are sent (Chapter 8, on filters), so this rule is for questions in which both editions are mentioned. There are none among the 32 definition questions, so the rule is not tested here.
- **Reply length.** The user can choose a full reply or a short one of at most two sentences. The same passages are sent for both; only the length of the reply changes. In the code, this setting is called `role`, with the values `analyst` (full) and `executive` (short).

The language model's output does not always follow the rules in the prompt. Therefore, in 11.5 the replies are checked: how often are the rules on citations, scope and length followed?

### 11.3.2 Code

`ragbook/ch11_prompts.py`, the text `INSTRUCTIONS`, the dictionary `ROLE_LENGTH` and the functions `build_messages` and `word_count`

```python
INSTRUCTIONS = (
    "You answer questions about national accounts. "
    "Use only the passages given below the question. "
    "After each sentence of your answer, give the id of the passage it comes from "
    "in square brackets, for example [esa10-8.94]. "
    "If the passages do not answer the question, say so and do not guess. "
    "Some passages have a Scope line: they describe one country's or one body's practice. "
    "Present what they say as that practice, for example \"in US practice (BEA)\", "
    "not as a rule for all national accounts. "
    "If passages from the 2008 SNA and the 2025 SNA differ, say which edition says what."
)
```

```python
ROLE_LENGTH = {
    "analyst": "Give a full answer, in as many sentences as the passages support.",
    "executive": "Answer in at most two sentences.",
}
```

```python
def build_messages(question, passages, role="analyst"):
    """
    Put the instructions, the length rule for the role, the question and
    the labelled passages into messages for the model.

    Example:
        build_messages("What is modified GNI?", kept, role="executive")
        returns [{"role": "system", "content": INSTRUCTIONS + " Answer in at most two sentences."},
                 {"role": "user", "content": "Question: What is modified GNI?\\n\\nPassages:\\n\\n..."}]
    """
    system_text = INSTRUCTIONS + " " + ROLE_LENGTH[role]
    blocks = []
    for passage in passages:
        blocks.append(format_evidence(passage))
    user_text = f"Question: {question}\n\nPassages:\n\n" + "\n\n".join(blocks)
    return [
        {"role": "system", "content": system_text},
        {"role": "user", "content": user_text},
    ]
```

```python
def word_count(messages):
    """
    The number of words in all the messages, split at spaces.

    Example:
        word_count([{"role": "user", "content": "What is GDP?"}])
        returns 3
    """
    total = 0
    for message in messages:
        total = total + len(message["content"].split())
    return total
```

### 11.3.3 Annotations

- `INSTRUCTIONS` has the same name as in Chapter 2, but it is a new, longer text.
- The rule on length is the last sentence of the system message. The rest of the prompt is the same for full and short replies, so the effect of this one sentence can be seen.
- `\"in US practice (BEA)\"` puts quotation marks inside a string that is itself in quotation marks; the backslash marks them as part of the text.
- `word_count` splits at spaces. A language model counts tokens, not words; the two are compared in 11.5.

### 11.3.4 An example

For "What is modified GNI and why does Ireland publish it?" (question q2-22), the three passages are paragraphs 4, 1 and 6 of the page on modified GNI of Ireland's Central Statistics Office (with ids cso-gnistar-4, cso-gnistar-1 and cso-gnistar-6; ids are explained in Chapter 2). Each has the *scope line* "national practice: Ireland". The prompt for the short reply has 451 words: 118 for the instructions and the question, and 333 for the passages and their labels.

Run `python -m ragbook.ch11_prompts` to print it.

## 11.4 The settings

### 11.4.1 Principles

The purpose of this section is to show what each setting changes.

At each step, every token in the language model's vocabulary is given a score. The scores are turned into probabilities that add up to 1, and one token is chosen at random with these probabilities. The settings determine which tokens can be chosen, and how.

| Setting | Effect on the reply | How to read the value | Ollama's default | Value in this chapter |
| --- | --- | --- | --- | --- |
| `temperature` | How much randomness there is in the choice of each token. At 0, the most likely token is always chosen; the higher the value, the more often a less likely token is chosen | No unit. 0 means no randomness. Up to 1 is usual; above 1, there is much more randomness | 0.8 | 0.7 |
| `top_k` | Only the k most likely tokens can be chosen | A number of tokens. 1 is the same as no randomness | 40 tokens | 20 tokens |
| `top_p` | Of these, only the most likely can be chosen: those whose probabilities add up to p | A share from 0 to 1. 1 means no limit | 0.9 | 0.8 |
| `min_p` | A token cannot be chosen if it is much less likely than the most likely one | A share from 0 to 1. For example, 0.1 leaves out tokens less than a tenth as likely. 0 means off | 0 (off) | 0 (off) |
| `seed` | The starting point for the random choices. With the same seed, prompt and settings, the reply should be the same | Any whole number; its size has no meaning | 0 | 42 |
| `num_ctx` | The most tokens for the prompt and the reply together (the context window) | 4,096 tokens is about 2,800 words | 2,048 tokens | 4,096 tokens |
| `num_predict` | The most tokens in the reply | 400 tokens is about 280 words | No limit (−1) | 400 tokens |
| `repeat_penalty` | Tokens used in the last 64 tokens are less likely to be chosen again | No unit. 1.0 means off; the higher, the stronger | 1.0 (off) | 1.0 (off) |
| `stop` | The reply ends when this text appears in it | Text, not a number | Not set | Not set |

Therefore, with the values in this chapter, a reply can have up to about 280 words, and there is some randomness in the choice of words.

The defaults are from [Ollama's Modelfile reference](https://docs.ollama.com/modelfile). They can be different for some language models. Therefore, every value used here is set in the code. The values of `temperature`, `top_k`, `top_p` and `min_p` are those recommended for this language model in [Qwen's model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507).

With each reply, Ollama also returns four facts: the number of tokens in the prompt (`prompt_eval_count`), the number of tokens in the reply (`eval_count`), the time taken, in nanoseconds, and the reason why the reply ended (`done_reason`).

The settings are tested on one question, "What is consumption of fixed capital?" (question q2-01), with the prompt for the full reply. The three passages sent are paragraph 3.139 of ESA 2010 and paragraphs A4.10 and A4.59 of the 2025 SNA (ids esa10-3.139, sna25-A4.10 and sna25-A4.59). In each trial, one or two settings are changed.

| Number of trials | Change from the values above | Question |
| --- | --- | --- |
| 2 | No change | Is the reply the same with the same seed? |
| 15 | Temperature 0, 0.7 and 1.5, each with seeds 1 to 5 | How many different replies are there at each temperature? |
| 1 | `num_predict` 40 | What happens if the reply is longer than the limit? |
| 1 | `stop` at a blank line | Does the reply end at the first blank line? |
| 1 | `repeat_penalty` 1.5 | Is the reply different, and is it still correct? |

### 11.4.2 Code

`ragbook/ch11_prompts.py`, the dictionary `SETTINGS` and the functions `ask_model_with_details`, `setting_trials`, `run_trials` and `distinct_replies`

```python
SETTINGS = {
    "temperature": 0.7,
    "top_p": 0.8,
    "top_k": 20,
    "min_p": 0,
    "seed": 42,
    "num_ctx": 4096,
    "num_predict": 400,
}
```

```python
def ask_model_with_details(messages, options=SETTINGS, model=MODEL, url=OLLAMA_URL):
    """
    Send the messages to the local model and return the reply with its
    counts: tokens in the prompt, tokens in the reply, seconds taken, and
    why the reply ended.

    Ollama reports times in nanoseconds (billionths of a second); the code
    divides by 1,000,000,000 to give seconds.

    Example:
        ask_model_with_details(build_messages("What is GNI?", kept))
        returns {"answer": "...", "prompt_tokens": 512, "reply_tokens": 85,
                 "seconds": 41.2, "done_reason": "stop"}
    """
    request_body = {"model": model, "messages": messages, "stream": False, "options": options}
    data = json.dumps(request_body).encode("utf-8")
    request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        reply = json.loads(response.read().decode("utf-8"))
    return {
        "answer": reply["message"]["content"],
        "prompt_tokens": reply.get("prompt_eval_count", 0),
        "reply_tokens": reply.get("eval_count", 0),
        "seconds": reply.get("total_duration", 0) / 1_000_000_000,
        "done_reason": reply.get("done_reason", ""),
    }
```

```python
def setting_trials():
    """
    The changes to SETTINGS tried on one question, as (label, changes) pairs.

    Two identical runs show whether a fixed seed repeats. Five seeds at
    each of three temperatures show how much the reply varies. The last
    three show a short length limit, a stop sequence and a repeat penalty.

    Example:
        setting_trials()[0]
        returns ("seed 42, run 1", {})
    """
    trials = [("seed 42, run 1", {}), ("seed 42, run 2", {})]
    for temperature in (0, 0.7, 1.5):
        for seed in (1, 2, 3, 4, 5):
            label = f"temperature {temperature}, seed {seed}"
            trials.append((label, {"temperature": temperature, "seed": seed}))
    trials.append(("reply limit 40 tokens", {"num_predict": 40}))
    trials.append(("stop at a blank line", {"stop": ["\n\n"]}))
    trials.append(("repeat penalty 1.5", {"repeat_penalty": 1.5}))
    return trials
```

```python
def run_trials(messages, ask=ask_model_with_details, trials=None):
    """
    Ask the model once for each trial and return one record per reply.

    Each record has the label, the full settings used and the reply with
    its counts. The function that asks the model is an argument, so the
    tests can pass a stand-in.

    Example:
        records = run_trials(build_messages(question, kept))
        records[0]["label"]
        returns "seed 42, run 1"
    """
    if trials is None:
        trials = setting_trials()
    records = []
    for label, changes in trials:
        options = dict(SETTINGS)
        options.update(changes)
        record = {"label": label, "options": options}
        record.update(ask(messages, options))
        records.append(record)
    return records
```

```python
def distinct_replies(records):
    """
    The number of different reply texts among the records.

    Example:
        distinct_replies([{"answer": "A"}, {"answer": "A"}, {"answer": "B"}])
        returns 2
    """
    texts = set()
    for record in records:
        texts.add(record["answer"])
    return len(texts)
```

### 11.4.3 Annotations

- `SETTINGS` has the same values as `ask_model` in Chapter 2, written as a dictionary so that they can be copied and changed for each trial.
- `options = dict(SETTINGS)` makes a copy before `options.update(changes)`. Changing the copy leaves `SETTINGS` as it was for the next trial; a test checks this.
- `reply.get("prompt_eval_count", 0)` returns 0 if Ollama leaves the field out, instead of stopping with an error.
- `1_000_000_000` is one billion; Python ignores the underscores, which are there to make the digits readable.
- `set()` keeps one copy of each reply text (Chapter 2), so its length is the number of different replies.

### 11.4.4 Results

The same prompt, of 667 tokens, was used in all 20 trials. On the author's laptop, they took 18 minutes.

| Trial | Length of the reply (tokens) | Time (seconds) | Result |
| --- | --- | --- | --- |
| Seed 42, run 1 | 272 | 77.8 | All three passages are cited |
| Seed 42, run 2 | 389 | 70.7 | A different reply from run 1; all three passages are cited |
| Temperature 0, seeds 1 to 5 | 321 each | 51.4 to 54.4 | One reply, the same for all five seeds |
| Temperature 0.7, seeds 1 to 5 | 265 to 345 | 43.0 to 60.3 | Five different replies; all three passages are cited in each |
| Temperature 1.5, seeds 1 to 5 | 277 to 373 | 42.7 to 61.9 | Five different replies; all three passages are cited in each |
| Reply limit 40 tokens | 40 | 6.1 | Cut off; `done_reason` is "length"; the reply ends "obsolescence. [esa10-3.139", without a closing bracket |
| Stop at a blank line | 389 | 61.3 | The same reply as run 2, word for word |
| Repeat penalty 1.5 | 400 | 63.2 | Cut off at the 400-token limit; two passages are cited |

- **With the same seed, the reply was the same, except for the first request.** Run 1 was the first request after the language model was loaded, and its reply is different. Run 2, the trial with a stop sequence and the full reply to the same question in 11.5 are the same, word for word. A possible reason is that Ollama reuses some calculations from the request before, which can change the results slightly. This was not tested.
- **At temperature 0, the reply was the same for every seed.** The most likely token is always chosen, so there are no random choices.
- **At temperatures 0.7 and 1.5, the reply was different for every seed,** but the same three passages were cited each time. The replies at 1.5 can still be read easily. This is probably because of `top_k` and `top_p`: only a few likely tokens can be chosen.
- **With a limit of 40 tokens, the reply ended in the middle of its first citation.** The closing bracket is missing, so the citation cannot be found by the code. Therefore, if the limit is too low, an answer may seem to have no citation.
- **The stop sequence had no effect here.** The reply to this question is one paragraph, so there is no blank line at which to stop. It is the same as the reply in run 2.
- **With a repeat penalty of 1.5, the reply became worse.** In the first sentence, "capital" is written in Chinese characters (资本). Later, the term is written "consumption-of-fixed-capital", and ESA 2010 becomes "ESA 2013". In a definition, the same terms have to be repeated, but with the penalty, repeated tokens are less likely to be chosen. Therefore, the penalty is not used in this book.

## 11.5 Checking whether the rules are followed

### 11.5.1 Principles

The purpose of this section is to check how often the rules in the prompt are followed. For each of the 32 definition questions, there are two replies, one full and one short, so there are 64 in total. They are saved with the ids of the passages sent, the number of tokens, the time and the reason why the reply ended. Therefore, the tests and the later chapters can be run without the language model.

Four types of error are counted with code:

- **No citation:** there is no passage id in the answer. In the demonstration version, an answer like this is not shown.
- **Wrong id:** an id in the answer is not one of the three that were sent.
- **Sentence without a citation:** the rule is one after each sentence.
- **Country or organisation not mentioned:** a passage on the practice of one country, or of Eurostat and the OECD, is cited, but the country or organisation is not mentioned in the answer.

These checks work in the same way as data quality rules: each one is a rule, and the measure is how often it is broken. In data quality, rules are grouped by dimension; the dimensions and rules used for the figures are explained in Chapter 13 (on the NNI model). Two dimensions are measured here:

- **Completeness:** is everything that is required there? This covers a missing citation, a sentence without a citation, and a country or organisation that is not mentioned.
- **Validity:** is each id one of those allowed, that is, one of the three sent?

A third dimension, **accuracy**, is not measured here: whether what is stated in the answer is correct. A citation can be in the correct form, but the sentence before it can still be wrong. For example, in the full reply to "What is consumption of fixed capital?" (question q2-01), depreciation is said to include the depletion of natural resources, and a paragraph of the 2025 SNA is cited (id sna25-A4.59). But in that paragraph, depreciation and depletion are two separate items. The detection of errors of this type is explained in Chapter 14 (on checking answers).

### 11.5.2 Code

`ragbook/ch11_prompts.py`, the functions `answer_bank`, `cited_ids`, `sentences`, `check_citations`, `scope_named` and `summarise`, with the patterns and names they use

```python
def answer_bank(questions, search, use_mode="non-commercial", role="analyst",
                ask=ask_model_with_details, how_many=3):
    """
    Answer every question: search with the filters, assemble the context,
    build the messages for the role, ask the model.

    Returns one record per question: id, question, role, use mode, the ids
    of the passages given, the reply and its counts.

    Example:
        records = answer_bank(load_questions(), search, role="executive")
        records[0]["passage_ids"]
        returns the ids of the passages given for q2-01
    """
    records = []
    for question in questions:
        ranked, withheld = search.rank(question["question"], use_mode, how_many=10)
        kept, left_out = assemble_context(ranked, how_many)
        messages = build_messages(question["question"], kept, role)
        record = {
            "id": question["id"],
            "question": question["question"],
            "role": role,
            "use_mode": use_mode,
            "passage_ids": [passage["id"] for passage in kept],
            "prompt_words": word_count(messages),
        }
        record.update(ask(messages, SETTINGS))
        records.append(record)
    return records
```

```python
BRACKETS = re.compile(r"\[([^\[\]]+)\]")
PASSAGE_ID = re.compile(r"^[a-z0-9]+-[A-Za-z0-9.\-]+$")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
LEADING_BRACKETS = re.compile(r"^(\[[^\[\]]+\]\s*)+")
```

```python
def cited_ids(text):
    """
    The passage ids written in square brackets in a text, in order, each once.

    A bracket may contain several ids separated by commas or semicolons.
    Brackets containing anything that does not look like an id are ignored.

    Example:
        cited_ids("GNI is income [esa10-8.94]. NNI deducts CFC [sna08-2.144; esa10-8.94].")
        returns ["esa10-8.94", "sna08-2.144"]
    """
    found = []
    for inside in BRACKETS.findall(text):
        for piece in re.split(r"[,;]", inside):
            piece = piece.strip()
            if PASSAGE_ID.match(piece) and piece not in found:
                found.append(piece)
    return found
```

```python
def sentences(text):
    """
    Split a text into sentences at a full stop, question mark or
    exclamation mark followed by a space. Ids in brackets at the start of a
    piece belong to the sentence before it, because the model often writes
    the id after the full stop. A rough rule, but the same for every answer.

    Example:
        sentences("GDP is output. [a-1] GNI adds income [b-2].")
        returns ["GDP is output. [a-1]", "GNI adds income [b-2]."]
    """
    pieces = []
    for piece in SENTENCE_END.split(text.strip()):
        piece = piece.strip()
        leading = LEADING_BRACKETS.match(piece)
        if leading and pieces != []:
            pieces[-1] = pieces[-1] + " " + leading.group(0).strip()
            piece = piece[leading.end():].strip()
        if piece != "":
            pieces.append(piece)
    return pieces
```

```python
def check_citations(answer, given_ids):
    """
    Count what an answer cites against the passages it was given.

    Returns the ids cited, the cited ids that were not given (the model
    made them up or took them from the instructions' example), and the
    number of sentences with no id in brackets.

    Example:
        check_citations("GNI is income [esa10-8.94]. It is large.", ["esa10-8.94"])
        returns {"cited": ["esa10-8.94"], "not_given": [], "uncited_sentences": 1}
    """
    cited = cited_ids(answer)
    not_given = [passage_id for passage_id in cited if passage_id not in given_ids]
    uncited = 0
    for sentence in sentences(answer):
        if cited_ids(sentence) == []:
            uncited = uncited + 1
    return {"cited": cited, "not_given": not_given, "uncited_sentences": uncited}
```

```python
SCOPE_NAMES = {
    "national practice: United States": ["US", "United States", "BEA", "American"],
    "national practice: Ireland": ["Ireland", "Irish", "CSO"],
    "national practice: United Kingdom": ["UK", "United Kingdom", "ONS", "British"],
    "international guidance": ["Eurostat", "OECD"],
}
```

```python
def scope_named(answer, cited_passages):
    """
    The cited passages whose body the answer does not name.

    Only passages with a scope note whose scope is one country's practice
    or international guidance are checked (in this corpus, the guidance
    with a note is the Eurostat-OECD PPP manual). SCOPE_NAMES lists the
    words that count as naming the body.

    Example:
        scope_named("Modified GNI removes ... [cso-gnistar-1].", [cso_gnistar_1])
        returns ["cso-gnistar-1"]   # neither "Ireland", "Irish" nor "CSO" appears
    """
    unnamed = []
    for passage in cited_passages:
        names = SCOPE_NAMES.get(passage["scope"])
        if names is None or passage["scope_note"] == "":
            continue
        if not any(re.search(r"\b" + re.escape(name) + r"\b", answer) for name in names):
            unnamed.append(passage["id"])
    return unnamed
```

```python
def summarise(records, passages_by_id):
    """
    Counts over a set of answers: how many cite nothing, cite an id not
    given, leave sentences uncited, leave a body unnamed, run over two
    sentences, or were cut off by the length limit; and the mean seconds
    and tokens.

    Example:
        summarise(load_answers(ANSWERS_FILE), passages_by_id)["no_citation"]
        returns the number of answers with no passage id at all
    """
    counts = {"answers": len(records), "no_citation": 0, "not_given": 0,
              "uncited_sentences": 0, "scope_unnamed": 0, "over_two_sentences": 0,
              "cut_off": 0}
    seconds = 0.0
    reply_tokens = 0
    for record in records:
        check = check_citations(record["answer"], record["passage_ids"])
        cited = [passages_by_id[i] for i in check["cited"] if i in passages_by_id]
        if check["cited"] == []:
            counts["no_citation"] += 1
        if check["not_given"] != []:
            counts["not_given"] += 1
        if check["uncited_sentences"] > 0:
            counts["uncited_sentences"] += 1
        if scope_named(record["answer"], cited) != []:
            counts["scope_unnamed"] += 1
        if len(sentences(record["answer"])) > 2:
            counts["over_two_sentences"] += 1
        if record["done_reason"] != "stop":
            counts["cut_off"] += 1
        seconds = seconds + record["seconds"]
        reply_tokens = reply_tokens + record["reply_tokens"]
    if records:
        counts["mean_seconds"] = round(seconds / len(records), 1)
        counts["mean_reply_tokens"] = round(reply_tokens / len(records))
    return counts
```

### 11.5.3 Annotations

- `re.compile` turns a pattern into an object that can be used many times. `\[([^\[\]]+)\]` finds text in square brackets: `[^\[\]]+` means one or more characters that are not brackets.
- `PASSAGE_ID` accepts lower-case letters and digits, a hyphen, then letters, digits, full stops or hyphens: `esa10-8.94`, `sna25-A4.59`, `bea-ch2-ndp-gni`. "[1]" and "[the table]" do not match, so they are not counted as citations.
- `(?<=[.!?])\s+` splits after a full stop, question mark or exclamation mark followed by a space. It also splits after "e.g. ", so a sentence count can be one too high; the rule is the same for every answer. Ids in brackets at the start of a piece are moved to the sentence before, because in the language model's output the id is often after the full stop: "obsolescence. [esa10-3.139] This".
- `r"\b" + re.escape(name) + r"\b"` matches a name as a whole word: "US" matches "in US practice" but not "thus". `re.escape` treats any full stop in the name as a full stop, not as a pattern.
- ESA 2010 and the OECD textbook are not in `SCOPE_NAMES`, because their definitions follow the SNA, so the rule on scope is less important for them. Passages without a scope note, such as those from the IMF manual and the World Bank, are not checked.
- `counts["no_citation"] += 1` adds 1 to the count; it is short for `counts["no_citation"] = counts["no_citation"] + 1`.
- If `done_reason` is not "stop", the reply is counted as cut off.

### 11.5.4 Results

On the author's laptop, the 64 replies took 53 minutes. On average, a prompt had 529 words, or 775 tokens: about 1.5 tokens for each word. The longest prompt had 1,085 tokens. With a reply of up to 400 tokens, this is well within the context window of 4,096 tokens.

| Errors (0 is best) | Full replies | Short replies |
| --- | --- | --- |
| No citation | 0 of 32 | 0 of 32 |
| A wrong id | 1 of 32 | 0 of 32 |
| At least one sentence without a citation | 29 of 32 | 5 of 32 |
| Sentences without a citation, of all sentences | 119 of 252 | 5 of 54 |
| Country or organisation not mentioned, of the replies that cite a passage that is checked | 2 of 13 | 2 of 6 |
| Reply cut off at 400 tokens | 6 of 32 | 0 of 32 |

| Length and time | Full replies | Short replies |
| --- | --- | --- |
| More than two sentences (allowed only for full replies) | 32 of 32 | 0 of 32 |
| Average length (tokens) | 307 | 80 |
| Average time (seconds) | 69.3 | 30.2 |

- **There is at least one citation in every reply, and only one id is wrong.** In the full reply to "What is the best measure of labour input for comparing productivity?" (question q2-31), [esa10-11.27] is written as [esa10-11.2.7].
- **About half of the sentences in the full replies have no citation: 119 of 252.** Sometimes there is only one citation, at the end of a paragraph. But in some of these sentences, there is a statement that is not in the passages. For example, the reply to "What is the difference between GDP and GNI?" (question q2-04) begins with a definition of GDP ("the total value of all final goods and services…"), but GDP is not defined in any of the three passages sent. The definition probably comes from the training of the language model. The detection of such sentences is explained in Chapter 14.
- **The rule on length was followed in all the short replies:** 10 have one sentence and 22 have two. On average, a short reply took 30 seconds and a full reply 69.
- **Six of the full replies were cut off at 400 tokens** (questions q2-08, q2-12, q2-16, q2-18, q2-24 and q2-25). When the full replies were repeated with a limit of 800 tokens, all six were complete, with 449 to 529 tokens each, and took 85 to 137 seconds. The other results were almost the same: for example, 122 of 262 sentences had no citation. The disadvantage is that it takes longer: the average for a full reply rises from 69 to 75 seconds. The replies with the limit of 800 are used in the demonstration version (`data/answers/ch11_answers_800.jsonl`).
- **The rule on scope was not followed in four replies.** In both replies on how PPPs for government services are calculated (question q2-12), the method is presented without mentioning that it is the practice of Eurostat and the OECD. In the full reply to question q2-20 and the short reply to question q2-23, a passage from the Irish statistics office is cited (id cso-gnistar-2), but Ireland is not mentioned. A reader could take these as rules for all countries.

## 11.6 Tests, glossary and links

### 11.6.1 Tests

The file `tests/test_ch11_prompts.py` has 20 tests. They can be run without the language model; in three of them, the saved replies are read. Run them with `python -m pytest tests/test_ch11_prompts.py -v`.

| Test | What is checked |
| --- | --- |
| Editions | Every passage in the corpus has an edition. |
| *Scope line* | There is a *scope line* only if the passage has a scope note. The edition is on the second line, and the text of the passage is last. |
| Limit on words | Passages are kept in the order of the search. If one would go over the limit, it is left out, and a shorter one after it is kept. |
| First passage | The first passage is kept even if it is over the limit by itself. |
| Passages for the question bank | For each of the 32 questions, three passages are sent, with at most 600 words in total. |
| Rule on reply length | For each reply length, the system message is the instructions and then the rule on length. The user message has the question and the labelled passages. |
| Number of words | The words in all the messages are counted. |
| Trials | There are 20 trials with different labels. In each, only the settings in its description are changed, and `SETTINGS` stays the same. |
| Different replies | If the same reply appears twice, it is counted once. |
| Reply from Ollama | The tokens, the time and the reason why the reply ended are read correctly, and nanoseconds are changed to seconds. |
| Ids that are cited | Several ids in one pair of brackets are found, and each is counted once. Brackets without an id are ignored. |
| Sentences | A text is split at the end of each sentence. If an id is after the full stop, it is counted with the sentence before it. |
| Citations | Ids that were not sent, and sentences without a citation, are counted correctly. |
| Country or organisation | If an Irish, US or Eurostat-OECD passage is cited and the country or organisation is not mentioned, it is found. Passages without a scope note, and those from ESA 2010, are not checked. |
| Answering the question bank | There is one answer for each of the 32 questions, with three passage ids. In commercial use, the licence of every passage sent allows it. |
| Summary | The counts for three made-up answers are correct. |
| Saving and loading | The answers are the same after they are saved and loaded again, and the name of the language model and the date are added. |
| Saved trials | The results in 11.4.4 are correct: for example, run 1 is different from run 2, and there are 1, 5 and 5 different replies at temperatures 0, 0.7 and 1.5. |
| Saved answers | The counts in 11.5.4 for the 64 answers are correct, and the full reply to question q2-01 is the same as in run 2 of the trials. |
| Saved answers with a limit of 800 tokens | The counts for the 32 full replies are correct. Only the reply to question q2-01 and the six that were cut off are different from those with a limit of 400, and the six have 449 to 529 tokens. |

For the test on answering the question bank, a function takes the place of the language model and returns the first id in the prompt. Therefore, this test checks the code, not the language model.

### 11.6.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Context, system message, scope line and the settings other than temperature are explained where they are first used.

### 11.6.3 Links

- [Ollama: Modelfile reference (settings and defaults)](https://docs.ollama.com/modelfile)
- [Ollama: usage fields in a reply](https://docs.ollama.com/api/usage)
- [Ollama: chat API](https://docs.ollama.com/api/chat)
- [Amazon Bedrock: inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-parameters.html)
- [Qwen3-4B-Instruct-2507 model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [UK government: Meet the data quality dimensions](https://www.gov.uk/government/news/meet-the-data-quality-dimensions)
- [Python: the re module](https://docs.python.org/3/library/re.html)
