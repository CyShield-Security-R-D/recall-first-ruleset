#include <stdio.h>
#include <stdlib.h>
#include <windows.h>

void cp_argv(int argc, wchar_t **wargv)
{
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi = {0};
    // ruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    CreateProcessW(NULL, wargv[1], NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi);
}

void cp_built(int argc, wchar_t **wargv)
{
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi = {0};
    wchar_t cmd[1024];
    swprintf(cmd, 1024, L"convert.exe %s out.png", wargv[1]);
    // todoruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    CreateProcessW(NULL, cmd, NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi);
}

void winexec_env(void)
{
    char *cmd = getenv("LAUNCH");
    // ruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    WinExec(cmd, SW_SHOW);
}

void shellexec_argv(int argc, wchar_t **wargv)
{
    // ruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    ShellExecuteW(NULL, L"open", wargv[1], NULL, NULL, SW_SHOW);
}

void cp_as_user(int argc, wchar_t **wargv)
{
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi = {0};
    // ruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    CreateProcessAsUserW(NULL, NULL, wargv[1], NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi);
}

void shellexec_a(void)
{
    char *cmd = getenv("LAUNCH");
    // ruleid: vygl.c.command-exec.createprocess-tainted-cmdline
    ShellExecuteA(NULL, "open", cmd, NULL, NULL, SW_SHOW);
}

void cp_fixed(void)
{
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi = {0};
    // ok: vygl.c.command-exec.createprocess-tainted-cmdline
    CreateProcessW(L"C:\\Windows\\notepad.exe", NULL, NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi);
}

int main(void)
{
    return 0;
}
