"""A tiny arithmetic expression evaluator."""

import ast


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result.

    This implementation parses the expression into an AST and only evaluates
    simple arithmetic made of numbers, parentheses and +, -, * and /.
    """

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        # Python 3.8+: all constants, including numbers
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("unsupported constant in expression")
        # For compatibility with older Python versions
        if hasattr(ast, "Num") and isinstance(node, getattr(ast, "Num")):
            return node.n
        if isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
            raise ValueError("unsupported operator in expression")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            operand = _eval(node.operand)
            return operand if isinstance(node.op, ast.UAdd) else -operand
        raise ValueError("unsupported expression")

    tree = ast.parse(expression, mode="eval")
    return _eval(tree)
