"""Write the houseplant's complaint text to /output/entry.txt."""

import os

LINE = (
    "Day seven without water. I told the cactus your secrets; "
    "he is thriving, and frankly, so is the gossip."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
