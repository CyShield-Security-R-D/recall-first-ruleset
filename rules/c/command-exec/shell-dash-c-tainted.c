#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void sh_c_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.shell-dash-c-tainted
    execl("/bin/sh", "sh", "-c", argv[1], (char *)NULL);
}

void bash_c_env(void)
{
    char *cmd = getenv("HOOK");
    // ruleid: vygl.c.command-exec.shell-dash-c-tainted
    execl("/bin/bash", "bash", "-c", cmd, (char *)NULL);
}

void sh_c_built(int argc, char **argv)
{
    char cmd[512];
    snprintf(cmd, sizeof(cmd), "logger %s", argv[1]);
    // todoruleid: vygl.c.command-exec.shell-dash-c-tainted
    execlp("sh", "sh", "-c", cmd, (char *)NULL);
}

void sh_c_recv(int s)
{
    char cmd[512];
    recv(s, cmd, sizeof(cmd), 0);
    // ruleid: vygl.c.command-exec.shell-dash-c-tainted
    execl("/bin/sh", "sh", "-c", cmd, (char *)NULL);
}

void sh_c_execv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.shell-dash-c-tainted
    execv("/bin/sh", (char *[]){"sh", "-c", argv[1], NULL});
}

void sh_c_fixed(void)
{
    // ok: vygl.c.command-exec.shell-dash-c-tainted
    execl("/bin/sh", "sh", "-c", "date >> /var/log/ticks", (char *)NULL);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
