"""A neglected houseplant leaves a note with a long memory.

Writes the entry text to /output/entry.txt for the make.fun grader.
Gate limit: 200 characters. Passive-aggressive and specific: a
day count, named dust, a spider friend, and a will that leaves
everything to the fern.
"""

import os

LINE = "Day 19 without water: I've named the dust, befriended a spider, and started drafting my will — the fern gets everything, you get the pot."
MAX_CHARS = 200

# Craft notes: the day count proves the plant kept receipts;
# naming the dust and befriending a spider show how long the
# neglect lasted, and the will turns it passive-aggressive.
CRAFT_NOTES = (
    "long memory shown through a day count",
    "small companions make the loneliness vivid",
    "the fern inherits, the owner gets the pot",
)


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    assert "without water" in LINE, "note must be about being neglected"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
