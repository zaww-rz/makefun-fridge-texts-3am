"""Write the one-line entry for The Fridge Texts at 3AM."""

import os

ENTRY = "u up? you have 14 sauces, no actual food, and somehow this is still my fault"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
