#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <alloca.h>

void *from_atoi(const char *arg)
{
    int n = atoi(arg);
    // ruleid: vygl.c.integer-overflow.malloc-mul-tainted
    return malloc(n * 16);
}

void *from_strtol(const char *arg)
{
    long n = strtol(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.malloc-mul-tainted
    return malloc(n * sizeof(int));
}

void *from_read(const char *arg)
{
    long count = strtoul(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.malloc-mul-tainted
    return realloc(NULL, count * 8);
}

void *from_env(void)
{
    int n = atoi(getenv("COUNT"));
    // ruleid: vygl.c.integer-overflow.malloc-mul-tainted
    char *p = alloca(n * 32);
    return p;
}

void *constant_size(void)
{
    // ok: vygl.c.integer-overflow.malloc-mul-tainted
    return malloc(64 * 4);
}

void *clamped(const char *arg)
{
    int n = atoi(arg);
    int safe = n > 1024 ? 1024 : n;
    // ok: vygl.c.integer-overflow.malloc-mul-tainted
    return malloc(safe * 16);
}

int main(void) { return 0; }
