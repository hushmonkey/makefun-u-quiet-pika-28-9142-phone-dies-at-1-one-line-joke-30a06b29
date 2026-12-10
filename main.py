#!/usr/bin/env python3
"""Emit the phone-at-1-percent one-liner into the graded output file."""

from pathlib import Path


def one_line_valid(candidate: str) -> bool:
    trimmed = candidate.strip()
    return bool(trimmed) and len(trimmed) <= 140 and "\n" not in trimmed


def write_entry(target_dir: str) -> None:
    folder = Path(target_dir)
    folder.mkdir(parents=True, exist_ok=True)
    text = "My phone died at 1% mid-sentence, so somewhere a text now just reads 'hel' and I must live with that."
    if not one_line_valid(text):
        raise SystemExit("the chosen line is too long or split across lines")
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    import os

    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
