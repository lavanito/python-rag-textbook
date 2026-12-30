# Book text

The text of *The Governed RAG*: the front matter (`front_matter.md`), the
introduction (`introduction.md`) and the
signed-off chapters, one Markdown file per chapter, named like the code file
they explain (`ch01_python_basics.md` explains `ragbook/ch01_python_basics.py`).
Diagrams are PNG files in `images/`, named by their widget id in the shared document.

Chapters are drafted and edited in a shared document. A chapter moves here
when it is signed off; later changes are made here.

`tests/test_book_code_matches.py` checks that every Python code block in these
files is an exact copy of a function in the matching code file.

Licence: the text in this folder is under CC BY 4.0 (see `LICENSE-BOOK.md`).
The code is under MIT (see `LICENSE`).
