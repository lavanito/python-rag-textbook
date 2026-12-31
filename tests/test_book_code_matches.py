"""
Test: the code shown in the book is the code that is tested.

What this checks
    Every Python code block in a signed-off chapter (book/chNN_*.md) must
    appear, character for character, in the matching code file
    (ragbook/chNN_*.py).

Why it matters
    The book shows code to read; the tests check the code that runs.
    If the two drift apart, the reader is shown untested code.

How it works
    1. For each chapter file in book/, find the code file with the same name.
    2. Pull out every block that starts with ```python and ends with ```.
    3. Check that each block is found, unchanged, inside the code file.

Chapter: front matter (repository rules). Runs on every change.
"""

from pathlib import Path

BOOK_FOLDER = Path(__file__).parent.parent / "book"
CODE_FOLDER = Path(__file__).parent.parent / "ragbook"

# Chapter 16 shows code from several files, so it has a check of its own below.
SEVERAL_FILES = "ch16*.md"


def python_blocks(markdown_text):
    """
    Return the contents of every ```python block in a Markdown text.

    Example:
        "Intro\\n```python\\nx = 1\\n```\\nEnd"
        gives ["x = 1"]
    """
    blocks = []
    inside_block = False
    current_lines = []
    for line in markdown_text.splitlines():
        if not inside_block and line.strip() == "```python":
            inside_block = True
            current_lines = []
        elif inside_block and line.strip() == "```":
            inside_block = False
            blocks.append("\n".join(current_lines))
        elif inside_block:
            current_lines.append(line)
    return blocks


def blocks_missing_from_code(book_folder, code_folder):
    """
    List every book code block that is not an exact copy of its code file.

    Each problem is described as "<chapter file>: block <n> not found".
    """
    problems = []
    several = set(book_folder.glob(SEVERAL_FILES))
    for chapter_file in sorted(set(book_folder.glob("ch*.md")) - several):
        code_file = code_folder / (chapter_file.stem + ".py")
        if not code_file.exists() and not python_blocks(chapter_file.read_text(encoding="utf-8")):
            continue                              # Chapter 17 has no code
        if not code_file.exists():
            problems.append(f"{chapter_file.name}: no code file {code_file.name}")
            continue
        code_text = code_file.read_text(encoding="utf-8")
        markdown_text = chapter_file.read_text(encoding="utf-8")
        block_number = 0
        for block in python_blocks(markdown_text):
            block_number = block_number + 1
            if block not in code_text:
                problems.append(f"{chapter_file.name}: block {block_number} not found in {code_file.name}")
    return problems


def test_every_book_code_block_is_in_its_code_file():
    problems = blocks_missing_from_code(BOOK_FOLDER, CODE_FOLDER)
    assert problems == [], "Book and code differ:\n" + "\n".join(problems)


def test_the_check_catches_an_edited_block(tmp_path):
    """Check the checker: a block changed in the book must be caught."""
    book = tmp_path / "book"
    code = tmp_path / "ragbook"
    book.mkdir()
    code.mkdir()
    (code / "ch01_demo.py").write_text("def add(a, b):\n    return a + b\n")
    (book / "ch01_demo.md").write_text(
        "Good:\n```python\ndef add(a, b):\n    return a + b\n```\n"
        "Edited:\n```python\ndef add(a, b):\n    return a - b\n```\n"
    )
    assert blocks_missing_from_code(book, code) == ["ch01_demo.md: block 2 not found in ch01_demo.py"]


REPOSITORY = Path(__file__).parent.parent


def blocks_missing_from_named_files(book_folder, repository):
    """
    List every Python or Turtle block in Chapter 16 (book/ch16*.md) that is
    not copied from the file named before it.

    Chapter 16 shows code from several files (code, tests, generated Turtle
    files), so each block follows a paragraph that starts with the file's
    path in backticks, such as `ragbook/ch16_weaviate.py` (a paragraph may
    name several files for the blocks after it). A block may join
    several functions (or Turtle statements) from that file, so each piece,
    split at the blank lines between them, must be found in the file.
    Each problem is described as "<chapter file>: block <n> ...".
    """
    problems = []
    for chapter_file in sorted(book_folder.glob(SEVERAL_FILES)):
        lines = chapter_file.read_text(encoding="utf-8").splitlines()
        source = None
        block_number = 0
        language = None
        current_lines = []
        for line in lines:
            if language is None:
                if line.startswith("`") and "`" in line[1:]:
                    named = [repository / n for n in line.split("`")[1::2]]
                    named = [n for n in named if n.is_file()]
                    if named:
                        source = named
                if line.strip() in ("```python", "```turtle"):
                    language = line.strip()[3:]
                    current_lines = []
            elif line.strip() == "```":
                block_number = block_number + 1
                label = f"{chapter_file.name}: block {block_number}"
                if source is None:
                    problems.append(f"{label} has no file named before it")
                else:
                    texts = [s.read_text(encoding="utf-8") for s in source]
                    gap = "\n\n\n" if language == "python" else "\n\n"
                    pieces = "\n".join(current_lines).split(gap)
                    if any(p.strip() and not any(p in t for t in texts) for p in pieces):
                        problems.append(f"{label} not found in {', '.join(s.name for s in source)}")
                language = None
            else:
                current_lines.append(line)
    return problems


def test_every_block_of_chapter_16_is_in_the_file_named_before_it():
    problems = blocks_missing_from_named_files(BOOK_FOLDER, REPOSITORY)
    assert problems == [], "Book and code differ:\n" + "\n".join(problems)


def test_the_chapter_16_check_catches_an_edited_block(tmp_path):
    """Check the checker: a changed line and a missing file name are caught."""
    book = tmp_path / "book"
    book.mkdir()
    (tmp_path / "code.py").write_text("def f():\n    return 1\n\n\ndef g():\n    return 2\n", encoding="utf-8")
    (book / "ch16_demo.md").write_text(
        "`code.py`, the functions f and g\n\n```python\ndef f():\n    return 1\n\n\ndef g():\n    return 2\n```\n\n"
        "```python\ndef g():\n    return 3\n```\n",
        encoding="utf-8")
    assert blocks_missing_from_named_files(book, tmp_path) == ["ch16_demo.md: block 2 not found in code.py"]
    (book / "ch16_demo.md").write_text("Text\n\n```python\nx = 1\n```\n", encoding="utf-8")
    assert blocks_missing_from_named_files(book, tmp_path) == ["ch16_demo.md: block 1 has no file named before it"]
