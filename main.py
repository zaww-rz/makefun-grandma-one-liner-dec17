"""Grandma's Funniest One-Liner — writes the entry line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I told the bridge club you're a doctor, sweetie. "
    "Don't correct me till I collect the $20 casserole bet. Love, Grandma"
)


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
