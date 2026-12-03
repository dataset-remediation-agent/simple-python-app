"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    This implementation supports basic arithmetic expressions composed of
    numbers, whitespace and the operators +, -, * , / and parentheses.
    Any other characters are rejected to avoid evaluating arbitrary code.
    """
    allowed_chars = "0123456789+-*/(). "
    if not all(ch in allowed_chars for ch in expression):
        raise ValueError("invalid arithmetic expression")
    return eval(expression, {"__builtins__": {}}, {})
