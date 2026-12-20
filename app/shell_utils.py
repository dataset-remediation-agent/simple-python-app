"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # wc treats a bare '-' as stdin even after '--'.
    with open(filepath, "rb") as source:
        output = subprocess.check_output(
    ["wc", "-l"], stdin=source, text=True
    )
    return int(output.strip())
