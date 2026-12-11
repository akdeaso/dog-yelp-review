"""One-line entry: a dog's Yelp review of living with its owner."""

import os
from pathlib import Path

ENTRY = (
    "★★★★☆ He apologizes to the chair he bumps, yet when he steps on my "
    "paw I'm \"being dramatic\"; I stay because Sundays he warms my blanket "
    "in the dryer, then acts like it was already on."
)


def validate(entry: str) -> str:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    return entry


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
