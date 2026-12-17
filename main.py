"""The houseplant keeps receipts, and gossip."""

from pathlib import Path

MAX_LENGTH = 280
ENTRY_FILE = Path("/output/entry.txt")
LINE = "Day seven without water. I told the cactus your secrets; he is thriving, and frankly, so is the gossip."


def verify(sentence: str) -> str:
    assert sentence.endswith("."), "should end with a period"
    assert "\n" not in sentence and len(sentence) <= MAX_LENGTH, "must be one line within limit"
    return sentence


def main() -> None:
    verified = verify(LINE)
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(verified + "\n", encoding="utf-8")
    print(verified)


if __name__ == "__main__":
    main()
