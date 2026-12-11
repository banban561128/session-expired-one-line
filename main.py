"""Entry for make.fun: "Your Session Has Expired: The One-Line Version That Hurts".

Rewrites the "your session has expired, please log in again" notice as one
line that is funny and painful. The chosen line keeps a concrete detail
(2:47 AM) and lands its punchline on the final words: the unsaved work has
already been adopted by a family that actually saves -- "saves" doing double
duty for saving files and for rescuing.

Running this module writes exactly that line to /output/entry.txt, after
checking it is a single line of 1-199 characters (the competition gate).
"""

import os

ENTRY = "Your session expired at 2:47 AM \u2014 please log in again. Your unsaved work has already been adopted by a family that actually saves."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 199


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate: 1-199 chars, one line."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
