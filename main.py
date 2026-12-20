#!/usr/bin/env python3
"""One-line alarm-clock entry.

Angle: after the fifth snooze, the clock deadpans a relayed message from
the owner's already-up future self, whose running shower and laid-out
towel are quietly judging the version still in bed.
"""

from pathlib import Path

ENTRY = (
    "Snooze five. I'm relaying this from already-up future you: "
    "shower's running, towel's out, and both are judging bed-you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, f"entry must be 1-139 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    targets = [Path("/output/entry.txt"), Path(__file__).resolve().with_name("entry.txt")]
    last_error: OSError | None = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError as exc:  # fall back to beside main.py
            last_error = exc
    raise last_error  # type: ignore[misc]


if __name__ == "__main__":
    main()
