"""Bitcoin price call, 6 Dec 2026: one number, one sharp reason.

Spot checked this morning: ~$43,300 on Binance after a brutal week
(-27% in seven days, low near $42,800 on 5 Dec). The call below leans
on the bounce off that low rather than on the downtrend itself.
"""

import os
from pathlib import Path

CALL = (
    "$44,800 — after a -27% seven-day washout to $42,800, buyers defend "
    "the level and a dead-cat bounce toward the $45,000 Dec 5 close is "
    "the sharpest read."
)


def write_call() -> Path:
    """Persist the single-line price call to entry.txt."""
    if not 1 <= len(CALL) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(CALL)}")
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(CALL + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    path = write_call()
    print(CALL)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
