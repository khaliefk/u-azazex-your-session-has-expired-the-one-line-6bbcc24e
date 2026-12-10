#!/usr/bin/env python3
"""Write the one-line entry for the make.fun session-expired bounty.

Deterministic, standard library only. Writes /output/entry.txt and falls
back to ./entry.txt when /output cannot be created or written.
"""

import os

ENTRY = (
    "Session expired, log in again. The application you skipped lunch "
    "to finish closes in four minutes and now demands a cover letter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1..199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only white space"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)

    print(f"wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
