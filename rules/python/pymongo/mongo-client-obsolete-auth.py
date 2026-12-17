import os

import pymongo
from pymongo import MongoClient

DB_HOST = "mongo-0.internal.example"


def open_reporting_store():
    # ruleid: vygl.python.pymongo.mongo-client-obsolete-auth
    return MongoClient(DB_HOST, username="reports", password=os.environ["REPORTS_PW"], authMechanism="MONGODB-CR")


def open_archive_store():
    # ruleid: vygl.python.pymongo.mongo-client-obsolete-auth
    return pymongo.MongoClient(
        host=DB_HOST,
        port=27018,
        authSource="admin",
        authMechanism='MONGODB-CR',
    )


def open_reporting_store_scram():
    # ok: vygl.python.pymongo.mongo-client-obsolete-auth
    return MongoClient(DB_HOST, username="reports", password=os.environ["REPORTS_PW"], authMechanism="SCRAM-SHA-256")


def open_archive_store_x509():
    # ok: vygl.python.pymongo.mongo-client-obsolete-auth
    return pymongo.MongoClient(host=DB_HOST, tls=True, authMechanism="MONGODB-X509")


def open_default_store():
    # ok: vygl.python.pymongo.mongo-client-obsolete-auth
    return MongoClient(os.environ["MONGO_URI"])
