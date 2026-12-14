"""Emit the entry: a one-line late excuse; the alarm negotiated and won."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my alarm and I negotiated, and it won by offering "
    "nine more minutes and absolutely no consequences."
)


def main() -> None:
    """Write ENTRY, plus a trailing newline, to entry.txt."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
