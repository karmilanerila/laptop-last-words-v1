#!/usr/bin/env python3
"""Write the laptop's last line to the output directory.

The entry is one short, sarcastic line spoken by a laptop at 1% battery:
its fan is screaming, its screen is flickering, and its owner is still
searching the web to ask whether that might be a problem.
"""

import os


LINE = (
    "Fan screaming, screen flickering, 1% left, and you're "
    "Googling 'is this bad?' Incredible."
)


def output_path():
    """Return the entry file path inside MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_line(line):
    """Fail loudly rather than emit an entry the gate would reject."""
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def main():
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
