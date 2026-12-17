#include <cstring>

void copy_srclen(char *dst, const char *src) {
    // ruleid: vygl.cpp.cpp-stdlib.strncpy-no-null-termination
    strncpy(dst, src, strlen(src));
}

void copy_fullsize(const char *src) {
    char dst[32];
    // ruleid: vygl.cpp.cpp-stdlib.strncpy-no-null-termination
    strncpy(dst, src, sizeof(dst));
}

void concat_srclen(char *dst, const char *src) {
    // ruleid: vygl.cpp.cpp-stdlib.strncpy-no-null-termination
    strncat(dst, src, strlen(src));
}

void copy_safe(const char *src) {
    char dst[32];
    // ok: vygl.cpp.cpp-stdlib.strncpy-no-null-termination
    strncpy(dst, src, sizeof(dst) - 1);
    dst[sizeof(dst) - 1] = '\0';
}
