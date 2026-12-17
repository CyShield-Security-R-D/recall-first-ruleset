import numpy as np
import numpy


def load_upload(path):
    # ruleid: vygl.python.pyyaml.numpy-load-allow-pickle
    return np.load(path, allow_pickle=True)


def load_npz(path):
    # ruleid: vygl.python.pyyaml.numpy-load-allow-pickle
    return numpy.load(path, allow_pickle=True, mmap_mode="r")


def load_safe(path):
    # ok: vygl.python.pyyaml.numpy-load-allow-pickle
    return np.load(path)


def load_explicit_safe(path):
    # ok: vygl.python.pyyaml.numpy-load-allow-pickle
    return np.load(path, allow_pickle=False)
