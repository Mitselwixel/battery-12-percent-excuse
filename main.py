"""Write the one-line excuse for a phone dying at twelve percent."""

import os
from pathlib import Path

LINE = "At 12%, my phone started a 12-step program — step one was quitting me cold turkey."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
