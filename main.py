#!/usr/bin/env python3
"""Entry for: Funniest One-Line Review of Being Human Wins.

Writes one product review of being human to entry.txt: a single
sentence of 25 words or fewer closing with a star rating. The joke
pairs two specific everyday failures of the human model: walking
into a room and forgetting the quest, and knees that forecast rain
better than the weather app. Excellent sunsets are the one feature
that shipped working, which earns the product its two stars.
"""

import os
from pathlib import Path

LINE = (
    "Excellent sunsets, broken save system: I walk into rooms, "
    "forget the quest, and my knees now forecast rain better "
    "than the weather app. ★★☆☆☆"
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 180, f"gate is 1-180 characters, got {len(LINE)}"
    words = LINE.replace("★", " ").replace("☆", " ").split()
    assert len(words) <= 25, f"review must be 25 words or fewer, got {len(words)}"
    assert LINE.endswith("★★☆☆☆"), "review must close with its star rating"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters, {len(words)} words)")


if __name__ == "__main__":
    main()
