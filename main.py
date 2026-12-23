#!/usr/bin/env python3
"""Write one short elevator-excuse one-liner to entry.txt.

Pure standard library, deterministic: the same line on every run.
The elevator speaks in first person, names its petty grudge (the man
in the wet coat who presses both buttons), and lands the punchline
in the back half of the line.
"""

import os
from pathlib import Path

LINE = (
    "I am parked between 7 and 8 until the man in the wet coat who "
    "presses both buttons learns sighing is not a third button."
)


def validate(line: str) -> str:
    """Return the line if it passes the competition gate, else raise."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing white space")
    if any(ch in line for ch in "\n\r\t"):
        raise ValueError("line must be a single line with no tabs")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("line must not be wrapped in quotation marks")
    if not line.startswith("I "):
        raise ValueError("line must speak in the elevator's first person")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = validate(LINE)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
