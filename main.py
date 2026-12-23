#!/usr/bin/env python3
"""Write the elevator's one-line excuse to the make.fun output file."""

import os
from pathlib import Path

LINE = (
    "I stopped between 7 and 8 because Mrs. Kim calls me the slow one. "
    "Ding. Now who's slow?"
)


def validate(line: str) -> None:
    """Check the sealed-scorer gate plus the one-clean-line task rules."""
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert not (line.startswith('"') and line.endswith('"')), (
        "entry must not be wrapped in quotation marks"
    )


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
