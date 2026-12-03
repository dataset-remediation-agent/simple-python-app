"""A tiny arithmetic expression evaluator."""

import re

def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result."""
    # CWE-94: Code Injection — eval() runs any Python the caller supplies,
    # not just arithmetic.
    if not re.fullmatch(r"[0-9+\-*/(). ]*", expression):
        raise ValueError("invalid expression")
    return eval(expression)
