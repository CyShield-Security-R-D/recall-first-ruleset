#include <cstdlib>
#include <cstdio>
#include <iostream>
#include <string>
#include <spawn.h>
#include <unistd.h>

void exec_from_env() {
    std::string prog = std::getenv("HELPER");
    char *args[] = {(char *)prog.c_str(), nullptr};
    // ruleid: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    execv(prog.c_str(), args);
}

void exec_from_argv(char **argv) {
    std::string prog = argv[1];
    char *envp[] = {nullptr};
    char *args[] = {(char *)prog.c_str(), nullptr};
    // ruleid: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    execve(prog.c_str(), args, envp);
}

void exec_list_from_stdin() {
    std::string prog;
    std::getline(std::cin, prog);
    // ruleid: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    execl(prog.c_str(), "child", (char *)0);
}

void spawn_from_env() {
    std::string prog = std::getenv("HELPER");
    pid_t pid;
    char *args[] = {(char *)prog.c_str(), nullptr};
    char *envp[] = {nullptr};
    // ruleid: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    posix_spawn(&pid, prog.c_str(), nullptr, nullptr, args, envp);
}

void createprocess_from_argv(char **argv) {
    std::string app = argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    CreateProcessA(app.c_str(), nullptr, nullptr, nullptr, 0, 0, nullptr, nullptr, nullptr, nullptr);
}

void exec_constant() {
    char *args[] = {(char *)"ls", (char *)"-la", nullptr};
    // ok: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    execv("/bin/ls", args);
}

void spawn_allowlisted(const std::string &id) {
    pid_t pid;
    const char *prog = (id == "backup") ? "/usr/bin/backup" : "/usr/bin/restore";
    char *args[] = {(char *)prog, nullptr};
    char *envp[] = {nullptr};
    // ok: vygl.cpp.cpp-stdlib.tainted-exec-program-path
    posix_spawn(&pid, prog, nullptr, nullptr, args, envp);
}
