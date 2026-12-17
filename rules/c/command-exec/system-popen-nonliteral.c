#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wordexp.h>

void build_and_run(const char *name)
{
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "useradd %s", name);
    // ruleid: vygl.c.command-exec.system-popen-nonliteral
    system(cmd);
}

FILE *build_and_popen(const char *path)
{
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "cat %s", path);
    // ruleid: vygl.c.command-exec.system-popen-nonliteral
    return popen(cmd, "r");
}

void run_wordexp(const char *pattern)
{
    wordexp_t p;
    // ruleid: vygl.c.command-exec.system-popen-nonliteral
    wordexp(pattern, &p, 0);
}

void run_var(char *cmd)
{
    // ruleid: vygl.c.command-exec.system-popen-nonliteral
    system(cmd);
}

void run_glib_var(const char *cmd)
{
    // ruleid: vygl.c.command-exec.system-popen-nonliteral
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void glib_literal(void)
{
    // ok: vygl.c.command-exec.system-popen-nonliteral
    g_spawn_command_line_sync("uptime", NULL, NULL, NULL, NULL);
}

void run_literal(void)
{
    // ok: vygl.c.command-exec.system-popen-nonliteral
    system("/bin/sync");
}

FILE *popen_literal(void)
{
    // ok: vygl.c.command-exec.system-popen-nonliteral
    return popen("df -h", "r");
}

int main(void)
{
    return 0;
}
