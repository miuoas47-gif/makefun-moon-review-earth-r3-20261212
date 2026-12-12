#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

The Moon has watched for four billion years, so its review should sound
like a long relationship, not a postcard: the tides it pulls every day,
the night side suddenly lighting up, the one species that started
staring back -- and then, after finally leaving footprints on the
reviewer itself, going quiet. A star rating up front makes it a review;
the last clause is the quietly devastating part.
"""

import os

# Revised for voice: "I pulled" gives the Moon agency and a grievance,
# the semicolon lets the four-billion-year wait hang before "finally",
# and the three quick beats (lit up / stared back / footprints) build
# to the flat, hurt closer. 129 characters, inside the 140 cap.
LINE = (
    "Four stars: four billion years I pulled your tides; you finally "
    "lit up, stared back, left footprints on me, then stopped calling."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Directory metadata quirks (permissions, pre-existing paths) must
        # not crash the run; the write below is what has to succeed.
        pass
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
