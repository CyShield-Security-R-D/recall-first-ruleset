import os
import pathlib
import shutil

import strawberry
from werkzeug.utils import secure_filename


class Query:
    def resolve_document(self, info, filename):
        # ruleid: vygl.python.graphql.resolver-path-traversal
        with open(filename) as fh:
            return fh.read()


def resolve_attachment(obj, info, name):
    # ruleid: vygl.python.graphql.resolver-path-traversal
    return pathlib.Path(name).read_text()


class DeleteFile:
    def mutate(self, info, path):
        # ruleid: vygl.python.graphql.resolver-path-traversal
        os.remove(path)


def resolve_export(obj, info):
    target = info.variable_values["file"]
    # ruleid: vygl.python.graphql.resolver-path-traversal
    return open(target, "rb").read()


@strawberry.type
class StrawQuery:
    @strawberry.field
    def download(self, key: str) -> bytes:
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return pathlib.Path(key).read_bytes()


def resolve_move(obj, info, src):
    # ruleid: vygl.python.graphql.resolver-path-traversal
    shutil.move(src, "/tmp/out")


def resolve_write(obj, info, dest):
    # ruleid: vygl.python.graphql.resolver-path-traversal
    pathlib.Path(dest).write_bytes(b"x")


class CopyTree:
    def mutate(self, info, root):
        # ruleid: vygl.python.graphql.resolver-path-traversal
        shutil.copytree(root, "/tmp/dst")


class SafeQuery:
    BASE = "/srv/uploads"

    def resolve_document(self, info, filename):
        safe = os.path.join(self.BASE, secure_filename(filename))
        # ok: vygl.python.graphql.resolver-path-traversal
        with open(safe) as fh:
            return fh.read()


def open_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter); anchored kwargs
    # sourcing means this out-of-scope call is not flagged by THIS rule.
    path = kwargs.get("path")
    # ok: vygl.python.graphql.resolver-path-traversal
    return open(path).read()
