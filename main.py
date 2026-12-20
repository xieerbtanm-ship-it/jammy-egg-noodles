#!/usr/bin/env python3
"""Write the one-line entry for One Packet, One Genius Upgrade."""

from pathlib import Path

ENTRY = (
    "Crack in a soft-boiled egg with a jammy, soy-marinated yolk that "
    "bleeds gold into the broth, and suddenly your sad packet is ramen "
    "worth slurping at midnight."
)


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} is outside 1-180 characters")


def main() -> None:
    validate(ENTRY)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        print(f"Wrote {len(ENTRY)} characters to {primary}")
    except OSError as exc:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        print(f"/output not writable ({exc}); wrote {len(ENTRY)} characters to {fallback}")


if __name__ == "__main__":
    main()
