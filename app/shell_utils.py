"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # wc treats a bare '-' as stdin even after '--'.
    filename = "./-" if filepath == "-" else filepath
    output = subprocess.check_output(["wc", "-l", "--", filename])
    return int(output.split(None, 1)[0])
