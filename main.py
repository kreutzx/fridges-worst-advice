"""Entry for Your Fridge's Worst Advice.

One line of terrible advice from a smart fridge to its owner,
delivered as if the appliance honestly wants to help.
"""

import os

ENTRY_TEXT = "That yogurt bulged because it is alive now, and living food is the healthiest kind — eat all three cups before your 9 a.m. presentation, and if the smoke alarm complains while you cook, it is just jealous of the attention."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
