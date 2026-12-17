#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void execle_tainted_var(int argc, char **argv)
{
    char envbuf[256];
    snprintf(envbuf, sizeof(envbuf), "LD_PRELOAD=%s", argv[1]);
    char *envp[] = {envbuf, NULL};
    // todoruleid: vygl.c.command-exec.execle-tainted-envp
    execle("/bin/echo", "echo", "hi", (char *)NULL, envbuf);
}

void execve_env(void)
{
    char *val = getenv("EXTRA");
    char *args[] = {"echo", NULL};
    // ruleid: vygl.c.command-exec.execle-tainted-envp
    execve("/bin/echo", args, val);
}

void execvpe_env(void)
{
    char *val = getenv("EXTRA");
    char *args[] = {"echo", NULL};
    // ruleid: vygl.c.command-exec.execle-tainted-envp
    execvpe("echo", args, val);
}

void execve_clean(void)
{
    char *args[] = {"echo", "ok", NULL};
    char *envp[] = {"PATH=/usr/bin:/bin", NULL};
    // ok: vygl.c.command-exec.execle-tainted-envp
    execve("/bin/echo", args, envp);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
