"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    This evaluator supports basic arithmetic expressions containing digits,
    whitespace and the operators +, -, *, / and parentheses. Any other
    characters are rejected to avoid executing arbitrary code.
    """
    # Allow only digits, operators, parentheses and whitespace.
    allowed_chars = set("0123456789+-*/() ")
    if not expression or any(ch not in allowed_chars for ch in expression):
        raise ValueError("invalid arithmetic expression")

    # Safely evaluate the expression using Python's eval with a restricted
    # global/locals environment, after character validation above.
    return eval(expression, {"__builtins__": {}}, {})
