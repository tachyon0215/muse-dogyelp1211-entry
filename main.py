"""Write this dog's one-line Yelp review of living with its human."""

import os
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ for Kevin the Roomba, who steals my dropped popcorn and gets "
    "thanked for cleaning. ★★★★★ for the human, who sleeps on the couch "
    "edge so I get the warm middle. Would live here again."
)


def validate(text: str) -> str:
    """Check the review against the gate before anything is written."""
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError("review must be between 1 and 199 characters")
    return text


def main() -> None:
    text = validate(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
