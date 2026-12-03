"""Planet Earth v2.0 patch note entry.

Writes one changelog-style line to /output/entry.txt.
"""
import os

PATCH_NOTE = "Known issue: global warming patch still pending user consensus since 1992."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PATCH_NOTE)


if __name__ == "__main__":
    main()
