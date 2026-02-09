import ast
import operator as _op
import re

from agents.agent import Agent
from agents.model_settings import ModelSettings
from agents.tool import function_tool

_ALLOWED_OPS = {
    ast.Add: _op.add,
    ast.Sub: _op.sub,
    ast.Mult: _op.mul,
    ast.Div: _op.truediv,
    ast.Pow: _op.pow,
    ast.USub: _op.neg,
    ast.Mod: _op.mod
}


def _eval_ast(node: ast.AST):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPS:
        return _ALLOWED_OPS[type(node.op)](_eval_ast(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPS:
        return _ALLOWED_OPS[type(node.op)](_eval_ast(node.left), _eval_ast(
            node.right))  #     example add: _ALLOWED_OPS[type(node.op)] => _ALLOWED_OPS[ast.Add] => operator.add
    raise ValueError("Unsupported expression")


@function_tool
def eval_expression(expression: str) -> str:
    expr = expression.strip().replace("^", "**")
    if not re.fullmatch(r"[\d\s\(\)\+\-\*/\.\^%]+", expr):
        return "Error: arithmetic only"

    try:
        tree = ast.parse(expr, mode='eval')
        return str(_eval_ast(tree.body))

    except Exception as e:
        return f"error: {e}"


calculator_agent = Agent(
    name="Calculator",
    instructions=(
        "You are a precise calculator. "
        "When handed arithmetic, call the eval_expression tool and return only the final numeric result. "
        "No prose unless asked."
    ),
    tools=[eval_expression],
    model_settings=ModelSettings(temperature=0)
)