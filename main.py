"""A text message from an empty mug, sent at 3:01 PM sharp.

The mug opens with the time, complains about the coffee ring it
is left holding, and closes with an ultimatum about that email.
One line, under 160 characters, written out to /output/entry.txt.
"""

import os
from pathlib import Path

TIMESTAMP = "3:01 PM. "
COMPLAINT = "I'm empty except for a coffee ring judging your spreadsheet. "
ULTIMATUM = "Refill me, or we both watch you reread that email six times."
LINE = TIMESTAMP + COMPLAINT + ULTIMATUM

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 160


def check_text_message(text):
    """The mug gets one text, not a thread: single line, capped."""
    if not text.startswith("3:01 PM."):
        raise ValueError("the mug always timestamps its complaints")
    if "\n" in text or "\r" in text:
        raise ValueError("one text message, one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text runs {len(text)} chars, too long to send")
    if "Refill me" not in text:
        raise ValueError("the mug forgot to ask for coffee")
    return text


def main():
    message = check_text_message(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    OUTPUT_FILE.write_text(message + "\n", encoding="utf-8")
    # No read receipt is expected; coffee is the only reply wanted.
    print(f"mug texted {len(message)} characters of disappointment")


if __name__ == "__main__":
    main()
