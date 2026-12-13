"""One number, one reason: Bitcoin next Friday.

Writes a single dated price call to /output/entry.txt.
The gate allows 1 to 160 characters; the line stays well inside it.
"""

import os

LINE = (
    "Bitcoin closes Friday, Dec 18 at $104,680, pinned just under the "
    "$105,000 strike cluster as quarterly options expire and dealers "
    "unwind their hedges."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
