"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line (<= 199 chars) to entry.txt in the
output directory the grader mounts.
"""

import os

ENTRY = "Restart required: you clicked 'Remind me later' 39 times \u2014 this is the 40th, and the button has been quietly deleting one tab per click since Tuesday."


def validate_entry(text):
    """Gate check: entry.txt must be 1-199 chars of non-blank UTF-8 text."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def resolve_output_dir():
    """Grader mounts MAKEFUN_OUTPUT_DIR; fall back to OUT_DIR, then output/."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "output"


def main():
    entry = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
