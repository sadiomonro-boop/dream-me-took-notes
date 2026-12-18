"""Write one excuse line for the make.fun meeting-excuse bounty.

The program is deliberately deterministic: every run produces the
same single English sentence, with no network access and no input.
The sentence stays inside the gate (1-150 characters, one line) and
inside the form (one sentence, at most 20 words).
"""

import os

EXCUSE = (
    "Sorry, my 3am brain attended in a dream, took excellent "
    "notes, and refused to share them."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=EXCUSE):
    """Write the excuse to ``path`` as one line, no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    assert 1 <= len(EXCUSE) <= 150
    assert len(EXCUSE.split()) <= 20
    assert "\n" not in EXCUSE
    write_entry()


if __name__ == "__main__":
    main()
