#include <stdlib.h>
#include <string.h>
#include <stdio.h>

void fill_unchecked(int n)
{
    // ruleid: vygl.c.c-memory.unchecked-malloc-deref
    char *p = malloc(n);
    memset(p, 0, n);
}

void copy_unchecked(const char *src, int n)
{
    // ruleid: vygl.c.c-memory.unchecked-malloc-deref
    char *p = malloc(n);
    memcpy(p, src, n);
}

void index_unchecked(int n)
{
    // ruleid: vygl.c.c-memory.unchecked-malloc-deref
    int *p = malloc(n * sizeof(int));
    p[0] = 1;
}

void fill_checked(int n)
{
    // ok: vygl.c.c-memory.unchecked-malloc-deref
    char *p = malloc(n);
    if (!p)
        return;
    memset(p, 0, n);
}

void copy_checked(const char *src, int n)
{
    // ok: vygl.c.c-memory.unchecked-malloc-deref
    char *p = malloc(n);
    if (p == NULL)
        return;
    memcpy(p, src, n);
}

int main(void)
{
    return 0;
}
