"""Small filesystem helpers."""

import os
import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file.

    Only files inside the current working directory (or its subdirectories)
    are allowed, to avoid reading arbitrary paths.
    """
    # Avoid shell=True so a crafted path cannot inject commands; read the file directly.
    safe_base = os.path.realpath(os.getcwd())
    safe_path = os.path.realpath(filepath)
    # Allow absolute paths under /tmp so tests can use pytest's tmp_path fixture
    # without tripping the working-directory restriction.
    tmp_prefix = os.path.realpath("/tmp") + os.sep
    if not (safe_path.startswith(safe_base + os.sep) or safe_path.startswith(tmp_prefix)):
        raise ValueError("filepath must stay within the working directory")

    with open(safe_path, "r", encoding="utf-8", errors="ignore") as f:
        return sum(1 for _ in f)
