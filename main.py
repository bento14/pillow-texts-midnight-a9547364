"""Your Pillow Texts You at Midnight — entry for make.fun.

Writes one short funny line, the midnight text from the pillow you
sleep on, to /output/entry.txt (falling back to ./output/entry.txt
when /output is not writable). No dependencies, no network.
Gate: UTF-8, 1-140 characters, ending with a period.
"""

import os
import sys

# Second editing pass (5-pass edit, see CANDIDATES.md): draft ran
# 179 chars, over the 140 gate, punchline buried. Cut -52%: premise
# first ("Memory foam was a mistake"), three concrete memories,
# funniest last ("4 a.m. karaoke"), period for snap.
LINE = (
    "Memory foam was a mistake: I remember the ex, the haircut, "
    "and your 4 a.m. karaoke."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
