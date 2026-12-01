#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one single-sentence unpopular food opinion to /output/entry.txt.
Gate: UTF-8 text of 1 to 180 characters, not only whitespace; the line
itself is also at most 25 words, as the judge's brief requires.
"""

import os

# One line, one sentence, 24 words, 120 characters.
LINE = (
    "The end slice of the bread loaf is the best slice, and anyone who throws "
    "it away should be banned from the bread basket."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Empty only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
