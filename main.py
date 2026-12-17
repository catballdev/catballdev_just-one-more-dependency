"""Entry point for the make.fun 'Just One More Dependency' submission.

Reads the single-line entry from ``line.txt`` alongside this script and writes
an identical, world-readable ``entry.txt`` into the target output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, creating it if missing."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the resolved output directory."""
    # Resolve relative to __file__ so running from another working directory still works.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()

    # Preserve exact bytes (no newline translation) and mark world-readable (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
