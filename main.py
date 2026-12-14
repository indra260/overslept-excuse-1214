#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — make.fun one-liner entry.

Writes one fixed excuse line to /output/entry.txt (or $OUTPUT).
Deterministic: identical bytes on every run.
"""

import os

ENTRY = (
    "I set 14 alarms, and by 7:04 they'd formed a support group "
    "and voted I needed the rest more than the job."
)


def main() -> None:
    text = ENTRY
    # Competition gate: UTF-8 text, 1-120 characters, not only whitespace.
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1..120"
    assert text.strip(), "entry is only whitespace"
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text

    # The grader reads /output/entry.txt; OUTPUT lets local checks
    # redirect the same bytes to a scratch path without touching /output.
    out_path = os.environ.get("OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
