#include <stdlib.h>
#include <string.h>
#include <stdio.h>

void zero_buffer_bad(int n)
{
    char *buf = malloc(n);

    // ruleid: vygl.c.c-memory.sizeof-pointer-misuse
    memset(buf, 0, sizeof(buf));
}

void copy_buffer_bad(const char *src, int n)
{
    char *buf = malloc(n);

    // ruleid: vygl.c.c-memory.sizeof-pointer-misuse
    memcpy(buf, src, sizeof(buf));
}

void zero_buffer_good(int n)
{
    char *buf = malloc(n);
    if (!buf)
        return;

    // ok: vygl.c.c-memory.sizeof-pointer-misuse
    memset(buf, 0, n);
}

void zero_array_good(void)
{
    char arr[64];

    // ok: vygl.c.c-memory.sizeof-pointer-misuse
    memset(arr, 0, sizeof(arr));
}

int main(void)
{
    return 0;
}
