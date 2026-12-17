#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void cat_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.exec-tainted-argument
    execl("/bin/cat", "cat", argv[1], (char *)NULL);
}

void grep_argvec(int argc, char **argv)
{
    char *args[] = {"grep", argv[1], "/etc/passwd", NULL};
    // ruleid: vygl.c.command-exec.exec-tainted-argument
    execv("/bin/grep", args);
}

void env_arg(void)
{
    char *opt = getenv("OPT");
    // ruleid: vygl.c.command-exec.exec-tainted-argument
    execl("/usr/bin/find", "find", opt, (char *)NULL);
}

void execlp_arg(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.exec-tainted-argument
    execlp("/bin/cat", "cat", argv[1], (char *)NULL);
}

void recv_arg(int s)
{
    char opt[128];
    recv(s, opt, sizeof(opt), 0);
    // ruleid: vygl.c.command-exec.exec-tainted-argument
    execl("/usr/bin/find", "find", opt, (char *)NULL);
}

void fixed_args(void)
{
    // ok: vygl.c.command-exec.exec-tainted-argument
    execl("/bin/echo", "echo", "hello", (char *)NULL);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
