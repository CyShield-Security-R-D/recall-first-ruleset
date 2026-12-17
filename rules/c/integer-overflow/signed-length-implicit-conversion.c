#include <stdlib.h>
#include <string.h>
#include <stdio.h>

void copy_n(const char *arg, char *dst, const char *src)
{
    int len = atoi(arg);
    // ruleid: vygl.c.integer-overflow.signed-length-implicit-conversion
    memcpy(dst, src, len);
}

void move_n(const char *arg, char *dst, const char *src)
{
    long len = strtol(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.signed-length-implicit-conversion
    memmove(dst, src, len);
}

void fill_n(const char *arg, char *dst)
{
    long len = atol(arg);
    // ruleid: vygl.c.integer-overflow.signed-length-implicit-conversion
    memset(dst, 0, len);
}

void clamped(const char *arg, char *dst, const char *src)
{
    int len = atoi(arg);
    size_t safe = len > 256 ? 256 : len;
    // ok: vygl.c.integer-overflow.signed-length-implicit-conversion
    memcpy(dst, src, safe);
}

void constant(char *dst, const char *src)
{
    // ok: vygl.c.integer-overflow.signed-length-implicit-conversion
    memcpy(dst, src, 16);
}

int main(void) { return 0; }
