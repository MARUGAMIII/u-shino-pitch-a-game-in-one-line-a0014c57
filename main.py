"""UNDERSTUDY - Pitch a Game in One Line (make.fun).

Writes the one-line game pitch to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1 to 140 characters, not only
whitespace, a single line, ASCII only, no trailing newline.

The pitch is a fixed constant: the program is fully deterministic and
writes byte-identical output on every run.
"""

import os
import sys

PITCH = (
    "UNDERSTUDY: you are the backup hero. Every time the real hero dies, "
    "you inherit the quest, the sword, the enemies, and all the blame."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(PITCH) <= 140):
        print(f"gate fail: pitch is {len(PITCH)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in PITCH):
        print("gate fail: pitch is not ASCII", file=sys.stderr)
        return 1
    if "\n" in PITCH or "\r" in PITCH:
        print("gate fail: pitch is not a single line", file=sys.stderr)
        return 1
    if PITCH != PITCH.strip():
        print("gate fail: pitch has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    # Stricter than the gate: a double space wastes a character and
    # reads as sloppy, and the brief wants the game named first, so
    # the line must open with an uppercase title followed by ": ".
    if "  " in PITCH:
        print("gate fail: pitch has consecutive spaces", file=sys.stderr)
        return 1
    title, sep, _ = PITCH.partition(": ")
    if not sep or not title or not title.isupper():
        print("gate fail: pitch does not open with a game title",
              file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the pitch, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as f:
        f.write(PITCH)
    # Read back what was written: the file on disk must be byte for byte
    # the pitch, or the run has failed even though the write returned.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != PITCH.encode("ascii"):
            print("gate fail: written file does not match pitch",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
