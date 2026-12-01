"""The Useless Invention Pitch Tank entry runner.

Reads entry.txt from the repository root, validates the house gate
(UTF-8 text, 1 to 200 characters, not only whitespace), and writes it
byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13 standard library only.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 200


def validate_entry(text: str) -> str | None:
    """Return a specific error message if text fails the house gate."""
    if not text:
        return "entry is empty"
    if len(text) > MAX_ENTRY_LENGTH:
        return f"entry is {len(text)} characters, over the {MAX_ENTRY_LENGTH} limit"
    if not text.strip():
        return "entry is only whitespace"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("error: entry.txt not found beside main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
