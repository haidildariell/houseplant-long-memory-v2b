"""The Houseplant's Long Memory — one remembered line."""

import os

LINE = (
    "I dropped a leaf near your shoe as a gift, and I've watched it "
    "for nine days, and I've watched you step over it nine times."
)


def entry_text():
    """Return the final entry text, newline-terminated."""
    return LINE + "\n"


def write_entry(path):
    """Write the entry text to path, creating its directory first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text())


def main():
    write_entry(os.path.join("/output", "entry.txt"))


if __name__ == "__main__":
    main()
