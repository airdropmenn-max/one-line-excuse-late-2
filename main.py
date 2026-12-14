"""One-line excuse entry: writes a single line to entry.txt."""

import os
from pathlib import Path

LINE = "I ran, caught the train, then rode two stops past work because I was too sweaty to stand up."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
