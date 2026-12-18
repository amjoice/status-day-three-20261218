"""Write the one-line status update entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day three of a five-minute task: I've said 'almost done' so often "
    "it got a status page, which is now also down."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
