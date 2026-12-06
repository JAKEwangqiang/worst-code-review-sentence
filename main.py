"""The Worst Sentence in a Code Review.

One line: the single worst sentence someone could hear in a code review,
said as the line itself with no setup or explanation.
"""

import os


def line():
    """Return the worst code review sentence."""
    return (
        "LGTM. I read the file names, skimmed the diff, and trusted "
        "the tests you wrote yourself."
    )


def gate_cap():
    """Return the gate cap for this competition: 280 characters."""
    return 280


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def fits_gate():
    """Return True when the entry is within the gate cap."""
    return 1 <= entry_length() <= gate_cap()


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
