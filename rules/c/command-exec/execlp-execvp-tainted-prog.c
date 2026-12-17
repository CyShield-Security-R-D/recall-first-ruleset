#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void run_argv_prog(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execlp(argv[1], argv[1], (char *)NULL);
}

void run_env_prog(void)
{
    char *prog = getenv("EDITOR");
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execlp(prog, prog, (char *)NULL);
}

void run_argv_vector(int argc, char **argv)
{
    char *args[] = {argv[1], "--help", NULL};
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execvp(argv[1], args);
}

void run_stdin_prog(void)
{
    char prog[128];
    fgets(prog, sizeof(prog), stdin);
    char *args[] = {prog, NULL};
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execvpe(prog, args, NULL);
}

void run_execvP_prog(int argc, char **argv)
{
    char *args[] = {argv[1], NULL};
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execvP(argv[1], "/usr/bin:/bin", args);
}

void run_recv_prog(int s)
{
    char prog[128];
    recv(s, prog, sizeof(prog), 0);
    // ruleid: vygl.c.command-exec.execlp-execvp-tainted-prog
    execlp(prog, prog, (char *)NULL);
}

void run_fixed_prog(int argc, char **argv)
{
    char *args[] = {"/bin/cat", argv[1], NULL};
    // ok: vygl.c.command-exec.execlp-execvp-tainted-prog
    execv("/bin/cat", args);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
