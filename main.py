"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line for a programmer to /output/entry.txt.
Stdlib only, deterministic: the same line every run, no clock, no
randomness, no network.
"""

import os

LINE = (
    "Your sign this week is the Merge Conflict: you will meet two versions "
    "of yourself this week, and neither one will rebase."
)


def validate(text: str) -> None:
    """Gate: UTF-8, 1-159 characters, not only whitespace, one line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 159:
        raise ValueError(f"entry is {len(text)} chars, over the 159 limit")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
