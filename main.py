#!/usr/bin/env python3
"""Late Line, Big Laugh.

Writes a single short line — the funniest excuse for being late to work —
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "My calendar invited me to a meeting called 'Sleep In' and I didn't "
    "want to be rude to the organizer."
)


def main() -> None:
    # The gate: one line, 1-140 characters, never blank. Fail loudly here
    # rather than shipping an entry the judge never sees.
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
