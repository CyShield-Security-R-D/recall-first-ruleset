import paramiko


class AcceptAllPolicy(paramiko.MissingHostKeyPolicy):
    # ruleid: vygl.python.paramiko.custom-accept-all-host-key-policy
    def missing_host_key(self, client, hostname, key):
        pass


class SilentReturnPolicy(paramiko.MissingHostKeyPolicy):
    # ruleid: vygl.python.paramiko.custom-accept-all-host-key-policy
    def missing_host_key(self, client, hostname, key):
        return


class RejectingPolicy(paramiko.MissingHostKeyPolicy):
    # ok: vygl.python.paramiko.custom-accept-all-host-key-policy
    def missing_host_key(self, client, hostname, key):
        raise paramiko.SSHException("unknown host key for %s" % hostname)


PINNED = {"web1": "AAAAC3NzaC1lZDI1NTE5..."}


class PinnedPolicy(paramiko.MissingHostKeyPolicy):
    # ok: vygl.python.paramiko.custom-accept-all-host-key-policy
    def missing_host_key(self, client, hostname, key):
        if key.get_base64() != PINNED.get(hostname):
            raise paramiko.SSHException("host key mismatch")
