#include <stdlib.h>
#include <alloca.h>
#include <string.h>

void from_argv(char **argv)
{
    int n = atoi(argv[1]);
    // ruleid: vygl.c.integer-overflow.alloca-tainted-size
    char *buf = alloca(n);
    memset(buf, 0, n);
}

void from_env(void)
{
    long n = strtol(getenv("SZ"), NULL, 10);
    // ruleid: vygl.c.integer-overflow.alloca-tainted-size
    char *buf = __builtin_alloca(n);
    (void)buf;
}

void clamped(char **argv)
{
    int n = atoi(argv[1]);
    int safe = n > 256 ? 256 : n;
    // ok: vygl.c.integer-overflow.alloca-tainted-size
    char *buf = alloca(safe);
    (void)buf;
}

void fixed(void)
{
    // ok: vygl.c.integer-overflow.alloca-tainted-size
    char *buf = alloca(128);
    (void)buf;
}

int main(int argc, char **argv) { (void)argc; from_argv(argv); return 0; }
