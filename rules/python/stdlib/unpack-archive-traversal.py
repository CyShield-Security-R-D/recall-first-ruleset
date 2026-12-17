import shutil

import patoolib
import py7zr
import rarfile


def unpack_shutil(archive, dest):
    # ruleid: vygl.python.stdlib.unpack-archive-traversal
    shutil.unpack_archive(archive, dest)


def unpack_7z(archive, dest):
    # ruleid: vygl.python.stdlib.unpack-archive-traversal
    py7zr.SevenZipFile(archive).extractall(dest)


def unpack_7z_with(archive, dest):
    with py7zr.SevenZipFile(archive) as z:
        # ruleid: vygl.python.stdlib.unpack-archive-traversal
        z.extractall(dest)


def unpack_rar(archive, dest):
    # ruleid: vygl.python.stdlib.unpack-archive-traversal
    rarfile.RarFile(archive).extractall(dest)


def unpack_patool(archive, dest):
    # ruleid: vygl.python.stdlib.unpack-archive-traversal
    patoolib.extract_archive(archive, outdir=dest)


def safe_validated(archive, dest):
    import os

    dest = os.path.realpath(dest)
    with py7zr.SevenZipFile(archive) as z:
        for name in z.getnames():
            target = os.path.realpath(os.path.join(dest, name))
            if not target.startswith(dest + os.sep):
                raise ValueError("zip slip")
    # extraction handled member-by-member after validation above;
    # the high-level extractall is intentionally avoided here
    # ok: vygl.python.stdlib.unpack-archive-traversal
    shutil.copy("/srv/staging/vetted.bin", dest)
