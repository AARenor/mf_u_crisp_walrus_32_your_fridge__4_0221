#!/usr/bin/env python3
"""Write the fridge-light line for make.fun bounty u-crisp-walrus-32."""

import os
import sys
from pathlib import Path

TEXT = (
    "Half a jar of pickles, lid in his hand. He says he's checking the seal. "
    "The seal is fine. Breakfast blames Dad, who never once put a lid on anything."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    destination = Path(folder)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
