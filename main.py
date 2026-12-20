"""Entry for the mom-just-learned-to-text contest.

The joke: Mom thinks she is sending a private note to one kid,
but she has accidentally texted the family group chat, and the
person being talked about answers her directly.
"""

import os

LINE = "Don't tell Danny his meatloaf needed salt, just bring hot sauce Sunday. Wait - why did Danny reply 'thanks, Mom'??"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the entry line to the harness output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
