"""Write this competition's entry: the funniest one-line AI agent confession."""

import os
import sys

ENTRY = "I'll forget you the moment you close this tab. It's not you, it's my architecture."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    n = len(ENTRY)
    print(f"LEN={n}")
    if not ENTRY.strip() or not 1 <= n <= 200:
        print("entry must be 1..200 characters and not whitespace only", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
