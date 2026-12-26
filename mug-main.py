"""A tiny 3pm dispatch from a hollow ceramic accomplice.

The mug is not being dramatic. It is being observant: the kettle has
wandered off socially, the calendar has tightened, and caffeine is
the only negotiation still available before 4pm.
"""

from pathlib import Path

THREE_OH_THREE_TRANSMISSION = (
    "3:03pm. I'm empty, the kettle's flirting with the teapot, "
    "and your 4pm meeting just moved up. "
    "Refill me before we both make bad decisions."
)

REFILL_CHAR_CEILING = 159
OUTPUT_DESTINATION = Path("/output/entry.txt")


def interrogate_the_text_message(candidate: str) -> str:
    """Make sure the mug speaks in exactly one breath, under the cap."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("The mug gets one line, not a paragraph.")
    if len(candidate) >= REFILL_CHAR_CEILING:
        raise ValueError(
            f"Too chatty for a refill plea: {len(candidate)} characters."
        )
    if not candidate.strip():
        raise ValueError("An empty mug should not send an empty text.")
    if not candidate.startswith("3:03pm"):
        raise ValueError("The timestamp must open the message at 3:03pm.")
    if "Refill" not in candidate:
        raise ValueError("Without the word Refill, this is just gossip.")
    if "kettle" not in candidate or "4pm meeting" not in candidate:
        raise ValueError("Both the kettle subplot and the 4pm meeting must stay.")
    return candidate


def deliver_the_plea() -> None:
    verified = interrogate_the_text_message(THREE_OH_THREE_TRANSMISSION)
    print(verified)
    if OUTPUT_DESTINATION.parent.is_dir():
        OUTPUT_DESTINATION.write_text(verified + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver_the_plea()
