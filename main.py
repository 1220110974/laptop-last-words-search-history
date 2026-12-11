#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Entry for the make.fun bounty of the same name. The program writes one
line, at most 120 characters, to /output/entry.txt: the last words of
a laptop dying at 1% battery.

Five candidate lines were drafted and scored against the judge's
published criteria (clearly a dying laptop, laugh on first read,
distinct laptop voice, short and sharp, fresh rather than a stock
charger or save-your-work line) before this one was picked. The others
mourned 47 tabs, applauded with the fan, blamed a 3 a.m. update, and
denied ever being slow. This one won because the twist is blunt and
instant: the laptop is not begging for a charger, it is taking the
user's search history to the grave and expecting thanks for it.

Run locally:

    python3 main.py

Writes the line to /output/entry.txt (or ./output/entry.txt when
/output is not writable), and prints its character count.
"""
import os
import sys

# The entry: one line, inside the 120-character gate, no blank line.
# Resigned, sarcastic laptop voice, no charger and no save-your-work
# stock line; the punchline lands on the last two words.
LINE = "I've seen your search history. I'm taking it with me. You're welcome."

MAX_CHARS = 120


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: empty, multiline, too long."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(out_dir: str, line: str) -> str:
    """Write the line to entry.txt under out_dir; return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = write_entry(out_dir, LINE)
    except OSError:
        # Local fallback: /output is not writable outside the sandbox.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        out_path = write_entry(local_dir, LINE)
    print(f"Wrote {len(LINE)} of {MAX_CHARS} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
