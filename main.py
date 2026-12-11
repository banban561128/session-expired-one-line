"""Write the competition entry line to /output/entry.txt."""

import os

ENTRY = "Your session expired at 2:47 AM \u2014 please log in again. Your unsaved work has already been adopted by a family that actually saves."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
