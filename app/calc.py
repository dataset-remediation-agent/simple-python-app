"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    This implementation supports basic arithmetic expressions composed of
    numbers, whitespace and the operators +, -, * , / and parentheses.
    Any other characters are rejected to avoid evaluating arbitrary code.
    """
    allowed_chars = "0123456789+-*/(). "
    if not isinstance(expression, str):
        raise TypeError("expression must be a string")
    if not all(ch in allowed_chars for ch in expression):
        raise ValueError("invalid arithmetic expression")

    # Evaluate the sanitized expression in an empty global/locals scope so that
    # even if a crafted payload slipped past the character filter, it would not
    # be able to access builtins or application globals.
    compiled = compile(expression, "<expression>", "eval")
    return eval(compiled, {"__builtins__": {}}, {})
