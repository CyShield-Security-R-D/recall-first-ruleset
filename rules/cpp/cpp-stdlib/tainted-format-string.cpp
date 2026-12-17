#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <syslog.h>
#include <string>
#include <wchar.h>
#include <unistd.h>

void log_env() {
    const char *user = std::getenv("USER");
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    printf(user);
}

void log_argv(int argc, char **argv) {
    std::string msg = argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    fprintf(stderr, msg.c_str());
}

void log_sprintf(char **argv) {
    char buf[256];
    const char *t = argv[2];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    sprintf(buf, t);
}

void log_snprintf(char **argv) {
    char buf[256];
    std::string t = argv[3];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    snprintf(buf, sizeof(buf), t.c_str());
}

void log_dprintf() {
    char *env = getenv("MSG");
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    dprintf(1, env);
}

void log_asprintf() {
    char *out = nullptr;
    char *env = getenv("MSG");
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    asprintf(&out, env);
}

void log_stdin() {
    std::string line;
    std::getline(std::cin, line);
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    printf(line.c_str());
}

void log_read(int fd) {
    char buf[512];
    read(fd, buf, sizeof(buf));
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    fprintf(stderr, buf);
}

void log_wide() {
    char *env = getenv("WMSG");
    wchar_t wbuf[256];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    swprintf(wbuf, 256, (const wchar_t *)env);
}

void log_concat(char **argv) {
    std::string msg = std::string("prefix: ") + argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-format-string
    printf(msg.c_str());
}

void log_safe() {
    const char *user = std::getenv("USER");
    // ok: vygl.cpp.cpp-stdlib.tainted-format-string
    printf("%s", user);
}

void log_constant() {
    // ok: vygl.cpp.cpp-stdlib.tainted-format-string
    printf("server started\n");
}

void log_safe_fprintf(char **argv) {
    // ok: vygl.cpp.cpp-stdlib.tainted-format-string
    fprintf(stderr, "%s", argv[1]);
}
