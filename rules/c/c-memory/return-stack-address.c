#include <stdlib.h>
#include <string.h>

char *make_greeting_bad(void)
{
    char buf[64];
    strcpy(buf, "hello");

    // ruleid: vygl.c.c-memory.return-stack-address
    return buf;
}

int *counter_bad(void)
{
    int n = 0;

    // ruleid: vygl.c.c-memory.return-stack-address
    return &n;
}

char *make_greeting_heap(void)
{
    char *buf = malloc(64);
    if (buf)
        strcpy(buf, "hello");

    // ok: vygl.c.c-memory.return-stack-address
    return buf;
}

char *make_greeting_static(void)
{
    static char buf[64];
    strcpy(buf, "hello");

    // ok: vygl.c.c-memory.return-stack-address
    return buf;
}

int main(void)
{
    return 0;
}
