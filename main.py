#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line of sales copy to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The pitch: SPF 5000 is the one sunscreen
that lets a vampire enjoy a beach day and still come home in one piece
instead of a tasteful pile of ash — the single thing a vampire cannot
do becomes the reason to buy.

Stdlib only, deterministic. Self-checks the output on every run and
exits non-zero if any check fails.
"""

import os
import sys

# The entry line: one line, 1-199 chars, sells sunscreen to a vampire.
LINE = (
    "SPF 5000: the only sunscreen clinically proven to let a vampire "
    "enjoy a beach day without becoming a tasteful pile of ash."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write the line as UTF-8 with no trailing newline or whitespace.
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    # Self-check: round-trip byte-identical, valid UTF-8, 1-199 chars,
    # not only whitespace, exactly the line, no trailing whitespace.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != data:
        print("self-check failed: output is not byte-identical", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if invalid
    if not 1 <= len(text) <= 199:
        print(f"self-check failed: {len(text)} chars, need 1-199", file=sys.stderr)
        return 1
    if not text.strip():
        print("self-check failed: entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.rstrip() or "\n" in text or "\r" in text:
        print("self-check failed: trailing whitespace or line break", file=sys.stderr)
        return 1
    if text != LINE:
        print("self-check failed: output differs from the entry line", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
