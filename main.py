"""Write a one-line defense of a weird food combination.

The program is deterministic: it always writes the same single line
to /output/entry.txt as UTF-8 text with no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "Kimchi on warm peanut butter toast is satay that moved to Seoul: "
    "crunchy fermented heat and acid slice through the creamy fat, "
    "so every bite stays bright and alive."
)


def check_entry(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")


def main() -> None:
    check_entry(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
