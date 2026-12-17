#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <dirent.h>

void open_argv(int argc, char **argv)
{
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    FILE *f = fopen(argv[1], "r");
    (void)f;
}

void open_env(void)
{
    char *p = getenv("CONFIG_PATH");
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    int fd = open(p, O_RDONLY);
    (void)fd;
}

void open_concat(int argc, char **argv)
{
    char path[256];
    strcpy(path, "/var/data/");
    strcat(path, argv[1]);
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    FILE *f = fopen(path, "r");
    (void)f;
}

void open_snprintf(int argc, char **argv)
{
    char path[256];
    snprintf(path, sizeof(path), "/srv/%s", argv[1]);
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    int fd = openat(AT_FDCWD, path, O_RDONLY);
    (void)fd;
}

void open_recv(int sock)
{
    char buf[256];
    recv(sock, buf, sizeof(buf), 0);
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    DIR *d = opendir(buf);
    (void)d;
}

void open_fgets_creat(void)
{
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    int fd = creat(buf, 0644);
    (void)fd;
}

void open_freopen(int argc, char **argv)
{
    // ruleid: vygl.c.path-traversal.file-open-tainted-path
    FILE *f = freopen(argv[2], "w", stderr);
    (void)f;
}

void open_sanitized(int argc, char **argv)
{
    char resolved[4096];
    char *r = realpath(argv[1], resolved);
    if (r == NULL) return;
    if (strncmp(r, "/srv/data/", 10) != 0) return;
    // ok: vygl.c.path-traversal.file-open-tainted-path
    FILE *f = fopen(r, "r");
    (void)f;
}

void open_fixed(void)
{
    // ok: vygl.c.path-traversal.file-open-tainted-path
    FILE *f = fopen("/etc/app/config.ini", "r");
    (void)f;
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
