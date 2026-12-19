"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "ExcusePro writes boss-ready excuses in 10 seconds—pick, copy, send: "
    "'My houseplant staged an intervention; leaving felt rude.' "
    "Download free!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
