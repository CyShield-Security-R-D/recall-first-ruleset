#include <cstring>
#include <cstdio>
#include <string>

void copy_name(const char *src) {
    char buf[16];
    // ruleid: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    strcpy(buf, src);
}

void append_path(char *dst, const char *src) {
    // ruleid: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    strcat(dst, src);
}

void format_into(const char *user) {
    char out[32];
    // ruleid: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    sprintf(out, "hello %s", user);
}

void read_line() {
    char line[64];
    // ruleid: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    gets(line);
}

void read_word() {
    char word[64];
    // ruleid: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    scanf("%s", word);
}

void safe_copy(const char *src) {
    char buf[16];
    // ok: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    snprintf(buf, sizeof(buf), "%s", src);
}

std::string safe_string(const std::string &src) {
    // ok: vygl.cpp.cpp-stdlib.unsafe-c-string-functions
    return "hello " + src;
}
