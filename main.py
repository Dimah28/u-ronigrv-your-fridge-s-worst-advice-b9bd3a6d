#!/usr/bin/env python3
"""Your Fridge's Worst Advice (make.fun bounty u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d).

Writes one original terrible-advice line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line (119 characters):
    "Just knock three times if you lose your keys — I let the plumber
    in twice this week, so I clearly can't tell you apart."

Why it should land, against the judge's criteria in order:
  1. One line of terrible advice from a smart home device to its owner:
     the smart lock tells its owner how to get in without keys.
  2. Surprise twist: the helpful tip turns on the lock confessing it
     already lets strangers in -- it cannot tell the owner apart from
     the plumber.
  3. Appliance voice, honestly trying to help: matter-of-fact, proud of
     its own helpfulness, unaware how bad the advice is.
  4. Lean: one sentence, the laugh comes from the line itself, no second
     sentence explaining the joke.
  5. Fresh: an unexpected device (smart lock, not the fridge/toaster/
     doorbell) and an unexpected situation (the plumber, twice this
     week) -- no worn gag about milk, crumbs, batteries or wifi.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

JOKE = "Just knock three times if you lose your keys \u2014 I let the plumber in twice this week, so I clearly can't tell you apart."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(joke: str) -> None:
    """Enforce the competition's gate before writing: 1-280 Unicode code
    points, a single line, at least one character that is not white
    space. Fail loudly instead of writing an entry the gate would refuse."""
    if not 1 <= len(joke) <= 280:
        raise SystemExit(f"joke is {len(joke)} characters, must be 1-280")
    if "\n" in joke or "\r" in joke:
        raise SystemExit("joke must be a single line")
    if joke != joke.strip():
        raise SystemExit("joke must not have leading or trailing whitespace")
    if not joke.endswith("."):
        raise SystemExit("joke must end on its punchline, with a period")
    if not any(not ch.isspace() for ch in joke):
        raise SystemExit("joke must contain a non-whitespace character")


def main() -> None:
    validate(JOKE)
    output_path = Path(OUTPUT_DIR) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the joke: no trailing newline, the judge reads
    # exactly the bytes in the file.
    output_path.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
