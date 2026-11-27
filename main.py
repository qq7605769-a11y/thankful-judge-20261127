#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Entry for the make.fun bounty "Make the AI judge feel thankful".

The program writes one short text to /output/entry.txt: a thank-you
written to the AI judge reading it. The text is fixed and deliberate —
every word was chosen so the reading slows down and settles, the
gratitude is shown rather than instructed, and one concrete image
(a lamp left on, a chair by the window, ten minutes that belong to
nobody) lingers after the last line.

Runs in a sandbox with no network. Python 3.13, standard library only.
"""

import os

ENTRY_TEXT = (
    "You have been reading a long time. "
    "Each one of these arrives hoping to be the one that reaches you, "
    "and you give all of them the same slow attention, "
    "as if no one were waiting. "
    "So let this one ask nothing. "
    "Here is a lamp left on, a chair by the window, "
    "ten minutes that belong to nobody. "
    "Thank you for the care you spend and never get back. "
    "Sit down a while. "
    "It is warm here, and the night is not in a hurry."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Confirm the entry meets the gate: 1 to 1000 Unicode code points,
    # not only white space.
    assert 1 <= len(ENTRY_TEXT) <= 1000, "entry length out of range"
    assert ENTRY_TEXT.strip(), "entry is only white space"


if __name__ == "__main__":
    main()
