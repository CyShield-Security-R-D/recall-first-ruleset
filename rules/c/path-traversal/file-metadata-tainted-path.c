#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/stat.h>

void del_argv(int argc, char **argv)
{
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    unlink(argv[1]);
}

void remove_env(void)
{
    char *p = getenv("TARGET");
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    remove(p);
}

void rename_concat(int argc, char **argv)
{
    char path[256];
    strcpy(path, "/var/spool/");
    strcat(path, argv[1]);
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    rename(path, "/tmp/archived");
}

void mkdir_snprintf(int argc, char **argv)
{
    char path[256];
    snprintf(path, sizeof(path), "/data/%s", argv[2]);
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    mkdir(path, 0755);
}

void stat_recv(int sock)
{
    char buf[256];
    recv(sock, buf, sizeof(buf), 0);
    struct stat st;
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    stat(buf, &st);
}

void chmod_fgets(void)
{
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    chmod(buf, 0777);
}

void symlink_argv(int argc, char **argv)
{
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    symlink("/etc/passwd", argv[1]);
}

void access_env(void)
{
    char *p = getenv("CHECK_FILE");
    // ruleid: vygl.c.path-traversal.file-metadata-tainted-path
    int r = access(p, R_OK);
    (void)r;
}

void unlink_fixed(void)
{
    // ok: vygl.c.path-traversal.file-metadata-tainted-path
    unlink("/tmp/app/cache.lock");
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
