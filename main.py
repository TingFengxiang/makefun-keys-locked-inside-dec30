"""Publish the keys' one-sentence excuse."""

import sys
from pathlib import Path


ENTRY_PATH = Path("/output") / "entry.txt"

line = "We didn't lock ourselves in, we just finally took the spare-key speech you give every Sunday and hid in the coat pocket you never check until the rain starts."


def format_entry(sentence: str) -> str:
    """Include the final line feed shared by both outputs."""
    return sentence + "\n"


def write_entry(destination: Path, text: str) -> None:
    """Create the parent directory and replace any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))


def main() -> None:
    """Save the entry before printing it."""
    entry = format_entry(line)
    write_entry(ENTRY_PATH, entry)
    sys.stdout.write(entry)


if __name__ == "__main__":
    main()
