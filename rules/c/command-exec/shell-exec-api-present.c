#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void uses_system(void)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    system("ls");
}

FILE *uses_popen(void)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    return popen("df -h", "r");
}

void uses_execlp(char *prog)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    execlp(prog, prog, (char *)NULL);
}

void uses_execvp(char *prog, char **args)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    execvp(prog, args);
}

void uses_wordexp(char *pat)
{
    wordexp_t p;
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    wordexp(pat, &p, 0);
}

void uses_glib_cmdline(const char *cmd)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void uses_shellexecute(const char *cmd)
{
    // ruleid: vygl.c.command-exec.shell-exec-api-present
    ShellExecuteA(NULL, "open", cmd, NULL, NULL, 1);
}

void shell_availability_check(void)
{
    // ok: vygl.c.command-exec.shell-exec-api-present
    if (system(NULL) == 0)
        return;
}

void safe_execve(void)
{
    char *args[] = {"/bin/ls", "-l", NULL};
    // ok: vygl.c.command-exec.shell-exec-api-present
    execve("/bin/ls", args, NULL);
}

int main(void)
{
    return 0;
}
