"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # Even after --, wc treats a bare '-' as standard input.
    filename = "./-" if filepath == "-" else filepath
    output = subprocess.check_output(
        ["wc", "-l", "--", filename], shell=False, text=True
    )
    return int(output.split(maxsplit=1)[0])
