"""Motor seguro para expressões de calculadora científica (ângulos em graus)."""
import ast
import math
import operator


class CalculationError(ValueError):
    """Expressão inválida ou operação fora do domínio matemático."""


_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
_UNARYOPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_FUNCTIONS = {
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "abs": abs,
    "exp": math.exp,
}
_CONSTANTS = {"pi": math.pi, "e": math.e}


def calculate(expression: str) -> float | int:
    """Avalia somente aritmética e funções explicitamente permitidas."""
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
        result = _evaluate(tree.body)
        if isinstance(result, complex) or not math.isfinite(float(result)):
            raise CalculationError("Resultado não finito")
        return result
    except CalculationError:
        raise
    except (SyntaxError, TypeError, ValueError, ZeroDivisionError, OverflowError) as exc:
        raise CalculationError("Expressão inválida ou operação fora do domínio") from exc


def _evaluate(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.Name) and node.id in _CONSTANTS:
        return _CONSTANTS[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in _BINOPS:
        return _BINOPS[type(node.op)](_evaluate(node.left), _evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARYOPS:
        return _UNARYOPS[type(node.op)](_evaluate(node.operand))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCTIONS and not node.keywords and len(node.args) == 1:
        return _FUNCTIONS[node.func.id](_evaluate(node.args[0]))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "fact" and not node.keywords and len(node.args) == 1:
        value = _evaluate(node.args[0])
        if not isinstance(value, int) or value < 0 or value > 170:
            raise CalculationError("Fatorial requer inteiro entre 0 e 170")
        return math.factorial(value)
    raise CalculationError("Operação não permitida")
