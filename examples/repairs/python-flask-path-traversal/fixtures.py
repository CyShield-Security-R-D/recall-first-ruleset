"""Temporary directory tree: base/ holds servable files; secret.txt sits beside it."""
import os
import tempfile


def tree():
    root = tempfile.mkdtemp(prefix="vygl-pt-")
    base = os.path.join(root, "base")
    os.makedirs(os.path.join(base, "guides"))
    with open(os.path.join(base, "readme.txt"), "w") as f:
        f.write("public readme")
    with open(os.path.join(base, "guides", "setup.txt"), "w") as f:
        f.write("setup guide")
    with open(os.path.join(root, "secret.txt"), "w") as f:
        f.write("TOP-SECRET")
    return root, base
