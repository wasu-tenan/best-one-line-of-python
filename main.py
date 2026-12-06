"""Write the competition entry: one line of Python, to /output/entry.txt.

The entry itself is a single line of Python that sums the decimal digits
of 2**1000 (it prints 1366 when run). This program only writes that line
out, with no trailing newline.
"""

import argparse
import os

PARTS = ("print(", "sum(", "map(int, str(2 ** 1000))", "))")
ENTRY = "".join(PARTS).replace(" ", "")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
