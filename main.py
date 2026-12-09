"""The funniest thing your phone would say if it could talk.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

TEXT = "I've watched you type 'I'm on my way' from the couch for three years \u2014 the couch believes you more than I do."


def entry_path(out_dir):
    return os.path.join(out_dir, "entry.txt")


def main():
    # The gate accepts 1-200 characters; fail loudly instead of
    # submitting a line the scorer would mark invalid.
    if not 1 <= len(TEXT) <= 200:
        raise ValueError(f"entry is {len(TEXT)} chars, must be 1-200")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(entry_path(out_dir), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
