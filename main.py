#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason (round 2).

Writes a single fixed prediction text to /output/entry.txt.
Python standard library only; no network access; deterministic output.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

TEXT = (
    "Bitcoin closes at $44,000: a $9 billion realized loss flush on Dec 3-4 "
    "cleared the sellers, fear and greed sits at 8, and spot holds above "
    "$42,800 after the $40,702 liquidation wick while the $45,316 Dec 4 "
    "close caps the bounce. A close below $42,800 invalidates this call."
)


def main() -> int:
    old_umask = os.umask(0o022)
    try:
        os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    data = TEXT.encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
