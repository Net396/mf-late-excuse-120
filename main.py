"""Funniest one-line excuse for being late (120 chars)."""

import os

EXCUSE = (
    "My cat sat on my alarm, snoozed it with her whole body, "
    "and looked so proud I had to applaud before leaving."
)


def main() -> None:
    # Exactly one line, max 120 characters.
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
