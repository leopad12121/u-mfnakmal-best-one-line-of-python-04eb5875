#!/usr/bin/env python3
"""Best One Line of Python.

Writes one line of Python to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): a safe nested-dict lookup in a single expression.

Stdlib only, deterministic, no network. The line is 116 characters in
its revised form, well inside the 500-character limit.

The line (v2, revised): import functools; print(functools.reduce(lambda d,
k: (d or {}).get(k), ['db', 'host'], {'db': {'host': 'prod-1'}}))
Revision: v1 used plain functools.reduce(dict.get, ...) which crashes with
TypeError when a missing key is followed by another key; v2's lambda
(d or {}).get(k) returns None cleanly for any missing key, and the data
is a realistic config lookup instead of toy keys.
"""

import os

ENTRY = (
    "import functools; print(functools.reduce(lambda d, k: "
    "(d or {}).get(k), ['db', 'host'], {'db': {'host': 'prod-1'}}))"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
