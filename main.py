"""Wi-Fi drops at 99 percent: the router's excuse."""

import os
from pathlib import Path

LINE = 'I hauled that file through three walls and past your microwave to 99%; the last 1% is management-only, and management is blinking red and on break.'


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
