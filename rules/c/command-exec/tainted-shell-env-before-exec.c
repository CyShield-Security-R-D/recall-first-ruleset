#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void set_ld_preload(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("LD_PRELOAD", argv[1], 1);
    system("/usr/bin/report");
}

void set_bash_env(void)
{
    char *v = getenv("HOOK");
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("BASH_ENV", v, 1);
    system("/bin/sh /opt/run.sh");
}

void set_ifs_stdin(void)
{
    char buf[128];
    fgets(buf, sizeof(buf), stdin);
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("IFS", buf, 1);
}

void putenv_tainted(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    putenv(argv[1]);
}

void g_setenv_tainted(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    g_setenv("LD_LIBRARY_PATH", argv[1], TRUE);
}

void set_ld_library_recv(int s)
{
    char buf[256];
    recv(s, buf, sizeof(buf), 0);
    // ruleid: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("LD_LIBRARY_PATH", buf, 1);
}

void safe_fixed_env(void)
{
    // ok: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("LD_PRELOAD", "/opt/lib/audit.so", 1);
}

void safe_other_var(int argc, char **argv)
{
    // ok: vygl.c.command-exec.tainted-shell-env-before-exec
    setenv("APP_LOG_LEVEL", argv[1], 1);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
