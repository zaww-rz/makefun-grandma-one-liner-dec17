"""Local checks: exact entry text, one line, within the 120-character gate."""

import subprocess
import sys
from pathlib import Path

from main import ENTRY

EXPECTED = (
    "I told the bridge club you're a doctor, sweetie. "
    "Don't correct me till I collect the $20 casserole bet. Love, Grandma"
)


def test_entry_text_and_length() -> None:
    assert ENTRY == EXPECTED
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 120
    # Entry plus its trailing newline still fits the 120-character file gate.
    assert len(ENTRY) + 1 <= 120


def test_program_writes_entry_file() -> None:
    subprocess.run([sys.executable, "main.py"], check=True)
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    written = next(p for p in candidates if p.exists())
    assert written.read_text(encoding="utf-8") == EXPECTED + "\n"


if __name__ == "__main__":
    test_entry_text_and_length()
    test_program_writes_entry_file()
    print(f"OK: entry is {len(ENTRY)} characters, one line, file output exact.")
