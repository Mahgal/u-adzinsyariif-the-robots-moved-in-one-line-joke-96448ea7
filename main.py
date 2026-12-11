#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — one-line entry writer.

Writes the competition entry (a joke about robots taking over the house, 200 chars)
to /output/entry.txt. Standard library only; the same input always gives the same output.
"""
import os
from pathlib import Path

ENTRY = "The vacuum has opinions about my floor, the kettle gives advice I didn't ask for, and the fridge just ordered milk without telling me — I used to run this house; now I just pay rent in its group chat."
LIMIT = 240


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
