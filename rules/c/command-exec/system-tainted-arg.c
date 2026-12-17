#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void from_env(void)
{
    char *cmd = getenv("USER_CMD");
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(cmd);
}

void from_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(argv[1]);
}

void from_stdin(void)
{
    char line[256];
    fgets(line, sizeof(line), stdin);
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(line);
}

void from_getline(FILE *f)
{
    char *line = NULL;
    size_t n = 0;
    getline(&line, &n, f);
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(line);
}

void from_recv(int s)
{
    char buf[256];
    recv(s, buf, sizeof(buf), 0);
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(buf);
}

void from_optarg(void)
{
    extern char *optarg;
    char *cmd = optarg;
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(cmd);
}

void built_with_sprintf(int argc, char **argv)
{
    char buf[512];
    sprintf(buf, "tar czf backup.tgz %s", argv[1]);
    // todoruleid: vygl.c.command-exec.system-tainted-arg
    system(buf);
}

void built_with_asprintf(int argc, char **argv)
{
    char *buf = NULL;
    asprintf(&buf, "rm -rf %s", argv[1]);
    // todoruleid: vygl.c.command-exec.system-tainted-arg
    system(buf);
}

void aliased(void)
{
    char *host = getenv("TARGET");
    char *cmd = host;
    // ruleid: vygl.c.command-exec.system-tainted-arg
    system(cmd);
}

void safe_constant(void)
{
    // ok: vygl.c.command-exec.system-tainted-arg
    system("/bin/ls -la /tmp");
}

void safe_no_system(int argc, char **argv)
{
    char *args[] = {"/bin/ping", "-c1", argv[1], NULL};
    // ok: vygl.c.command-exec.system-tainted-arg
    execve("/bin/ping", args, NULL);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
