import ssl

import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine


def url_sslmode_disable():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_engine("postgresql://u:p@db/app?sslmode=disable")


def url_ssl_disabled():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return sqlalchemy.create_engine("mysql://u:p@db/app?ssl_disabled=true")


def connect_args_sslmode():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_engine("postgresql://u:p@db/app", connect_args={"sslmode": "disable"})


def connect_args_check_hostname():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_engine("postgresql://db/app", connect_args={"check_hostname": False})


def connect_args_cert_none():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_engine("postgresql://db/app", connect_args={"cert_reqs": ssl.CERT_NONE})


def async_ssl_false():
    # ruleid: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_async_engine("postgresql+asyncpg://db/app", connect_args={"ssl": False})


def safe_verify_full():
    # ok: vygl.python.sqlalchemy.create-engine-insecure-tls-disabled
    return create_engine("postgresql://u:p@db/app?sslmode=verify-full")
