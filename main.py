"""Honest restart popup entry: one line, written to /output/entry.txt."""
from pathlib import Path

# One line, 138 chars; the bounty caps entries at 199 characters and wants
# a brutally honest 'Restart Required to Install Updates' popup.
ENTRY = "Restart required to fix a security flaw; the flaw is that you keep clicking 'Remind me tomorrow' like it is a snooze button with a salary."

def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
