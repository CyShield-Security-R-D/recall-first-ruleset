#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void set_path_from_env(void)
{
    char *p = getenv("USER_PATH");
    // ruleid: vygl.c.command-exec.tainted-path-before-exec
    setenv("PATH", p, 1);
    execlp("ls", "ls", (char *)NULL);
}

void set_path_from_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.tainted-path-before-exec
    setenv("PATH", argv[1], 1);
}

void putenv_tainted(int argc, char **argv)
{
    char *entry = argv[1];
    // ruleid: vygl.c.command-exec.tainted-path-before-exec
    putenv(entry);
}

void putenv_built(int argc, char **argv)
{
    char buf[256];
    snprintf(buf, sizeof(buf), "PATH=%s", argv[1]);
    // todoruleid: vygl.c.command-exec.tainted-path-before-exec
    putenv(buf);
}

void set_path_fixed(void)
{
    // ok: vygl.c.command-exec.tainted-path-before-exec
    setenv("PATH", "/usr/bin:/bin", 1);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
