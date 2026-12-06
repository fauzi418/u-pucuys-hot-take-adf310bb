"""Hot Take entry: write one controversial-but-true take on AI coding
agents to /output/entry.txt.

The take is a single unhedged sentence, 1-199 characters.
"""

import os

TAKE = (
    "AI coding agents don't replace engineers; they expose which "
    "engineers never actually understood the code they shipped."
)

MAX_CHARS = 199
MIN_CHARS = 1

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_take(take: str) -> None:
    """The gate requires UTF-8 text of 1-199 chars, one sentence."""
    if not (MIN_CHARS <= len(take) <= MAX_CHARS):
        raise ValueError(f"take must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(take)}")
    if not take.strip():
        raise ValueError("take must not be only whitespace")
    if "\n" in take or "\r" in take:
        raise ValueError("take must be a single line with no newline")
    # One sentence: exactly one sentence-terminating period, at the end.
    if take.count(".") != 1 or not take.endswith("."):
        raise ValueError("take must be exactly one sentence")


def main() -> None:
    validate_take(TAKE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TAKE)


if __name__ == "__main__":
    main()
