"""Write the one-line late-to-work excuse for the make.fun bounty."""

import os

EXCUSE = (
    "Sorry I'm late: I arrived early, found the standup empty, "
    "assumed I'd been promoted out of it, and celebrated in the pantry."
)
OUTPUT_PATH = "/output/entry.txt"


def check_excuse(text):
    """Guard the gate: UTF-8, 1-140 characters, one non-blank line."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("excuse must be 1 to 140 non-blank characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")


def main():
    check_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
