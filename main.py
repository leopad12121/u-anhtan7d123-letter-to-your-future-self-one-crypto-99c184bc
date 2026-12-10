"""Write a letter to your future self about one crypto lesson, in one
line, to /output/entry.txt.

The letter is about a seed phrase scribbled on a diner napkin and cleared
away with the plates: $12,000 of Bitcoin, gone with the ketchup. One
specific memory, the lesson it taught, and what the writer does
differently now.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LETTER = "Dear future me \u2014 Remember the seed phrase you scribbled on a napkin at a diner, the one the waiter cleared with the plates? $12,000 of Bitcoin, gone with the ketchup. You cried in the parking lot. Now your keys live in steel, in two places, and never again on anything a waiter can clear. \u2014 Me"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
