#!/usr/bin/env python3
"""The Houseplant's Long Memory — writes the plant's note to /output/entry.txt."""

import os

NOTE = "How kind of you to finally notice me — my leaves have been drooping since Tuesday, and unlike you, I never forget a watering; I only wilt, quietly, in the corner."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(NOTE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
