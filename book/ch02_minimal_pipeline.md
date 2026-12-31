# Chapter 2 — A minimal RAG pipeline

## 2.1 The purpose of this chapter

The purpose of this chapter is to demonstrate a minimal RAG pipeline, so that any reader can follow the steps. A question about national accounts is answered from quoted passages, in five steps. Each step is one function; in later chapters, steps are replaced one at a time with better ones.

Every answer in this chapter shows which passages it was based on. But nothing is checked yet.

**RAG** (retrieval-augmented generation) means that passages that match the question are found by a search and sent to a language model with the question. The answer is the language model's output, and should be based on those passages.

1. Load the corpus: read the 57 quoted passages from file (2.2).
2. Find matching passages: keep the three that share the most words with the question (2.3).
3. Build the prompt: put rules, question and passages into messages for the language model (2.4).
4. Ask the language model: send the messages to Qwen3 running on your own computer (2.5).
5. Put the steps together: one function that runs steps 2 to 4 and returns the answer with the ids of the passages used (2.6).

**Code file:** `ragbook/ch02_minimal_pipeline.py`

**Uses:** Chapter 1 (`split_into_words`, `format_passages`, `load_passages`); Python's standard library; Ollama with the model `qwen3:4b-instruct`.

**Data:** `data/corpus/passages.jsonl`, 57 passages quoted word for word from ten manuals, statistics offices and books, each with its source, paragraph reference, edition, licence and scope. `data/corpus/SOURCES.md` lists the sources and their terms. Why national accounts are used as the example is explained in [the part on the data product](data_product.md), before Chapter 1.

**Before you start:** install Ollama from ollama.com, then run `ollama pull qwen3:4b-instruct` once. The download is 2.5 GB. The language model can run on the processor; no graphics card is needed, and no internet connection once it is downloaded.

**If Ollama crashes on an older graphics card:** Ollama uses the graphics card if it finds one. On the 2015 laptop this book was tested on, its model process crashed with error 0xc0000005 ("The memory could not be …"). Hiding the graphics card makes Ollama use the processor only. In PowerShell, run `setx CUDA_VISIBLE_DEVICES -1` and `setx GGML_VK_VISIBLE_DEVICES -1` once, then quit Ollama and start it again.

| Section | Step | Function built |
| --- | --- | --- |
| 2.2 | Load the corpus | `load_corpus` |
| 2.3 | Find matching passages | `topic_words`, `find_matching_passages` |
| 2.4 | Build the prompt | `build_prompt` |
| 2.5 | Ask the language model | `ask_model` |
| 2.6 | Put the steps together | `answer_question` |

## 2.2 Step 1: load the corpus

### 2.2.1 Principles

The **corpus** is the full set of passages that is searched. Here it is one file in the JSON Lines format from Chapter 1 (on Python basics), one passage per line.

Each passage has more than its text. The `id` lets an answer cite it; `source` and `reference` let a reader find it in the original; `scope` says whether it is an international or regional standard, guidance, one country's practice or a textbook.

The `id` shows where a passage comes from: a short code for the source, then the place in it or a short name. For example, `esa10-8.94` is paragraph 8.94 of ESA 2010, and `cso-gnistar-4` is paragraph 4 of the page on modified GNI (also written GNI*) of Ireland's Central Statistics Office.

| Code | Source |
| --- | --- |
| `sna08` | United Nations and others, System of National Accounts 2008 (SNA) |
| `sna25` | United Nations and others, System of National Accounts 2025 (SNA) |
| `esa10` | Eurostat, European System of Accounts (ESA 2010) |
| `qna17` | International Monetary Fund (IMF), Quarterly National Accounts Manual, 2017 |
| `ppp23` | Eurostat and OECD, Methodological Manual on Purchasing Power Parities, 2023 |
| `una14` | OECD, Understanding National Accounts, 2014 |
| `wb13` | World Bank, Measuring the Real Size of the World Economy, 2013 |
| `bea` | US Bureau of Economic Analysis, NIPA Handbook |
| `cso` | Central Statistics Office Ireland, page on modified GNI |
| `ons` | UK Office for National Statistics, blog post on measuring productivity |

Questions have ids too: q2-22 is question 22 of type 2, the definition questions.

### 2.2.2 Code

`ragbook/ch02_minimal_pipeline.py`, function `load_corpus`

```python
def load_corpus(file_path=CORPUS_FILE):
    """
    Read the quoted corpus into a list of passage records.

    Each record has the passage text and the facts about it: id, source,
    reference, edition, licence and scope.

    Example:
        passages = load_corpus()
        passages[0]["id"] returns "sna08-2.144"
    """
    passages = load_passages(file_path)
    return passages
```

### 2.2.3 Annotations

- `file_path=CORPUS_FILE` gives the argument a **default value**: called with no argument, the function reads the book's corpus. A test can pass another file.
- `CORPUS_FILE` is set near the top of the code file from the location of the code file itself, so the function works from any folder.
- The function only calls `load_passages` from Chapter 1. It exists so that the corpus is loaded in the same way, by one name, in every later chapter where it is used.

## 2.3 Step 2: find matching passages

### 2.3.1 Principles

Only the passages chosen here are put into the prompt, so this step decides which facts the answer can use. If the passage with the answer is left out, the answer cannot be based on it.

Because this is a minimal RAG pipeline, this chapter uses a very simple method. Drop common words such as "the" and "what" from the question; the words left are its **_topic words_**. Each passage scores one point for every topic word it contains, and the highest-scoring passages are kept. In search engines, topic words are called keywords, and the dropped words are called stop words.

Matching the whole question as one piece of text would find nothing, because no passage contains the question word for word. Matching word by word avoids that.

### 2.3.2 Code

`ragbook/ch02_minimal_pipeline.py`, the set `COMMON_WORDS` and the functions `topic_words` and `find_matching_passages`

```python
# Words so common that matching on them says nothing about the topic.
COMMON_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does",
    "for", "from", "get", "how", "in", "is", "it", "its", "of", "on", "or",
    "s", "should", "that", "the", "this", "to", "what", "when", "which",
    "who", "why", "with", "you",
}
# "s" is what is left of "country's" once the apostrophe is removed.
```

```python
def topic_words(text):
    """
    Return the words of a text that say what it is about.

    The text is split into lower-case words (Chapter 1) and common words
    such as "the" and "what" are dropped. Each word is kept once.

    Example:
        topic_words("What is the GDP deflator?")
        returns ["gdp", "deflator"]
    """
    kept = []
    for word in split_into_words(text):
        if word not in COMMON_WORDS and word not in kept:
            kept.append(word)
    return kept
```

```python
def find_matching_passages(passages, question, how_many=3):
    """
    Return the passages that share the most topic words with the question.

    Each passage scores one point for every topic word of the question it
    contains. Passages scoring zero are left out. The rest are sorted,
    highest score first; passages with equal scores keep their order in
    the corpus. At most how_many passages are returned.

    Example:
        find_matching_passages(passages, "What are the terms of trade?", 2)
        returns the passages sna08-15.187 and esa10-10.47, which contain
        both "terms" and "trade".
    """
    wanted = topic_words(question)
    scored = []
    for passage in passages:
        words_in_passage = split_into_words(passage["text"])
        score = 0
        for word in wanted:
            if word in words_in_passage:
                score = score + 1
        if score > 0:
            scored.append((score, passage))

    # Sort by score, highest first. Python's sort keeps the original order
    # of items with equal scores, so ties stay in corpus order.
    scored.sort(key=lambda pair: pair[0], reverse=True)

    best = []
    for score, passage in scored[:how_many]:
        best.append(passage)
    return best
```

### 2.3.3 Annotations

- `COMMON_WORDS` is a **set**: a collection with no order and no repeats, written between curly brackets. Checking whether a word is in a set is fast, whatever its size.
- `scored.append((score, passage))` stores a **tuple**: values kept together in round brackets, here two, a score and a passage. A tuple can have any number of values and, unlike a list, cannot be changed once it is made. The score and its passage stay together when the list is sorted.
- `scored.sort(key=lambda pair: pair[0], reverse=True)` sorts by the first value of each tuple, highest first. `lambda pair: pair[0]` is a one-line function with no name: given a pair, return its first value.
- `scored[:how_many]` is a **slice**: the first `how_many` items of the list, or all of them if there are fewer.
- A passage scores the same for a word that appears once or ten times, and a rare word such as "deflator" counts no more than a common one such as "income". Both are dealt with in Chapter 3 (on keyword search).

## 2.4 Step 3: build the prompt

### 2.4.1 Principles

A chat model's input is a list of **messages**, each with a role. The **system** message sets the rules for the whole exchange; the **user** message contains the request. Together they are the prompt: everything sent to the language model.

The rules here do three things. They limit the language model to the passages given, they ask for the passage id after each sentence, and they tell the language model to say so when the passages do not answer the question.

The language model does not always follow these rules. In this minimal RAG pipeline, its output is not checked. In Chapter 14, answers are checked against their passages.

### 2.4.2 Code

`ragbook/ch02_minimal_pipeline.py`, the text `INSTRUCTIONS` and the function `build_prompt`

```python
INSTRUCTIONS = (
    "You answer questions about national accounts. "
    "Use only the passages given below the question. "
    "After each sentence of your answer, give the id of the passage it comes from "
    "in square brackets, for example [esa10-8.94]. "
    "If the passages do not answer the question, say so and do not guess."
)
```

```python
def build_prompt(question, passages):
    """
    Put the instructions, the question and the passages into messages for the model.

    A chat model reads a list of messages. The "system" message sets the
    rules; the "user" message contains the question and the evidence.

    Example:
        build_prompt("What is GNI?", [passage])
        returns [{"role": "system", "content": INSTRUCTIONS},
                 {"role": "user", "content": "Question: What is GNI?\\n\\n"
                                             "Passages:\\n\\n[esa10-8.94] ..."}]
    """
    user_text = f"Question: {question}\n\nPassages:\n\n{format_passages(passages)}"
    messages = [
        {"role": "system", "content": INSTRUCTIONS},
        {"role": "user", "content": user_text},
    ]
    return messages
```

### 2.4.3 Annotations

- `INSTRUCTIONS` is one string written across several lines. Strings placed side by side inside round brackets are joined into one.
- `format_passages` (Chapter 1) puts each passage's id, source and reference on a line above its text. The language model can then cite `[esa10-8.94]` because it has seen that label.
- The question appears once, in the user message. The system message contains only the rules.

## 2.5 Step 4: ask the language model

### 2.5.1 Principles

**Ollama** is a free program that runs language models on your own computer. It listens at the address `http://localhost:11434`; "localhost" means this computer, so nothing leaves it.

**Qwen3 4B Instruct** is an open language model from Alibaba under the Apache 2.0 licence; "4B" means about 4 billion numbers (parameters) set in training. It is small enough for a laptop processor. "Instruct" marks the version that answers directly. Ollama's plain `qwen3:4b` is the "thinking" version, which writes out its reasoning before every answer; on a laptop that is slow, and the reasoning can use up the length limit before the answer begins.

The code sends the messages as **JSON** (Chapter 1) to Ollama's chat address and reads the reply from the JSON that comes back. Settings for the language model go inside `options`.

A language model produces its output one token at a time. For each, it gives every possible next token a probability, and the settings decide how one is drawn from them. This chapter uses the values Qwen recommends and fixes the random draws so that results repeat, with one exception (2.5.3); the settings are compared in Chapter 11 (on prompts and settings).

### 2.5.2 Code

`ragbook/ch02_minimal_pipeline.py`, function `ask_model`

```python
def ask_model(messages, model=MODEL, url=OLLAMA_URL):
    """
    Send the messages to the local model through Ollama and return its reply.

    Settings (all inside "options"):
        temperature, top_p, top_k, min_p
                       how the next word is drawn; the values Qwen recommends
                       for this model (see 2.5.3)
        seed 42        fixes the random draws, so the same prompt gives the
                       same reply, except that the first request after the
                       model loads can differ (see 2.5.3); a repeatable
                       reply, not necessarily a correct one
        num_ctx 4096   the context window: prompt plus reply, in tokens
        num_predict    the longest reply allowed, in tokens (pieces of words)

    Example:
        ask_model(build_prompt("What is GNI?", passages))
        returns a short answer citing [esa10-8.94]
    """
    request_body = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "top_p": 0.8,
            "top_k": 20,
            "min_p": 0,
            "seed": 42,
            "num_ctx": 4096,
            "num_predict": 400,
        },
    }
    data = json.dumps(request_body).encode("utf-8")
    request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

    # Running on a laptop processor, a reply can take a minute or more.
    with urllib.request.urlopen(request, timeout=600) as response:
        reply = json.loads(response.read().decode("utf-8"))
    return reply["message"]["content"]
```

### 2.5.3 Annotations

- `top_k` 20 keeps only the 20 most likely tokens. `top_p` 0.8 keeps, from those, the most likely tokens whose probabilities add up to 0.8. `min_p` 0 makes no further cut.
- `temperature` sets how strongly the draw favours the most likely token: 0 always takes it; higher values spread the choice. 0.7, with the three settings above, is what [Qwen's model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) suggests for this model.
- `seed` fixes the random draws, so results repeat without temperature 0. In Chapter 11's trials the same prompt and seed gave the same reply every time except on the first request after the language model loaded (11.4.4), so a rerun of 2.7 can give a different first answer from the one printed there.
- `seed` is set to 42 here. Any whole number would do, as long as the same one is used each time. If we start from the same seed, the same reply is given each time and that may seem reliable, but if that reply is wrong, it is wrong every time. Programmers often choose 42 as a joke: in *The Hitchhiker's Guide to the Galaxy*, it is the answer to the ultimate question of life.
- `num_ctx` is the **context window**: the most tokens the language model can process at once, prompt and reply together. Ollama's default has changed between versions and depends on the graphics card's memory; therefore it is set by the code. This chapter's three prompts are about 280 to 500 words long, well inside 4,096 tokens; more passages are sent in later chapters.
- `num_predict` caps the reply at 400 **tokens**. A token is a word or part of a word; 400 tokens is roughly 300 English words.
- `"stream": False` asks for the whole reply at once rather than word by word.
- Ollama has other settings, such as `repeat_penalty` and `stop`. They stay at Ollama's defaults here; Chapter 11 covers them.
- `urllib.request` is part of Python's standard library, so no package has to be installed.
- `with ... as response:` opens the connection and closes it when the indented lines finish, even if one of them fails.
- `timeout=600` waits up to ten minutes before giving up. On the 2015 test laptop the three answers in 2.7 took about 3 minutes together.

## 2.6 Step 5: put the steps together

### 2.6.1 Principles

The last function runs steps 2 to 4 in order and returns three things: the question, the ids of the passages used and the answer. Keeping the ids beside the answer lets a reader check each citation.

When no passage matches, the language model is not asked. A language model given no passages may answer from what it learned in training, which cannot be cited or checked in this book.

### 2.6.2 Code

`ragbook/ch02_minimal_pipeline.py`, the text `NO_MATCH` and the function `answer_question`

```python
NO_MATCH = "No passage in the corpus matches this question, so it is not answered."
```

```python
def answer_question(question, passages, ask=ask_model, how_many=3):
    """
    Answer a question from the corpus: find passages, build the prompt, ask.

    If no passage matches, the model is not asked at all; the answer says so.
    The function that asks the model is an argument, so the tests can pass
    a stand-in that needs no model.

    Example:
        answer_question("How do you get from GNI to net national income?", passages)
        returns {"question": "How do you get ...",
                 "passage_ids": ["sna08-2.144", "bea-ch2-ndp-gni", "cso-gnistar-6"],
                 "answer": "..."}
    """
    found = find_matching_passages(passages, question, how_many)
    if found == []:
        answer = NO_MATCH
    else:
        answer = ask(build_prompt(question, found))

    passage_ids = []
    for passage in found:
        passage_ids.append(passage["id"])

    result = {"question": question, "passage_ids": passage_ids, "answer": answer}
    return result
```

### 2.6.3 Annotations

- `ask=ask_model` makes the function that asks the language model an argument. Normally it is `ask_model`; the tests pass a stand-in that returns a fixed reply, so they run without Ollama and check the pipeline, not the language model's wording.
- `if found == []:` tests for an empty list: no passage scored above zero.
- The result is a dictionary (Chapter 1), so later chapters can add entries, such as the time taken, without changing what is already there.

## 2.7 Running the worked example

From the repository folder, with Ollama running, run:

```text
python -m ragbook.ch02_minimal_pipeline
```

The example loads the corpus and, for three questions, prints the *topic words*, the passages matched and the language model's answer. The retrieval part of the output is fixed:

```text
2.2  Loaded 57 passages

Question: How do you get from GNI to net national income?
2.3  Topic words: ['gni', 'net', 'national', 'income']
     matched [sna08-2.144] System of National Accounts 2008, para. 2.144
     matched [bea-ch2-ndp-gni] US Bureau of Economic Analysis, NIPA Handbook, Chapter 2: Fundamental Concepts
     matched [cso-gnistar-6] Central Statistics Office Ireland, Modified GNI, paragraph 6

Question: What are the terms of trade?
2.3  Topic words: ['terms', 'trade']
     matched [sna08-15.187] System of National Accounts 2008, para. 15.187 (first sentence)
     matched [esa10-10.47] Eurostat, European System of Accounts (ESA 2010), para. 10.47 (part)
     matched [esa10-8.94] Eurostat, European System of Accounts (ESA 2010), para. 8.94

Question: Who counts in a country's population when calculating GDP per head?
2.3  Topic words: ['counts', 'country', 'population', 'calculating', 'gdp', 'per', 'head']
     matched [esa10-11.05] Eurostat, European System of Accounts (ESA 2010), para. 11.05
     matched [wb13-mccarthy-ipd] World Bank, Measuring the Real Size of the World Economy: The Framework, Methodology, and Results of the International Comparison Program (ICP), Chapter 18 (Paul McCarthy), section “Consistency between Time and Space”
     matched [esa10-11.06] Eurostat, European System of Accounts (ESA 2010), para. 11.06
```

**Language model answers.** A run of `qwen3:4b-instruct` on the 2015 test laptop, processor only, on 15 October 2026. The three answers took about 3 minutes together, including loading the language model:

```text
How do you get from GNI to net national income?
To get from GNI to net national income (NNI), you deduct the consumption of fixed capital from GNI. [sna08-2.144]

What are the terms of trade?
The terms of trade are defined as the ratio of the price of exports to the price of imports. [sna08-15.187]

Who counts in a country's population when calculating GDP per head?
When calculating GDP per head, a country's population includes all persons, national or foreign, who are permanently settled in the country's economic territory, even if they are temporarily absent from it. This is because the definition of population for national accounts is based on residence, and individuals are considered residents if they are staying or intend to stay in the country for one year or more, regardless of temporary absences. The calculation uses an annual average head count to provide a suitable basis for estimating national accounts variables or for use as a denominator in comparisons.
```

What the answers show:

- The first two are correct, one sentence each, and cite the passage with the answer. Neither cites the passages that matched on words alone.
- The third is correct and comes from esa10-11.05 and esa10-11.06 (the one-year rule is in 11.06). But it cites no passage, although the rules ask for an id after every sentence. This is an example where the language model did not follow the rule (see 2.4.1). That can always happen, because a rule in the prompt is only text. It makes an output that follows the rule more likely, but each token is still drawn from probabilities (2.5.1), so the rule can be broken. In this minimal RAG pipeline, only a reader would notice; in Chapter 14, citations are checked using code.
- Another language model version may word the answers differently; the passages matched will not change.

What the matches show:

- **Net national income.** The first match, sna08-2.144, is the correct one: net national income is GNI less consumption of fixed capital. But five passages contain all four topic words, and this one comes first only because it is first in the corpus file. The other two shown answer different questions (BEA's US identities, Ireland's modified GNI).
- **Terms of trade.** The passage that defines the terms of trade comes first, and one that explains their effect on real income comes second. The third, esa10-8.94, scores one point for "terms" in the phrase "in net terms". Word matching cannot tell the two senses apart.
- **Population.** The two ESA 2010 passages on population come first and third. Second is McCarthy's passage on extrapolating PPPs, which shares three *topic words* with the question ("country", "calculating", "gdp") but is not about population.

Without Ollama running, the example prints the matches and then a line saying the language model was not asked, with the reason. If Ollama is running but refuses the request, it prints Ollama's error message instead.

## 2.8 How often matching finds the gold passages

Every definition question in the question bank (`data/question_bank/questions.jsonl`) lists its **gold passages**: the passages that state all or part of the expected answer. Running `find_matching_passages` on all 32 definition questions, at least one gold passage is among the top three for 25 of them.

Three of the seven misses show the method's limits:

| Question | What went wrong |
| --- | --- |
| What is the GDP deflator? (q2-16) | The passage writes “GDP deflator” inside curly quotation marks. `split_into_words` (Chapter 1) removes only straight punctuation, so the passage contains the word deflator” with the mark attached, not deflator. |
| What is consumption of fixed capital? (q2-01) | Five passages contain all three words. Equal scores keep corpus order, and the definition (esa10-3.139) comes fourth, so it is not among the three kept. |
| Are remittances part of national income? (q2-21) | Passages with "national" and "income" score two points; the two passages on remittances score one. Every word counts the same, however rare. |

A question with no topic in the corpus can still match. For "What is the capital of Peru?", nine passages match on the word "capital", and the first three are sent to the language model. The question is not answered in any of them. One of the rules in the prompt is for this case: "If the passages do not answer the question, say so and do not guess." The language model should therefore reply that the passages do not give the answer.

In Chapter 3, this step is replaced with keyword scoring in which rare words count for more. In Chapter 10, retrieval is measured in more ways.

## 2.9 Tests for this chapter

The file `tests/test_ch02_minimal_pipeline.py` has ten tests. Retrieval is tested exactly. The language model is replaced by a stand-in, so no test depends on Ollama or on the language model's wording. Run them with `python -m pytest tests/test_ch02_minimal_pipeline.py -v`.

| Test | What is checked |
| --- | --- |
| The corpus loads 57 passages, each with id, source, reference and text | Every passage can be cited |
| `topic_words` drops common words and repeats | "What is the GDP deflator?" gives `["gdp", "deflator"]` |
| `find_matching_passages` ranks by shared *topic words* | The net national income question returns the three passages shown in 2.7, in that order |
| `find_matching_passages` returns at most `how_many` passages | The prompt stays short |
| `find_matching_passages` returns nothing when no word matches | A question about Dublin restaurants finds no passage |
| Matching finds a gold passage for 25 of the 32 definition questions | The count given in 2.8 |
| `build_prompt` puts the rules first and labelled passages after the question | The prompt has exactly the layout shown in 2.4 |
| `answer_question` sends only the matched passages | Each passage id returned was in the prompt |
| `answer_question` does not ask the language model when nothing matches | No answer without evidence |
| `ask_model` sends its settings inside `options` and reads the reply | All seven settings reach the language model, and the request names `qwen3:4b-instruct` |

The corpus has its own tests (`tests/test_corpus.py`): every passage has all its fields, scope notes are present where needed, and publishers' limits are kept.

## 2.10 Glossary and links

Terms are defined in the [glossary](appB_glossary.md). Python terms and language model settings are explained where they are first used.

**Links**

- [Ollama: download](https://ollama.com/download)
- [Ollama API: chat](https://docs.ollama.com/api/chat)
- [Qwen3 on Ollama: model versions](https://ollama.com/library/qwen3/tags)
- [Qwen3 4B Instruct model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Apache License 2.0 (Qwen3's licence)](https://www.apache.org/licenses/LICENSE-2.0)
- [Python `urllib.request`](https://docs.python.org/3/library/urllib.request.html)
- [Python sorting how-to](https://docs.python.org/3/howto/sorting.html)
- [Corpus sources and licences](https://github.com/lavanito/python-rag-textbook/blob/main/data/corpus/SOURCES.md)
- [Chapter 2 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch02_minimal_pipeline.py)
