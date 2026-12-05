#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back to
your past self moments before the one trade you would undo.
"""

ENTRY = (
    "Past me, don't buy GME at $483 because Reddit said it's going to "
    "$1,000 \u2014 in a week it's $63 and the only thing squeezed is your account."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280
    # characters, not only whitespace, on a single line.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
