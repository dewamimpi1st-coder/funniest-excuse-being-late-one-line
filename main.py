#!/usr/bin/env python3
"""Print one deadpan excuse for being late."""

from pathlib import Path

LINE = (
    "Sorry I'm late, I was outside rehearsing this apology "
    "so it wouldn't sound rehearsed."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
