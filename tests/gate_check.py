"""Local practice checks for the UNDERSTUDY entry.

Mirrors the competition gate (RULES.txt): /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only whitespace. This project
adds its own stricter rules: ASCII only, exactly one line, no trailing
newline, and byte-identical output across runs (determinism).

Usage: python3 tests/gate_check.py
"""

import hashlib
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT = "/output/entry.txt"


def run_entry() -> bytes:
    subprocess.run([sys.executable, os.path.join(REPO, "main.py")],
                   check=True, cwd=REPO)
    with open(OUTPUT, "rb") as f:
        return f.read()


def main() -> int:
    failures = []

    first = run_entry()
    second = run_entry()
    if first != second:
        failures.append("output is not deterministic across runs")
    digest = hashlib.sha256(first).hexdigest()

    try:
        text = first.decode("utf-8")
    except UnicodeDecodeError:
        failures.append("output is not valid UTF-8")
        text = ""
    if text:
        if not all(ord(ch) < 128 for ch in text):
            failures.append("output is not ASCII")
        if "\n" in text or "\r" in text:
            failures.append("output is not a single line")
        if not (1 <= len(text) <= 140):
            failures.append(f"output is {len(text)} chars, must be 1-140")
        if text != text.strip():
            failures.append("output has leading/trailing whitespace")
        if not text.strip():
            failures.append("output is only whitespace")

    print(f"bytes: {len(first)}")
    print(f"chars: {len(text)}")
    print(f"sha256: {digest}")
    print(f"pitch: {text}")
    if failures:
        print("FAIL:")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("PASS: gate (1-140 chars, non-blank), ASCII, one line, "
          "deterministic, byte-identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
