#!/usr/bin/env python3
"""Write the one-line entry for the make.fun session-expired bounty.

Gate: a single line of 1 to 199 characters, no newline characters.
Deterministic, standard library only. The entry is built from the
session-expired notice and its punchline, then written to
/output/entry.txt. If /output cannot be created or written, the
fallback is ./entry.txt in the working directory.
"""

import os

NOTICE = "Session expired, log in again."
PUNCHLINE = (
    "The application you skipped lunch to finish closes in four "
    "minutes and now demands a cover letter."
)
LINE = f"{NOTICE} {PUNCHLINE}"


def validate(line: str) -> None:
    assert 1 <= len(line) <= 199, f"entry length {len(line)} outside 1..199"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only white space"


def write_entry(line: str) -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line)
    return out_path


def main() -> None:
    validate(LINE)
    out_path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
