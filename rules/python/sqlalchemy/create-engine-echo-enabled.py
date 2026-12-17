import os
import sqlalchemy
from sqlalchemy import create_engine

URL = "postgresql://localhost/app"


def make_verbose():
    # ruleid: vygl.python.sqlalchemy.create-engine-echo-enabled
    return sqlalchemy.create_engine(URL, echo=True)


def make_debug():
    # ruleid: vygl.python.sqlalchemy.create-engine-echo-enabled
    return create_engine(URL, echo="debug", pool_size=5)


def make_echo_pool():
    # ruleid: vygl.python.sqlalchemy.create-engine-echo-enabled
    return create_engine(URL, echo_pool=True)


def make_quiet():
    # ok: vygl.python.sqlalchemy.create-engine-echo-enabled
    return create_engine(URL, echo=False)


def make_default():
    # ok: vygl.python.sqlalchemy.create-engine-echo-enabled
    return create_engine(URL, pool_size=5)
