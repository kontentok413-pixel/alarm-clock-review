"""Emit the one-line alarm clock review to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Joke design:
- Uses an authentic 2/5 product-review frame rather than a generic morning gag.
- Pairs real bedside hardware specifics (6:30 shriek, "low" dimmer setting,
  3:17 AM glow) with two stacked visual turns: "check-engine red" casts the
  display as an ominous warning light, and "through my eyelids" lands the
  punchline on sleeplessness caused by the clock itself.
- Pure ASCII, single line, strictly tightened inside the 95-135 character
  target window (hard-capped at 140).
"""

import os
from pathlib import Path

ENTRY = (
    '2/5: Reliable 6:30 shriek, though the "low" dimmer glows check-engine red '
    'so bright I read 3:17 AM through my eyelids.'
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError(f"Entry must be a single line, got: {line!r}")
    length = len(line)
    if not (1 <= length <= 140):
        raise ValueError(f"Entry length must be 1-140 chars, got {length}: {line!r}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
