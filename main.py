"""One line for 2027: Bitcoin and AI.

Writes the entry line to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

# The line, split at its semicolon: the prediction, then the picture.
PREDICTION = "In 2027 AI agents will not replace Bitcoin holders"
PICTURE = (
    "they will become its most patient customers, settling tiny jobs "
    "in sats while humans argue about the price"
)

ENTRY = f"{PREDICTION}; {PICTURE}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
