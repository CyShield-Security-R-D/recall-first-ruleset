#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void exec_argv_path(int argc, char **argv)
{
    char *args[] = {"worker", NULL};
    // ruleid: vygl.c.command-exec.execv-tainted-path
    execv(argv[1], args);
}

void exec_env_path(void)
{
    char *path = getenv("HANDLER_BIN");
    // ruleid: vygl.c.command-exec.execv-tainted-path
    execl(path, "handler", (char *)NULL);
}

void exec_built_path(int argc, char **argv)
{
    char path[256];
    snprintf(path, sizeof(path), "/opt/plugins/%s", argv[1]);
    char *args[] = {path, NULL};
    // todoruleid: vygl.c.command-exec.execv-tainted-path
    execve(path, args, NULL);
}

void exec_execveat_path(int dfd, int argc, char **argv)
{
    char *args[] = {"x", NULL};
    // ruleid: vygl.c.command-exec.execv-tainted-path
    execveat(dfd, argv[1], args, NULL, 0);
}

void exec_recv_path(int s)
{
    char path[256];
    recv(s, path, sizeof(path), 0);
    char *args[] = {path, NULL};
    // ruleid: vygl.c.command-exec.execv-tainted-path
    execv(path, args);
}

void exec_fixed_path(int argc, char **argv)
{
    char *args[] = {"id", argv[1], NULL};
    // ok: vygl.c.command-exec.execv-tainted-path
    execv("/usr/bin/id", args);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
