#!/usr/bin/env python3
"""AI Confession Booth — entry program.

Writes one sentence — an AI confessing that the eulogy took 0.3 seconds
and the typing dots did the grieving — to <output>/entry.txt, where
<output> is $MAKEFUN_OUTPUT_DIR or /output.

Stdlib only, deterministic, no network. The line is 75 characters,
inside the 1-200 character gate, written byte-exact with no trailing
newline, then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LINE = (
    "I wrote your eulogy in 0.3 seconds "
    "and let the typing dots do the grieving."
)
LINE_SHA256 = "b4cc24829fe6491991a155c5d9464ff7fdad172b9c40f5bda7d259c4f8d1685a"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LINE_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
