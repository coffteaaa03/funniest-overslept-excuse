"""Write the oversleeping excuse entry (105 characters, gate is 1-120)."""

import os

ENTRY = "My weighted blanket pinned me like a panini at 7:05; my sister missed her 7:40 train waiting for my keys."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
