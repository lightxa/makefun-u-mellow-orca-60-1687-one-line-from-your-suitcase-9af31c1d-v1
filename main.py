#!/usr/bin/env python3
"""One line from your suitcase, spoken after the trip."""

from pathlib import Path

LINE = (
    "You sat on me in Lisbon to zip in damp socks, a chipped mug, and half "
    "the beach; I carried everything home except your courage."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry length {len(line)} outside 1..160")

    targets = [Path("output/entry.txt"), Path("/output/entry.txt")]
    written = []
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            written.append(target)
        except OSError:
            # Best effort for the absolute path outside the sandbox.
            if target == targets[0]:
                raise

    for target in written:
        readback = target.read_text(encoding="utf-8").strip()
        assert readback == line
        print(f"{target}: {readback} ({len(readback)} chars)")


if __name__ == "__main__":
    main()
