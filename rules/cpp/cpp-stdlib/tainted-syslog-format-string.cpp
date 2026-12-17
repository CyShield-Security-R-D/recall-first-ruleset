#include <cstdlib>
#include <iostream>
#include <string>
#include <syslog.h>
#include <err.h>
#include <unistd.h>

void log_syslog() {
    std::string line;
    std::getline(std::cin, line);
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    syslog(LOG_INFO, line.c_str());
}

void log_syslog_env() {
    char *m = getenv("MSG");
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    syslog(LOG_ERR, m);
}

void log_err(char **argv) {
    char *m = argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    err(1, m);
}

void log_errx(char **argv) {
    std::string m = argv[2];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    errx(1, m.c_str());
}

void log_warn() {
    char *m = getenv("WARN");
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    warn(m);
}

void log_warnx(char **argv) {
    // ruleid: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    warnx(argv[3]);
}

void log_syslog_safe() {
    char *m = getenv("MSG");
    // ok: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    syslog(LOG_INFO, "%s", m);
}

void log_warn_safe(char **argv) {
    // ok: vygl.cpp.cpp-stdlib.tainted-syslog-format-string
    warnx("static warning message");
}
