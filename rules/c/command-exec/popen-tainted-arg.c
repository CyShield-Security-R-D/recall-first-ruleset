#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

FILE *run_env(void)
{
    char *prog = getenv("REPORT_CMD");
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(prog, "r");
}

FILE *run_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(argv[1], "w");
}

FILE *run_built(int argc, char **argv)
{
    char cmd[512];
    snprintf(cmd, sizeof(cmd), "grep %s /var/log/app.log", argv[1]);
    // todoruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(cmd, "r");
}

FILE *run_stdin(void)
{
    char filter[128];
    fgets(filter, sizeof(filter), stdin);
    char *cmd = filter;
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(cmd, "r");
}

FILE *run_recvfrom(int s)
{
    char buf[256];
    recvfrom(s, buf, sizeof(buf), 0, NULL, NULL);
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(buf, "r");
}

FILE *run_optarg(void)
{
    extern char *optarg;
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return popen(optarg, "r");
}

FILE *run_win_popen(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.popen-tainted-arg
    return _popen(argv[1], "r");
}

FILE *run_fixed(void)
{
    // ok: vygl.c.command-exec.popen-tainted-arg
    return popen("/usr/bin/uptime", "r");
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
