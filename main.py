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


def write_entry(path: str = OUTPUT_PATH) -> int:
    """Write the excuse to ``path`` and return the bytes written.

    The entry must stay exactly one line, so refuse to write if the
    excuse ever gains a newline.
    """
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        return handle.write(EXCUSE)


def main() -> None:
    written = write_entry()
    print(f"wrote {written} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
