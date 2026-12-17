import tarfile


def unpack(archive_path, dest):
    tar = tarfile.open(archive_path)
    # ruleid: vygl.python.stdlib.tarfile-extract-traversal
    tar.extractall(dest)
    tar.close()


def unpack_one(archive_path, member, dest):
    with tarfile.open(archive_path) as tar:
        # ruleid: vygl.python.stdlib.tarfile-extract-traversal
        tar.extract(member, dest)


def safe_unpack(archive_path, dest):
    with tarfile.open(archive_path) as tar:
        # ok: vygl.python.stdlib.tarfile-extract-traversal
        tar.extractall(dest, filter="data")


def safe_custom_filter(archive_path, dest, validate):
    with tarfile.open(archive_path) as tar:
        # ok: vygl.python.stdlib.tarfile-extract-traversal
        tar.extractall(dest, filter=validate)
