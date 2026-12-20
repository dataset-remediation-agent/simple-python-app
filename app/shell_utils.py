"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # A bare '-' tells wc to read stdin, even after '--'.
    filename = "./-" if filepath == "-" else filepath
    output = subprocess.check_output(["wc", "-l", "--", filename], text=True)
    return int(output.split(maxsplit=1)[0])
