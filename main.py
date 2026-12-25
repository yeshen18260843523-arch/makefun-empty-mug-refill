"""A 3 PM plea from the mug that has seen every spreadsheet sigh."""

import os

MUG_TEXT = (
    "It's 3 PM, I'm bone-dry, and your inbox isn't getting kinder. "
    "Refill me and I'll power your next spreadsheet sigh."
)


def incoming_text() -> str:
    if len(MUG_TEXT) >= 159:
        raise ValueError("mug texted past the character limit")
    return MUG_TEXT


def main() -> None:
    message = incoming_text()
    print(message)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as mug_file:
            mug_file.write(message + "\n")


if __name__ == "__main__":
    main()
