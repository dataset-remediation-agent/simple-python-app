"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    This helper only supports basic arithmetic expressions composed of digits,
    decimal points, whitespace and the operators +, -, * and /.
    """
    # Restrict the accepted characters to a tiny arithmetic grammar so we do
    # not end up evaluating arbitrary Python code from untrusted input.
    if not expression or any(c not in "0123456789.+-*/() " for c in expression):
        raise ValueError("invalid arithmetic expression")

    return eval(expression)
