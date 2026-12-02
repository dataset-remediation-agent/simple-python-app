"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    The expression is limited to basic arithmetic made of numbers, whitespace,
    parentheses, and the operators +, -, *, /.
    """
    # Restrict the input to a simple arithmetic grammar before using eval so
    # that attackers cannot run arbitrary Python code.
    import re

    if not re.fullmatch(r"[0-9+\-*/(). ]+", expression):
        raise ValueError("invalid arithmetic expression")

    return eval(expression)
