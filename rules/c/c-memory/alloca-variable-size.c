#include <alloca.h>
#include <stdlib.h>
#include <string.h>

void scratch_bad(int n)
{
    // ruleid: vygl.c.c-memory.alloca-variable-size
    char *buf = alloca(n);
    memset(buf, 0, n);
}

void scratch_bad_arg(const char *user)
{
    size_t len = strlen(user);
    // ruleid: vygl.c.c-memory.alloca-variable-size
    char *buf = alloca(len + 1);
    strcpy(buf, user);
}

void scratch_fixed(void)
{
    // ok: vygl.c.c-memory.alloca-variable-size
    char *buf = alloca(256);
    memset(buf, 0, 256);
}

void scratch_heap(int n)
{
    char *buf = malloc(n);
    if (!buf)
        return;
    memset(buf, 0, n);
    free(buf);
}

int main(void)
{
    return 0;
}
