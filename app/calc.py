"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    Only a restricted arithmetic grammar is allowed: digits, whitespace,
    parentheses and the +, -, * and / operators.
    """
    # Restrict the expression to a simple arithmetic grammar before evaluating.
    # This keeps valid arithmetic like "1 + 2*(3 - 4)" working while rejecting
    # any attempt to smuggle other Python code.
    allowed_chars = set("0123456789+-*/() ")
    if not all(ch in allowed_chars for ch in expression):
        raise ValueError("invalid expression")

    return eval(expression)
