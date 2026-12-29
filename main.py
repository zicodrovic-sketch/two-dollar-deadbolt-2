"""make.fun bounty entry for two-dollar-deadbolt-2.

Writes a one-sentence excuse — the keys locked themselves in at 6:58 to
finish their shift undisturbed, and Felix unveiled my retirement plaque
so everyone would assume I'd died — to /output/entry.txt.
"""

import os

ENTRY = "My keys locked themselves inside at 6:58 to finish their shift undisturbed, so Felix unveiled my retirement plaque and let everyone assume I'd died."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()