from sqlalchemy import Column, Integer


class Model:
    val = Column(Integer)


def op_fstring(operator, rhs):
    # ruleid: vygl.python.sqlalchemy.op-custom-operator-injection
    return Model.val.op(f"{operator}")(rhs)


def op_concat(operator, rhs):
    # ruleid: vygl.python.sqlalchemy.op-custom-operator-injection
    return Model.val.op("FETCH " + operator)(rhs)


def op_format(operator, rhs):
    # ruleid: vygl.python.sqlalchemy.op-custom-operator-injection
    return Model.val.op("{}".format(operator))(rhs)


def bool_op_fstring(operator, rhs):
    # ruleid: vygl.python.sqlalchemy.op-custom-operator-injection
    return Model.val.bool_op(f"{operator}")(rhs)


def safe_literal_op(rhs):
    # ok: vygl.python.sqlalchemy.op-custom-operator-injection
    return Model.val.op("->>")(rhs)
