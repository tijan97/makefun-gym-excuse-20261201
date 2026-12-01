"""The Funniest Gym Excuse — make.fun entry.

Writes a single line of text, the funniest excuse for skipping the gym
today, to <output_dir>/entry.txt. Standard library only; deterministic.
"""

import os

ENTRY = (
    "I can't go to the gym today \u2014 I already did leg day hauling "
    "every grocery bag inside in one trip, and my knees just filed "
    "for retirement."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
