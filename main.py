"""The Printer Finally Answers — entry program.

Reads the entry line from entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, verifying size and sha256 afterwards.
Standard library only; no network, no subprocess, no eval.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "I counted. You have thumped me 214 times this year and not once said please. The paper jam is not an accident. It is a boundary."


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 240:
        print(f"entry out of gate: {len(text)} chars (need 1-240)", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        print("output mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {len(written)} chars to {target} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
