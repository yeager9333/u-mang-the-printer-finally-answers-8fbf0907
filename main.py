#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line, in the office printer's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network.
"""

import os
import sys

ENTRY = "Error 0x04: human detected. Please remove the human and try printing again."


def validate_entry(entry) -> bytes:
    """Refuse anything that is not plain text within the gate's limits.

    Returns the entry as UTF-8 bytes. Raises ValueError on non-text,
    empty or whitespace-only input, or anything outside 1-240 characters.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be text, got %s" % type(entry).__name__)
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 240:
        raise ValueError("entry must be 1 to 240 characters, got %d" % len(entry))
    try:
        return entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8 text") from exc


def main() -> int:
    data = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    # Verify the copy: read it back and compare byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: entry.txt does not match the entry line", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
