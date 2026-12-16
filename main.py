"""Write the 3 A.M. outage status line to the entry file."""

import os
from pathlib import Path

LINE = (
    "It's 3 A.M. and production is down, but we're already up arguing "
    "with the logs — your data is safe, so sleep; we've got the worrying."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"status line is {len(LINE)} characters, limit is 140")
    if not LINE.strip():
        raise ValueError("status line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("status line must stay on one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
