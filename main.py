"""Emit the router's excuse for the make.fun one-line contest."""

import os
from pathlib import Path

EXCUSE = (
    "I dropped you at 99%: your file saw Downloads, met "
    "final_FINAL(7).pdf, and requested witness protection."
)


def check(text: str) -> None:
    if not 1 <= len(text) <= 180:
        raise SystemExit("excuse must hold between 1 and 180 characters")
    if text.strip() != text or any(mark in text for mark in "\n\r\t"):
        raise SystemExit("excuse must sit on one clean line")
    if "http" in text or "@" in text:
        raise SystemExit("excuse must carry no link or handle")


def main() -> None:
    check(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
