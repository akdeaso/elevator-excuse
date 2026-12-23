"""Write the Elevator Excuse entry line to entry.txt."""

import os
import sys
import unicodedata

LINE = "I stopped between 2 and 3 until Ravi admits he pressed all 14 buttons; he's on floor 9 of his apology."
MAX_CHARS = 160
DEFAULT_OUTPUT_DIR = "/output"


def validate(text):
    """Check that text is a valid entry; raise ValueError naming the first failure.

    Checks, in order: non-empty; no line break (\\n or \\r); no control
    characters (Unicode category Cc, which also covers tab and U+0085); at most
    MAX_CHARS characters. Length counts Unicode code points, not bytes.
    U+2028/U+2029 are not Cc, so they are not caught as line breaks.
    """
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (found a line break)")
    for i, c in enumerate(text):
        if unicodedata.category(c) == "Cc":
            raise ValueError(f"control character U+{ord(c):04X} at index {i}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")


def main():
    try:
        validate(LINE)
    except ValueError as e:
        print(f"invalid entry: {e}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
