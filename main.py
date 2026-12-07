#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun
u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.

Writes one roast line (at most 180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: two runs write
identical bytes, and the file holds exactly the line, no trailing newline.
"""

import os
import sys

MAX_CHARS = 180

# The roast: a monorepo drowning in folders called "utils" that contain no
# utility at all, while its README still insists the project is
# "lightweight". Specific, true of a thousand real repos, and funny on the
# first read — the kind of line written at 2am after opening the repo.
LINE = (
    "Your monorepo has 47 folders named utils, zero actual utilities, "
    "and a README that still calls the project 'lightweight'."
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        return fail(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        return fail("line must be a single line with no leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in LINE):
        return fail("line must not contain control characters")
    if not any(ch.isalpha() for ch in LINE):
        return fail("line must contain at least one letter")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail(f"cannot create output directory {out_dir}: {exc}")
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        return fail(f"cannot write {dest}: {exc}")
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        return fail(f"cannot read back {dest}: {exc}")
    if written != LINE:
        return fail("output does not match the line")
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        return fail("output byte length does not match the line")
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
