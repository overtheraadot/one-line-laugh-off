#!/usr/bin/env python3
"""One-Line Laugh-Off entry (account A).

Writes a single funny line to /output/entry.txt.
Pure Python 3 standard library, no network, no reads outside the repo,
fully deterministic.
"""

import os

# The entry: one funny line about a household robot vacuum with a secret
# inner life. The punch lands on the very last word.
LINE = "My robot vacuum holds secret meetings with the dishwasher at night \u2014 apparently I'm the dirt."


def main():
    line = LINE
    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-200
    # characters, a single line, not only whitespace. If any check fails
    # the program exits loudly instead of writing a bad entry.
    assert isinstance(line, str)
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
