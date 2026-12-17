"""Nightly housekeeping for the backup host."""
import glob
import os
import subprocess

SITE_ROOT = "/srv/site"
SPOOL_DIR = "/var/spool/backup-agent"


def archive_site():
    # ruleid: vygl.python.exec.linux-command-wildcard-injection
    os.system("tar -czf /backups/site.tgz /srv/site/*")


def pending_jobs():
    # ruleid: vygl.python.exec.linux-command-wildcard-injection
    with os.popen("ls -1 /var/spool/backup-agent/*.job") as listing:
        return listing.read().split()


def fix_upload_permissions():
    # ruleid: vygl.python.exec.linux-command-wildcard-injection
    proc = subprocess.Popen("chmod 640 /srv/site/uploads/*", shell=True)
    return proc.wait()


def clear_rotation_locks():
    # ruleid: vygl.python.exec.linux-command-wildcard-injection
    os.system("rm -f /tmp/rotate-??.lock")


def compress_old_logs():
    # todoruleid: vygl.python.exec.linux-command-wildcard-injection
    subprocess.run("gzip /var/log/backup-agent/*.log", shell=True, check=True)


def mirror_site():
    # todoruleid: vygl.python.exec.linux-command-wildcard-injection
    return subprocess.call("rsync -a /srv/site/* mirror.example.test:/srv/site/", shell=True)


def purge_cache():
    # todook: vygl.python.exec.linux-command-wildcard-injection
    os.system("find /srv/site/cache -name '*.tmp' -delete")


def archive_site_safely():
    members = sorted(glob.glob(os.path.join(SITE_ROOT, "*")))
    # ok: vygl.python.exec.linux-command-wildcard-injection
    proc = subprocess.Popen(["tar", "-czf", "/backups/site.tgz", "--", *members])
    return proc.wait()


def disk_report():
    # ok: vygl.python.exec.linux-command-wildcard-injection
    os.system("df -h /srv /backups")


def spool_size():
    # ok: vygl.python.exec.linux-command-wildcard-injection
    proc = subprocess.Popen("du -sh /var/spool/backup-agent", shell=True, stdout=subprocess.PIPE)
    return proc.communicate()[0]


def drop_mirror_leftover():
    # wget keeps the query string in saved file names; os.remove never goes through a shell
    # todook: vygl.python.exec.linux-command-wildcard-injection
    os.remove("/srv/site/mirror/index.html?page=2")
