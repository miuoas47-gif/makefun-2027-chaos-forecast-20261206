#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast.

Writes a single line (at most 140 characters) to entry.txt in the output
directory, forecasting how chaotic the 2027 economic crisis will be.

The forecast is a fixed, hand-written sentence: a concrete scene (a
neighbour at an empty supermarket shelf in March 2027), a number ($14 for
a dozen eggs), and something a person would say out loud when it happens.

Deterministic by design: no clock, no randomness, no network, no input.
Run with no arguments; exits 0.
"""

import os
import sys

FORECAST = (
    "In March 2027, eggs hit $14 a dozen, and my neighbour stares at the "
    "empty shelf and says, 'I used to moan about six bucks.'"
)
# The forecast line is fixed text: 123 characters, inside the 140 cap.
MAX_CHARS = 140


def main() -> int:
    if len(FORECAST) > MAX_CHARS:
        raise SystemExit(f"forecast exceeds {MAX_CHARS} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
