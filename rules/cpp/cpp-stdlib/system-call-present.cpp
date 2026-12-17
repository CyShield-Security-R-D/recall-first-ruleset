#include <cstdlib>
#include <cstdio>

void cleanup() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    std::system("rm -rf /tmp/cache");
}

void list_dir() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    FILE *p = popen("ls -la", "r");
    (void)p;
}

void run_global() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    system("date");
}

void run_popen_underscore() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    FILE *p = _popen("dir", "r");
    (void)p;
}

void run_wsystem() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    _wsystem(L"dir");
}

void run_execvp(char **argv) {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    execvp("ls", argv);
}

void run_execlp() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    execlp("ls", "ls", "-la", (char *)0);
}

void run_winexec() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    WinExec("notepad.exe", 1);
}

void run_shellexecute(void *hwnd) {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    ShellExecuteA(hwnd, "open", "report.pdf", nullptr, nullptr, 1);
}

void run_glib() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    g_spawn_command_line_sync("ls -la", nullptr, nullptr, nullptr, nullptr);
}

void run_boost() {
    // ruleid: vygl.cpp.cpp-stdlib.system-call-present
    boost::process::system("git status");
}

bool shell_available() {
    // ok: vygl.cpp.cpp-stdlib.system-call-present
    return system(NULL) != 0;
}

void spawn_safe(char **argv) {
    // ok: vygl.cpp.cpp-stdlib.system-call-present
    execv("/bin/ls", argv);
}
