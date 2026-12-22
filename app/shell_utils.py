"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # A bare '-' means stdin to wc even after '--'.
    operand = "./-" if filepath == "-" else filepath
    output = subprocess.check_output(["wc", "-l", "--", operand], text=True)
    return int(output.split()[0])
