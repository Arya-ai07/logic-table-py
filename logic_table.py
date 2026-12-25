"""Print a truth table for a Boolean circuit."""
import argparse
import ast
import itertools
import operator

GATES = {ast.BitAnd: operator.and_, ast.BitOr: operator.or_, ast.BitXor: operator.xor}


def evaluate(node, inputs):
    """Interpret only named inputs and supported logic gates."""
    if isinstance(node, ast.Name):
        return inputs[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
        return not evaluate(node.operand, inputs)
    if isinstance(node, ast.BinOp) and type(node.op) in GATES:
        gate = GATES[type(node.op)]
        return gate(evaluate(node.left, inputs), evaluate(node.right, inputs))
    raise ValueError("Use named inputs, parentheses and the gates ~ & ^ | only.")


def truth_table(expression):
    if len(expression) > 256:
        raise ValueError("Use at most 256 characters.")
    try:
        root = ast.parse(expression.strip(), mode="eval").body
    except SyntaxError as error:
        raise ValueError("Check the expression and parentheses.") from error

    names = sorted({node.id for node in ast.walk(root) if isinstance(node, ast.Name)})
    if not 1 <= len(names) <= 10:
        raise ValueError("Use 1 to 10 distinct inputs.")

    lines = [" ".join(names) + " | Output"]
    for bits in itertools.product((False, True), repeat=len(names)):
        result = evaluate(root, dict(zip(names, bits)))
        row = " ".join(str(int(bit)).rjust(len(name)) for name, bit in zip(names, bits))
        lines.append(f"{row} | {int(result)}")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expression", help="Example: '(A & B) | ~C'")
    args = parser.parse_args()
    try:
        print(truth_table(args.expression))
    except ValueError as error:
        parser.error(str(error))
