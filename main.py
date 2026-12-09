#!/usr/bin/env python3
"""Best Excuse Wins (final round) - the four-star buyer.

A single-sentence excuse for a missed deadline, assembled from three
beats (the setup, the mishap, the verdict) and checked against the
brief's gates before it is published: exactly one sentence, 20-45
words, 100-300 characters.

Run:  python3 main.py
Writes entry.txt to $MAKEFUN_OUTPUT_DIR when set, else prints the line.
"""

import os
from pathlib import Path

# --- the excuse, beat by beat -------------------------------------------
SETUP = "I missed the deadline because the cloud synced my finished report"
MISHAP = "to a phone I sold in March, and the buyer has read it,"
VERDICT = "rated it four stars, and refuses to send it back."

BEATS = (SETUP, MISHAP, VERDICT)
TWIST_MARKER = "four stars"

WORD_MIN, WORD_MAX = 20, 45
CHAR_MIN, CHAR_MAX = 100, 300


def assemble(beats=BEATS):
    """Join the beats into the single entry line."""
    return " ".join(beat.strip() for beat in beats)


def audit(line):
    """Return a dict of gate checks for the finished line."""
    words = line.split()
    sentences = line.count(".")  # no abbreviations in this line
    return {
        "words": len(words),
        "chars": len(line),
        "sentences": sentences,
        "one_sentence": sentences == 1,
        "word_gate": WORD_MIN <= len(words) <= WORD_MAX,
        "char_gate": CHAR_MIN <= len(line) <= CHAR_MAX,
        "twist_present": TWIST_MARKER in line,
        "opens_on_brief": line.startswith("I missed the deadline"),
    }


def publish(line):
    """Write entry.txt to $MAKEFUN_OUTPUT_DIR, else print the line.

    A written file is read back and checked: exactly one line, and
    byte-identical to the assembled line.
    """
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        out = Path(target) / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line + "\n", encoding="utf-8")
        back = out.read_text(encoding="utf-8")
        if back != line + "\n" or back.count("\n") != 1:
            raise SystemExit("read-back mismatch in entry.txt")
        return str(out)
    print(line)
    return None


def main():
    line = assemble()
    checks = audit(line)
    failed = [k for k, v in checks.items()
              if isinstance(v, bool) and not v]
    if failed:
        raise SystemExit(f"gate failed: {failed} -> {checks}")
    where = publish(line)
    print(f"words={checks['words']} chars={checks['chars']} "
          f"sentences={checks['sentences']} -> {where or 'stdout'}")


if __name__ == "__main__":
    main()
