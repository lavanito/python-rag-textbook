# The Governed RAG: code for the textbook

*Retrieval-augmented generation in which every figure is shown with its source, edition and data quality rating*

This repository holds the tested Python code for *The Governed RAG*, a textbook on retrieval-augmented generation (RAG). In RAG, a search first finds passages that match the question; they are sent to a language model with the question, and the answer is the language model's output, based on those passages.

The running example is a small corpus of passages on GDP statistics, quoted from published national accounts manuals, and a bank of test questions. The same material is used in the demonstration version, a page that opens in a browser (`app/index.html`).

## What the code is, and is not

- **Written to be read.** Plain loops, full names, one step per line, results printed between steps. It is slower than it could be, on purpose.
- **Tested.** Every function the book shows is checked automatically on every change.
- **Not production software.** It shows how each part works; it does not handle scale, security or failure the way a live system must.
- **Local and open source.** It runs on an ordinary laptop. No paid service is needed to run the book's code or the demonstration version.

## Layout

| Folder or file | What it holds |
| --- | --- |
| `ragbook/` | One file per chapter, named `chNN_topic.py` (for example `ch03_keyword_search.py`) |
| `book/` | The signed-off chapter text, one Markdown file per chapter (CC BY 4.0) |
| `tests/` | The checks for each chapter, and the rule that code is reused forward only |
| `app/` | The demonstration version's page and its data, written by `tools/` (see `app/README.md`) |
| `tools/` | The programs that build the data files and the page (see `tools/README.md`) |
| `SOURCES.md` | The edition and full source of every figure in the pictures |
| `FAILURES.md` | 28 failures found while building, how each was detected and what was done |
| `data/corpus/` | Quoted passages, each with source, edition, paragraph reference and licence |
| `data/question_bank/` | Test questions, each with the passages that should answer it |
| `requirements.txt` | The packages to install, with fixed versions |

## Code is reused forward only

A chapter's file may import functions from earlier chapters, never from the same or later ones. Chapter 5 may use Chapter 3; Chapter 3 never uses anything from Chapter 5. The test `tests/test_import_direction.py` checks every import on every change, and also checks that it catches a deliberate mistake.

## The language model tests

The tests use data frozen as of 8 October 2026, from published editions of the World Bank WDI and the Penn World Table. They test the methods, so they are not run again when the data is revised. They are run again only when the method changes: the rules, the code, the language model or the questions.

## Running the tests

On your own computer, from this folder:

```
pip install -r requirements.txt
python -m pytest -v
```

GitHub runs the same tests on every change. The **Actions** tab shows each run; each step's name says what it proved.

## Tools

| Tool | Job | Licence |
| --- | --- | --- |
| Python | The language | PSF licence |
| pytest | Runs the tests | MIT |

The chapters also use Ollama and Qwen3 (the local language model), sentence-transformers, bm25s and Chroma; `requirements.txt` lists every package and version.

## Licences

- **Code:** MIT (see `LICENSE`). Reuse it with credit.
- **Book text** (`book/`): CC BY 4.0 (see `LICENSE-BOOK.md`). Share and adapt it with credit.
- **Quoted passages** in `data/corpus/` keep their publishers' terms, recorded beside each passage.

## Status

Version 0.9.0. Chapters 1 to 15 and both appendices are signed off; a last edit of the text for readability is still to come, and version 1.0.0 will follow it. A test checks that every code block in `book/` is an exact copy of the tested code.

## How to cite

Use "Cite this repository" on GitHub, or `CITATION.cff`. The DOI of version 0.9.0 is https://doi.org/10.5281/zenodo.25324100. The figures come from nni-model 0.9.0, https://doi.org/10.5281/zenodo.25325176.

## Author

Lavan Mahadeva. Copyright (c) 2026 Lavan Mahadeva Limited.

An AI coding assistant wrote the code with the author's guidance. It wrote the first draft of the book and continually checked for consistency and obvious errors. The author wrote the final version, made the decisions and checked the results.

The book began from the author's notes on DeepLearning.AI's course [Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation), taught by Zain Hasan. The code in the book was written separately.
