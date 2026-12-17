import torch


def load_checkpoint(path):
    # ruleid: vygl.python.pyyaml.torch-load-untrusted
    return torch.load(path)


def load_to_device(path, device):
    # ruleid: vygl.python.pyyaml.torch-load-untrusted
    return torch.load(path, map_location=device)


def load_weights_only(path):
    # ok: vygl.python.pyyaml.torch-load-untrusted
    return torch.load(path, weights_only=True)


def load_weights_only_device(path, device):
    # ok: vygl.python.pyyaml.torch-load-untrusted
    return torch.load(path, map_location=device, weights_only=True)
