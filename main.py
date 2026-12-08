"""Crypto and AI 2027 prediction: write the bold line to /output/entry.txt for the judge."""

import os

LINE = "In 2027, the first AI agent will earn a salary higher than its human manager — and HR will still list it as 'contractor, no benefits.'"
LIMIT = 200


def entry_text():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text())


def main():
    try:
        write_entry()
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(entry_text())


if __name__ == "__main__":
    main()
