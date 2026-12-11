#!/usr/bin/env python3
"""BTC Tomorrow R2: sharpest one-line BTC/USD close call for Saturday 2026-12-12.

Writes a single sentence (<=160 chars) naming the exact Saturday close and
the single catalyst behind it, to $ENTRY_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, no secrets.
"""
import os

ENTRY = (
    "Bitcoin closes Saturday at $45,800 as the Fed's rate hike forces "
    "another wave of long liquidations below $47,000."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
