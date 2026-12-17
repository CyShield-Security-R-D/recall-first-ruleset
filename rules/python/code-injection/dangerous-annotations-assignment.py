import json
import typing
from typing import Dict, Optional


class InvoiceRecord:
    amount: float = 0.0


def extend_schema_from_upload(path):
    with open(path) as handle:
        extra_fields = json.load(handle)
    for field_name, type_expr in extra_fields.items():
        # ruleid: vygl.python.code-injection.dangerous-annotations-assignment
        InvoiceRecord.__annotations__[field_name] = type_expr
    return typing.get_type_hints(InvoiceRecord)


def add_column(model_cls, column, declared_type):
    # ruleid: vygl.python.code-injection.dangerous-annotations-assignment
    model_cls.__annotations__[column] = "Optional[" + declared_type + "]"


def add_builtin_columns(model_cls):
    # ok: vygl.python.code-injection.dangerous-annotations-assignment
    model_cls.__annotations__["quantity"] = int
    # ok: vygl.python.code-injection.dangerous-annotations-assignment
    model_cls.__annotations__["memo"] = Optional[str]
    # ok: vygl.python.code-injection.dangerous-annotations-assignment
    model_cls.__annotations__["tags"] = Dict[str, str]


def read_only_usage(model_cls):
    # ok: vygl.python.code-injection.dangerous-annotations-assignment
    current = model_cls.__annotations__["amount"]
    return current
