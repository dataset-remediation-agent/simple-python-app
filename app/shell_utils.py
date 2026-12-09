"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # Count lines using wc without a shell so the filepath is never parsed as a command.
    # Prepend '--' so paths starting with '-' are not treated as options.
    output = subprocess.check_output(
        ["wc", "-l", "--", filepath],
        text=True,
    )
    return int(output.strip())
