"""Management is blinking red: a router's excuse at ninety-nine percent."""

import os
import pathlib

EXCUSE = (
    "I hauled that file through three walls and past your microwave to 99%; "
    "the last 1% is management-only, and management is blinking red and on break."
)


def deliver() -> None:
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + chr(10), encoding="utf-8")


if __name__ == "__main__":
    deliver()
