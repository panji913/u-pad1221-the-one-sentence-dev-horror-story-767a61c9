"""One-sentence developer horror story entry.

Writes a single sentence (<=200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
and prints the same text to stdout.
"""

import os

STORY = (
    "On Friday night I deployed to production, ran rm -rf in the wrong "
    "folder, and realised the only backup of the live database was inside "
    "the folder I had just deleted."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
