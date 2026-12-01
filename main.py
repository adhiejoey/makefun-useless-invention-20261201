"""Useless Invention pitch copier.

Reads the one-line pitch stored beside this script and copies it into
the output folder chosen by the MAKEFUN_OUTPUT_DIR environment value.

Rules enforced before copying:
  * the pitch must not be empty or only whitespace;
  * the pitch must fit on a single line;
  * the pitch must be at most 200 characters long.

Only the Python standard library is used here, so the script runs
unchanged on the grading server with ``python3 -P -s main.py``.
"""

import os
import shutil
import sys

MAX_ENTRY_LENGTH = 200
MIN_ENTRY_LENGTH = 1
SOURCE_NAME = "entry.txt"
DEST_NAME = "entry.txt"


def _script_folder():
    return os.path.dirname(os.path.abspath(__file__))


def _load_pitch(source_path):
    with open(source_path, "r", encoding="utf-8") as handle:
        return handle.read()


def validate_entry(text):
    """Check the pitch length and report why it fails, if it does."""
    stripped = text.strip()
    if len(stripped) < MIN_ENTRY_LENGTH:
        return "entry is empty: write at least one character"
    if "\n" in stripped or "\r" in stripped:
        return "entry must be a single line, not several lines"
    if len(stripped) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(stripped)} characters once trimmed, "
            f"over the {MAX_ENTRY_LENGTH} character limit"
        )
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, "
            f"over the {MAX_ENTRY_LENGTH} character limit"
        )
    return None


def _pick_output_folder():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if folder:
        return folder
    fallback = os.path.join(_script_folder(), "output")
    print(
        "MAKEFUN_OUTPUT_DIR is not set, "
        f"falling back to local folder: {fallback}",
        file=sys.stderr,
    )
    return fallback


def main():
    source_path = os.path.join(_script_folder(), SOURCE_NAME)
    if not os.path.isfile(source_path):
        print(f"missing source file: {source_path}", file=sys.stderr)
        return 1
    try:
        pitch = _load_pitch(source_path)
    except OSError as exc:
        print(f"could not read {source_path}: {exc}", file=sys.stderr)
        return 1
    problem = validate_entry(pitch)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    folder = _pick_output_folder()
    if folder is None:
        return 1
    try:
        os.makedirs(folder, exist_ok=True)
        shutil.copyfile(source_path, os.path.join(folder, DEST_NAME))
    except OSError as exc:
        print(f"could not write output: {exc}", file=sys.stderr)
        return 1
    print(f"copied {SOURCE_NAME} to {folder}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
