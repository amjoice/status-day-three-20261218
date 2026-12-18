"""Compose, validate, and emit the day-three status update.

The joke is assembled from its three beats — the elapsed time, the
repeated promise, and the status page that shares the task's fate —
then checked against the bounty limits before it is written out.
"""

import pathlib
from os import environ

MIN_CHARS = 1
MAX_CHARS = 160

BEATS = (
    "Day three of a five-minute task:",
    "I've said 'almost done' so often it got a status page,",
    "which is now also down.",
)


def compose_line(beats: tuple[str, ...] = BEATS) -> str:
    """Join the beats into a single line and enforce the length cap."""
    line = " ".join(beat.strip() for beat in beats)
    if "\n" in line or not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"status line out of bounds: {len(line)} chars")
    return line


def write_entry(line: str) -> pathlib.Path:
    """Write the validated line (plus trailing newline) to entry.txt."""
    output_dir = pathlib.Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> int:
    write_entry(compose_line())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
