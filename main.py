#!/usr/bin/env python3
"""One Line, One Excuse: write a single funny excuse sentence to entry.txt."""

import os

TEXT = (
    "We're delaying launch again because our lead designer insists the "
    "dragon's 400-page tax audit subplot must be playable, auditable, "
    "and somehow fun."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
