#include <stdlib.h>
#include <stdio.h>

char *with_nul(const char *arg)
{
    long len = strtoul(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.malloc-add-tainted
    return malloc(len + 1);
}

char *with_header(const char *arg)
{
    int len = atoi(arg);
    // ruleid: vygl.c.integer-overflow.malloc-add-tainted
    return realloc(NULL, len + 64);
}

char *from_env(void)
{
    long len = strtol(getenv("LEN"), NULL, 10);
    // ruleid: vygl.c.integer-overflow.malloc-add-tainted
    return malloc(len + 8);
}

char *clamped(const char *arg)
{
    int len = atoi(arg);
    int safe = len > 4096 ? 4096 : len;
    // ok: vygl.c.integer-overflow.malloc-add-tainted
    return malloc(safe + 1);
}

char *constant(void)
{
    // ok: vygl.c.integer-overflow.malloc-add-tainted
    return malloc(128 + 1);
}

int main(void) { return 0; }
