
import ast
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def calculate(expression: str):
    try:
        if len(expression) > 100:
            raise ValueError("Expression too long")

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value
                raise ValueError("Only numbers are allowed")

            if isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")

                return operation(
                    evaluate(node.left),
                    evaluate(node.right)
                )

            if isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")

                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression")

        result = evaluate(tree.body)

        if isinstance(result, (int, float)):
            if abs(result) > 1e100:
                raise ValueError("Result too large")

        return str(result)

    except (ValueError, TypeError, SyntaxError,
            ZeroDivisionError, OverflowError) as e:
        return f"Calculation error: {e}"
