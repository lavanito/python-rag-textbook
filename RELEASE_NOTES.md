# Release notes

## 0.9.0

First release of *The Governed RAG*.

**In this release**

- **Book:** Chapters 1 to 15, Appendix A (knowledge graph) and Appendix B (glossary).
- **Code:** one tested Python file for each chapter, and the programs that build the data files and the page.
- **Data:** the quoted passages with their sources and licences, the question bank, the definitions, the knowledge graph and the saved replies.
- **Demonstration version:** one page that works without a server (`app/index.html`), with the comparison with and without definitions, rules and ratings, the use cases, the pilot checklist, the operating limits and the review list.

**Results and limits**

- The results, including the weak ones, are in Chapter 15 and on the page. Each is labelled a training score (the rules were written while reading these questions) or a fair score (the questions were written after the rules were fixed).
- **Replies to the question bank:** each of the 56 was compared with its question on 17 December 2026. After four corrections, 45 are right, 6 partly right, none wrong and 5 unanswered. Partly right: q2-21, q2-25, q2-26, q5-02, q5-03 and q5-04. Unanswered: q2-29, q2-30, q5-05, q7-01 and q8-01. This is a training score. The AI coding assistant proposed the marks, and the author has not judged every one.
- **Test with two large language models** (`data/outcome_test/`): 12 questions, each with and without the definitions, rules and data quality ratings. It is not a test of the Governed RAG: its small language model and its code were not used.
- The page's operating limits list what the demonstration version does not do. What-if questions, for example, are not calculated.
- This is not production software.

**Still to come**

- A last edit of the book's text for readability. Version 1.0.0 will follow it.

**Licences**

- Code: MIT. Book text: CC BY 4.0.
- The quoted passages and the source data keep their publishers' terms (`data/corpus/SOURCES.md`). Some passages may be quoted only, and those from the IMF are for non-commercial use.
