#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <unistd.h>

void copy_in(const char *src, char *dst)
{
    // ruleid: vygl.c.integer-overflow.size-narrowing-to-int
    int len = strlen(src);
    memcpy(dst, src, len);
}

void read_len(int fd, char *dst)
{
    // ruleid: vygl.c.integer-overflow.size-narrowing-to-int
    int n = read(fd, dst, 4096);
    (void)n;
}

void short_len(const char *src)
{
    // ruleid: vygl.c.integer-overflow.size-narrowing-to-int
    short len = strlen(src);
    (void)len;
}

void wide_len(const char *src, char *dst)
{
    // ok: vygl.c.integer-overflow.size-narrowing-to-int
    size_t len = strlen(src);
    memcpy(dst, src, len);
}

void zero(void)
{
    // ok: vygl.c.integer-overflow.size-narrowing-to-int
    int v = (int)0;
    (void)v;
}

int main(void) { return 0; }
