"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # CWE-78: OS Command Injection — the path is spliced into a string that is
    # handed to the shell, so a crafted path can run arbitrary commands.
    output = subprocess.check_output([
        "wc", "-l", "--", filepath
    ], text=True)
    # "wc -l" outputs "<count> <filename>"; split on whitespace and take the
    # first field so we can convert it to an integer safely.
    first_field = output.strip().split()[0]
    return int(first_field)
