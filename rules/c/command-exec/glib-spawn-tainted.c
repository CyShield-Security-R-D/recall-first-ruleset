#include <stdio.h>
#include <stdlib.h>
#include <glib.h>

void spawn_env(void)
{
    const char *cmd = g_getenv("RUN_CMD");
    // ruleid: vygl.c.command-exec.glib-spawn-tainted
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void spawn_argv(int argc, char **argv)
{
    // ruleid: vygl.c.command-exec.glib-spawn-tainted
    g_spawn_command_line_async(argv[1], NULL);
}

void spawn_built(int argc, char **argv)
{
    char cmd[512];
    snprintf(cmd, sizeof(cmd), "convert %s thumb.png", argv[1]);
    // todoruleid: vygl.c.command-exec.glib-spawn-tainted
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void parse_argv_tainted(int argc, char **argv)
{
    char **out = NULL;
    // ruleid: vygl.c.command-exec.glib-spawn-tainted
    g_shell_parse_argv(argv[1], NULL, &out, NULL);
}

void spawn_strdup_built(int argc, char **argv)
{
    char *cmd = g_strdup_printf("convert %s thumb.png", argv[1]);
    // ruleid: vygl.c.command-exec.glib-spawn-tainted
    g_spawn_command_line_sync(cmd, NULL, NULL, NULL, NULL);
}

void spawn_fixed(void)
{
    // ok: vygl.c.command-exec.glib-spawn-tainted
    g_spawn_command_line_sync("uptime", NULL, NULL, NULL, NULL);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
