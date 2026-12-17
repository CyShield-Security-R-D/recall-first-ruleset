#include <cstring>
#include <string>
#include <iostream>
#include <httplib.h>

void copy_param(const httplib::Request &req, const char *src) {
    char dst[64];
    int len = std::stoi(req.get_param_value("len"));
    // ruleid: vygl.cpp.cpp-stdlib.memcpy-tainted-length
    memcpy(dst, src, len);
}

void move_stdin(const char *src) {
    char dst[128];
    size_t len;
    std::cin >> len;
    // ruleid: vygl.cpp.cpp-stdlib.memcpy-tainted-length
    std::memmove(dst, src, len);
}

void fill_buf() {
    char dst[32];
    int n = std::atoi(getenv("N"));
    // ruleid: vygl.cpp.cpp-stdlib.memcpy-tainted-length
    memset(dst, 0, n);
}

void copy_bounded(const char *src, size_t srclen) {
    char dst[64];
    size_t n = srclen < sizeof(dst) ? srclen : sizeof(dst);
    // ok: vygl.cpp.cpp-stdlib.memcpy-tainted-length
    memcpy(dst, src, n);
}

void copy_const(const char *src) {
    char dst[64];
    // ok: vygl.cpp.cpp-stdlib.memcpy-tainted-length
    memcpy(dst, src, sizeof(dst));
}
