"""One Line: The Fridge at Midnight.

Writes the single-sentence entry to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight for water, then ate cold rice "
    "over the sink with my fingers like a raccoon who pays rent and "
    "still isn't trusted with cutlery."
)


def main() -> None:
    # Gate: one sentence, 1-280 characters, not only white space.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
