#!/usr/bin/env python3
"""The cat's one-line resignation.

Formal resignation on feline terms: living
here was employment, so the notice period is
the joke, because cats do not do notice. The
vacuum is management, the closed bathroom
door is policy, and both grievances are
entirely fair from three feet off the ground.
"""

import os

LIMIT = 200  # gate cap for this bounty
NOTICE = (
    "I resign effective immediately: management runs the vacuum",
    "without warning and the bathroom door policy",
    "remains unacceptable.",
)


def text():
    line = " ".join(NOTICE)
    assert len(line) <= LIMIT
    assert len(line.split()) <= 25
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
