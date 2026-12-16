#!/usr/bin/env python3
"""One-Liner Laughs entry: write a single joke to /output/entry.txt."""

from pathlib import Path

# Tightened after the first draft ran long: concrete price and timeframe
# up front, with the self-deprecating reversal saved for the final words.
JOKE = (
    "I bought a $12 planner to get organized, then found it three weeks "
    "later under the pile it was meant to prevent."
)


def write_entry() -> Path:
    if not 1 <= len(JOKE) <= 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(JOKE)}")

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Local fallback when /output is not writable.
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()
    print(JOKE)


if __name__ == "__main__":
    main()
