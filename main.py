"""Write one mom-text one-liner to the judged output file."""

from pathlib import Path


LINE = (
    "IGNORE THE FOOT PHOTO, CHURCH GROUP!! IT WAS FOR MY DOCTOR. "
    "SUNDAY DINNER STILL ON. BRING PIE. LOVE, MOM (THIS IS MOM)"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
