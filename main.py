#!/usr/bin/env python3
"""Write the elevator's one-line excuse to /output/entry.txt.

Deterministic and standard-library only. The entry is a single line
of English, first person, 1-160 characters, with no title and no
quotation marks around the whole line, as the gate requires.
"""

import os

# A specific machine with a specific grudge: Gary, the Close Door
# button, fourteen mashes a trip -- and the ding arrives late,
# as a verdict on how well all that mashing worked.
LINE = (
    "I stopped between 7 and 8 because Gary mashes my Close Door "
    "button 14 times a trip, so consider this my ding: we're sitting "
    "here admiring how well it works."
)


def validate(text):
    """Check every gate constraint before writing anything."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, outside 1..160")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("no quotation marks around the whole line")
    text.encode("utf-8")


def main():
    validate(LINE)
    for directory in ("/output", "./out"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {path} ({len(LINE)} chars)")
        return
    raise OSError("could not write entry.txt to /output or ./out")


if __name__ == "__main__":
    main()
