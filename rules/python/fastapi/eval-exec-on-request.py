import ast

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Expr(BaseModel):
    formula: str


@app.post("/calc")
async def calc(expr: Expr):
    # ruleid: vygl.python.fastapi.eval-exec-on-request
    return {"result": eval(expr.formula)}


@app.get("/run")
async def run(code: str):
    # ruleid: vygl.python.fastapi.eval-exec-on-request
    exec(code)
    return {"ok": True}


@app.post("/literal")
async def literal(expr: Expr):
    # ok: vygl.python.fastapi.eval-exec-on-request
    return {"result": ast.literal_eval(expr.formula)}


SAFE_FORMULAS = {"total", "average", "count"}


@app.post("/allowlisted")
async def allowlisted(expr: Expr):
    # Mitigated: the expression is checked against an explicit allow-list of
    # permitted operations before it is evaluated.
    if expr.formula in SAFE_FORMULAS:
        # ok: vygl.python.fastapi.eval-exec-on-request
        return {"result": eval(expr.formula)}
    return {"error": "formula not allowed"}
