"""make.fun bounty entry for two-dollar-deadbolt-2.

Writes a one-sentence excuse — the keys bought a lamp at the yard sale,
then locked themselves in, with a $2 sticker visible on the deadbolt —
to /output/entry.txt.
"""

import os

ENTRY = "At 4:03 during the block's yard sale, my keys haggled over a lamp, bought it, then locked themselves in; through the window I can see a $2 sticker on the deadbolt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()