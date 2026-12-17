"""A tiny arithmetic expression evaluator."""

import ast
import operator

def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result."""
    binary_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
    }
    unary_ops = {ast.UAdd: operator.pos, ast.USub: operator.neg}
    
    def calculate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float, complex):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in binary_ops:
            return binary_ops[type(node.op)](calculate(node.left), calculate(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in unary_ops:
            return unary_ops[type(node.op)](calculate(node.operand))
        raise SyntaxError("Only numeric literals and arithmetic operators are supported")
    
    return calculate(ast.parse(expression.strip(" \t"), mode="eval").body)
