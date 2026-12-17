import os
import zipfile


def unpack(zip_path, dest):
    zf = zipfile.ZipFile(zip_path)
    # ruleid: vygl.python.stdlib.zipfile-extract-traversal
    zf.extractall(dest)
    zf.close()


def unpack_inline(zip_path, dest):
    # ruleid: vygl.python.stdlib.zipfile-extract-traversal
    zipfile.ZipFile(zip_path).extractall(dest)


def extract_one(zip_path, member, dest):
    with zipfile.ZipFile(zip_path) as zf:
        # ruleid: vygl.python.stdlib.zipfile-extract-traversal
        zf.extract(member, dest)


def extract_inline(zip_path, member, dest):
    # ruleid: vygl.python.stdlib.zipfile-extract-traversal
    zipfile.ZipFile(zip_path).extract(member, dest)


def member_open(zip_path, member):
    with zipfile.ZipFile(zip_path) as zf:
        # ruleid: vygl.python.stdlib.zipfile-extract-traversal
        with zf.open(member) as fh:
            return fh.read()


def safe_namelist_only(zip_path):
    # listing members is not an extraction sink
    with zipfile.ZipFile(zip_path) as zf:
        # ok: vygl.python.stdlib.zipfile-extract-traversal
        return zf.namelist()


def unpack_validated(zip_path, dest):
    # Mitigated: every member is resolved with os.path.realpath and confirmed to
    # stay inside the destination directory before anything is extracted.
    base = os.path.realpath(dest)
    with zipfile.ZipFile(zip_path) as zf:
        for member in zf.namelist():
            target = os.path.realpath(os.path.join(base, member))
            if not target.startswith(base + os.sep):
                raise ValueError("unsafe member path: %s" % member)
        # ok: vygl.python.stdlib.zipfile-extract-traversal
        zf.extractall(dest)
