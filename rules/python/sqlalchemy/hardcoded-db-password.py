import os
import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine


def connect_hardcoded():
    # ruleid: vygl.python.sqlalchemy.hardcoded-db-password
    return create_engine("postgresql://admin:s3cr3tP@ss@db.internal:5432/app")


def connect_hardcoded_mysql():
    # ruleid: vygl.python.sqlalchemy.hardcoded-db-password
    return sqlalchemy.create_engine("mysql+pymysql://root:hunter2@localhost/shop")


def connect_async_hardcoded():
    # ruleid: vygl.python.sqlalchemy.hardcoded-db-password
    return create_async_engine("postgresql+asyncpg://svc:pwd123@10.0.0.5/app")


def connect_from_env():
    # ok: vygl.python.sqlalchemy.hardcoded-db-password
    return create_engine(os.environ["DATABASE_URL"])


def connect_no_creds():
    # ok: vygl.python.sqlalchemy.hardcoded-db-password
    return create_engine("sqlite:///local.db")
