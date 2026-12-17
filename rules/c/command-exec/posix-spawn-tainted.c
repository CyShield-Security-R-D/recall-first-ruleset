#include <stdio.h>
#include <stdlib.h>
#include <spawn.h>
#include <unistd.h>

extern char **environ;

void spawn_argv(int argc, char **argv)
{
    pid_t pid;
    char *args[] = {argv[1], NULL};
    // ruleid: vygl.c.command-exec.posix-spawn-tainted
    posix_spawn(&pid, argv[1], NULL, NULL, args, environ);
}

void spawnp_env(void)
{
    pid_t pid;
    char *prog = getenv("WORKER");
    char *args[] = {prog, NULL};
    // ruleid: vygl.c.command-exec.posix-spawn-tainted
    posix_spawnp(&pid, prog, NULL, NULL, args, environ);
}

void spawn_stdin(void)
{
    pid_t pid;
    char prog[128];
    fgets(prog, sizeof(prog), stdin);
    char *args[] = {prog, NULL};
    // ruleid: vygl.c.command-exec.posix-spawn-tainted
    posix_spawn(&pid, prog, NULL, NULL, args, environ);
}

void spawn_recv(int s)
{
    pid_t pid;
    char prog[128];
    recv(s, prog, sizeof(prog), 0);
    char *args[] = {prog, NULL};
    // ruleid: vygl.c.command-exec.posix-spawn-tainted
    posix_spawnp(&pid, prog, NULL, NULL, args, environ);
}

void spawn_fixed(int argc, char **argv)
{
    pid_t pid;
    char *args[] = {"/bin/ls", "-l", NULL};
    // ok: vygl.c.command-exec.posix-spawn-tainted
    posix_spawn(&pid, "/bin/ls", NULL, NULL, args, environ);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
