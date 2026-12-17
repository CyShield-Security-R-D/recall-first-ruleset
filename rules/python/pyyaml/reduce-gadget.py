import os
import subprocess


class SystemGadget:
    def __init__(self, cmd):
        self.cmd = cmd

    # ruleid: vygl.python.pyyaml.reduce-gadget
    def __reduce__(self):
        return (os.system, (self.cmd,))


class SubprocessGadget:
    # ruleid: vygl.python.pyyaml.reduce-gadget
    def __reduce__(self):
        return (subprocess.check_output, (["id"],))


class EvalGadget:
    def __init__(self, code):
        self.code = code

    # ruleid: vygl.python.pyyaml.reduce-gadget
    def __reduce_ex__(self, protocol):
        return (eval, (self.code,))


class SafePoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # ok: vygl.python.pyyaml.reduce-gadget
    def __reduce__(self):
        return (self.__class__, (self.x, self.y))
