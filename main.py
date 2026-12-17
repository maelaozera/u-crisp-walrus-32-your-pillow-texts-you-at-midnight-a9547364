"""Your Pillow Texts You at Midnight - one-line entry."""

import os

LINE = (
    "u up? bold of you to drool on me, flip me over, "
    "and still call the cold side a fresh start."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
