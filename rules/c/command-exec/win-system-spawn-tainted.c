#include <stdio.h>
#include <stdlib.h>
#include <process.h>
#include <wchar.h>

void wsystem_argv(int argc, wchar_t **wargv)
{
    // ruleid: vygl.c.command-exec.win-system-spawn-tainted
    _wsystem(wargv[1]);
}

void wsystem_env(void)
{
    wchar_t *cmd = _wgetenv(L"USER_CMD");
    // ruleid: vygl.c.command-exec.win-system-spawn-tainted
    _wsystem(cmd);
}

void wspawn_built(int argc, wchar_t **wargv)
{
    wchar_t cmd[512];
    swprintf(cmd, 512, L"C:\\tools\\%s.exe", wargv[1]);
    // todoruleid: vygl.c.command-exec.win-system-spawn-tainted
    _wspawnl(_P_WAIT, cmd, cmd, NULL);
}

void spawnlp_env(void)
{
    char *prog = getenv("HELPER");
    // ruleid: vygl.c.command-exec.win-system-spawn-tainted
    _spawnlp(_P_WAIT, prog, prog, NULL);
}

void spawnv_argv(int argc, char **argv)
{
    char *args[] = {argv[1], NULL};
    // ruleid: vygl.c.command-exec.win-system-spawn-tainted
    _spawnvp(_P_WAIT, argv[1], args);
}

void execvp_env(void)
{
    char *prog = getenv("HELPER");
    char *args[] = {prog, NULL};
    // ruleid: vygl.c.command-exec.win-system-spawn-tainted
    _execvp(prog, args);
}

void wsystem_fixed(void)
{
    // ok: vygl.c.command-exec.win-system-spawn-tainted
    _wsystem(L"defrag.exe C:");
}

int main(void)
{
    return 0;
}
