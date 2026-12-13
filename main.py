"""The fridge light's testimony, written for a make.fun bounty."""

import os

ENTRY = (
    "'Just quality control,' you mumbled over cold lasagna at 3 a.m.; "
    "by breakfast you'll blame the cat and shut me in the dark, "
    "the only witness."
)


def main() -> None:
    # Bounty limit: the fridge light's whole testimony in 160 characters.
    assert len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
