#include <cstdlib>
#include <cstdio>
#include <iostream>
#include <string>
#include <vector>
#include <QProcess>

void run_from_env() {
    std::string host = std::getenv("TARGET_HOST");
    std::string cmd = "ping -c 1 " + host;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    std::system(cmd.c_str());
}

void run_from_argv(int argc, char **argv) {
    std::string name = argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    system(("rm -rf /tmp/" + name).c_str());
}

void run_from_stdin() {
    std::string line;
    std::getline(std::cin, line);
    std::string cmd = "echo " + line;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    popen(cmd.c_str(), "r");
}

void run_popen_underscore() {
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    std::string cmd = std::string("type ") + buf;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    _popen(cmd.c_str(), "r");
}

void run_wsystem() {
    std::string v = std::getenv("CMD");
    std::string cmd = "do " + v;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    _wsystem(cmd.c_str());
}

void run_execvp(char **argv) {
    std::string prog = argv[2];
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    execvp(prog.c_str(), argv);
}

void run_execlp() {
    std::string prog = std::getenv("TOOL");
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    execlp(prog.c_str(), "tool", (char *)0);
}

void run_winexec() {
    char buf[256];
    fgets(buf, sizeof(buf), stdin);
    std::string cmd = std::string("notepad ") + buf;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    WinExec(cmd.c_str(), 1);
}

void run_shellexecute(void *hwnd) {
    std::string file = std::getenv("FILE");
    std::string cmd = "open " + file;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    ShellExecuteA(hwnd, "open", cmd.c_str(), nullptr, nullptr, 1);
}

void run_createprocess(char **argv) {
    std::string name = argv[1];
    std::string cmd = "app.exe --name " + name;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    CreateProcessA(nullptr, (char *)cmd.c_str(), nullptr, nullptr, 0, 0, nullptr, nullptr, nullptr, nullptr);
}

void run_glib() {
    std::string v = std::getenv("ARG");
    std::string cmd = "ls " + v;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    g_spawn_command_line_sync(cmd.c_str(), nullptr, nullptr, nullptr, nullptr);
}

void run_boost() {
    std::string v = std::getenv("ARG");
    std::string cmd = "git " + v;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    boost::process::system(cmd);
}

void run_qprocess() {
    QProcess p;
    std::string v = std::getenv("ARG");
    std::string cmd = "sh -c " + v;
    // ruleid: vygl.cpp.cpp-stdlib.system-command-injection
    p.startCommand(QString::fromStdString(cmd));
}

void run_constant() {
    // ok: vygl.cpp.cpp-stdlib.system-command-injection
    std::system("ls -la /var/log");
}

void run_validated(const std::string &id) {
    static const std::string allowed[] = {"start", "stop"};
    for (const auto &a : allowed) {
        if (id == a) {
            // ok: vygl.cpp.cpp-stdlib.system-command-injection
            std::system(("service do " + a).c_str());
        }
    }
}

void run_numeric_sanitized() {
    std::string raw = std::getenv("N");
    int n = std::stoi(raw);
    std::string cmd = "sleep " + std::to_string(n);
    // ok: vygl.cpp.cpp-stdlib.system-command-injection
    std::system(cmd.c_str());
}

// A non-argv container subscript is not a CLI source (the old catch-all
// `$ARGV[$I]` used to flag this).
void run_from_config_vec() {
    std::vector<std::string> commands = {"ls -la", "df -h"};
    // ok: vygl.cpp.cpp-stdlib.system-command-injection
    std::system(commands[0].c_str());
}
