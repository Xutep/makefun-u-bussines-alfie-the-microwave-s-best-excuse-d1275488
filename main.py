#!/usr/bin/env python3
"""The Microwave's Best Excuse — a make.fun bounty entry.

A deterministic, stdlib-only program. It writes one line — the excuse a
microwave offers when it has stopped heating the food but keeps spinning —
to /output/entry.txt, where the house judge reads it.
"""

import os

EXCUSE = (
    "My magnetron called in sick, so I'm just spinning your plate "
    "and hoping you mistake the motion for actual cooking."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
