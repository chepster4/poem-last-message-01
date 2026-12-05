#!/usr/bin/env python3
"""Entry program for make.fun bounty:
"A Poem for the Last Message You Never Sent" (program/v1).

Writes one original English poem to /output/entry.txt.
Pure stdlib, deterministic, no network, no other files written.
"""

import os

POEM = """The cursor blinked at 2 a.m.
like a lighthouse on a black shore.
I typed your name twice, backspaced it once,
then wrote it again, slower,
as if spelling could soften it.

The backspace key grew warm under my thumb.
Each letter fell off the screen
like a light going out
in a house I no longer live in.

The message was small.
No poetry, no apology —
just eight plain words in lowercase,
the way you said my name
when the room was dark.

No tick turned blue.
No three dots ever answered.
The night stayed quiet
as a phone face-down on the table.

I never pressed send.
The phone kept the draft anyway,
a small grey ghost
in a folder I never open,
still waiting for a thumb
that will never come.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
