#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <unistd.h>

void read_scanf() {
    char *fmt = getenv("FMT");
    char buf[64];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    scanf(fmt, buf);
}

void read_sscanf(char **argv) {
    char *fmt = argv[1];
    char buf[64];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    sscanf("input", fmt, buf);
}

void read_fscanf(FILE *fp) {
    char *fmt = getenv("FMT");
    int x;
    // ruleid: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    fscanf(fp, fmt, &x);
}

void read_sscanf_argv(char **argv) {
    std::string fmt = argv[2];
    char buf[64];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    sscanf("input", fmt.c_str(), buf);
}

void read_stdin_fmt() {
    std::string fmt;
    std::getline(std::cin, fmt);
    char buf[64];
    // ruleid: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    scanf(fmt.c_str(), buf);
}

void read_safe() {
    char buf[64];
    // ok: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    scanf("%63s", buf);
}

void read_safe_sscanf(char **argv) {
    int x;
    // ok: vygl.cpp.cpp-stdlib.tainted-scanf-format-string
    sscanf(argv[1], "%d", &x);
}
