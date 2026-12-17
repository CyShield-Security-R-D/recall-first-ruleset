#include <stdlib.h>

void cleanup_bad(int err)
{
    char *buf = malloc(128);

    // ruleid: vygl.c.c-memory.double-free-conditional
    free(buf);

    if (err)
        return;

    free(buf);
}

void cleanup_nulled(void)
{
    char *buf = malloc(128);

    // ok: vygl.c.c-memory.double-free-conditional
    free(buf);
    buf = NULL;

    free(buf);
}

void cleanup_reassigned(void)
{
    char *buf = malloc(128);
    // ok: vygl.c.c-memory.double-free-conditional
    free(buf);
    buf = malloc(64);

    free(buf);
}

int main(void)
{
    return 0;
}
