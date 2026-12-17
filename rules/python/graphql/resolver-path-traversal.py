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


class GuardedRealpathPrefixQuery:
    def resolve_document(self, info, name):
        # Canonicalise, test against the base directory, leave on failure: the path
        # that reaches the sink is confined to the base directory.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not full.startswith(base + os.sep):
            raise ValueError("outside the base directory")
        # ok: vygl.python.graphql.resolver-path-traversal
        return open(full).read()


class GuardedResolvedParentsQuery:
    def resolve_document(self, info, name):
        base = pathlib.Path("/srv/files")
        target = base / name
        if base not in target.resolve().parents:
            raise ValueError("outside the base directory")
        # ok: vygl.python.graphql.resolver-path-traversal
        return open(target).read()


class GuardedIsRelativeToQuery:
    def resolve_document(self, info, name):
        base = pathlib.Path("/srv/files")
        target = (base / name).resolve()
        if not target.is_relative_to(base):
            return None
        # ok: vygl.python.graphql.resolver-path-traversal
        return open(target).read()


class GuardedResolvedParentEqualsQuery:
    def resolve_document(self, info, name):
        base = pathlib.Path("/srv/files")
        target = base / name
        if target.resolve().parent != base.resolve():
            raise ValueError("outside the base directory")
        # ok: vygl.python.graphql.resolver-path-traversal
        return open(target).read()


class RawPrefixIsNotContainmentQuery:
    def resolve_document(self, info, name):
        # A prefix test on the raw, un-normalised string does not confine the path
        # ("reports/../../etc/passwd" passes it).
        base = "/srv/files"
        full = os.path.join(base, name)
        if not name.startswith("reports"):
            raise ValueError("unexpected name")
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return open(full).read()


class CheckWithoutExitIsNotAGuardQuery:
    def resolve_document(self, info, name):
        base = "/srv/files"
        full = os.path.join(base, name)
        if not os.path.realpath(full).startswith(base):
            print("path escapes the base directory")
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return open(full).read()


class LexicalIsRelativeToIsNotAGuardQuery:
    def resolve_document(self, info, name):
        base = pathlib.Path("/srv/files")
        # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
        target = base / name
        if not target.is_relative_to(base):
            return None
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return open(target).read()


class DenyListIsNotContainmentQuery:
    def resolve_document(self, info, name):
        # A test that rejects one directory (deny-list) leaves every other location
        # reachable: it is not a containment check.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if full.startswith(base + "/private"):
            raise ValueError("private area")
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return open(full).read()


class GuardedPositiveBranchQuery:
    def resolve_document(self, info, name):
        # The sink sits inside the branch taken only when the canonical path is
        # under the base directory.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if full.startswith(base + os.sep):
            # ok: vygl.python.graphql.resolver-path-traversal
            return open(full).read()
        raise ValueError("outside the base directory")


class GuardedRealpathPrefixWeakenedQuery:
    def resolve_document(self, info, name):
        # Containment test weakened by a second condition: unless STRICT_PATHS is set the
        # traversing path goes through.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
            raise ValueError("outside the base directory")
        # ruleid: vygl.python.graphql.resolver-path-traversal
        return open(full).read()


class GuardedRealpathPrefixOrEmptyQuery:
    def resolve_document(self, info, name):
        # A disjunction keeps the guarantee: every path that fails the test still leaves.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not name or not full.startswith(base + os.sep):
            raise ValueError("outside the base directory")
        # ok: vygl.python.graphql.resolver-path-traversal
        return open(full).read()
