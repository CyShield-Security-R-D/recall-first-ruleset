#include <stdlib.h>
#include <stdio.h>

char *grow_buffer(int count, int width)
{
    size_t sz = count * width;
    // ruleid: vygl.c.integer-overflow.size-arithmetic-before-alloc
    char *p = malloc(sz);
    return p;
}

char *with_header(int len)
{
    size_t sz = len + 64;
    // ruleid: vygl.c.integer-overflow.size-arithmetic-before-alloc
    return realloc(NULL, sz);
}

char *scaled(int n)
{
    size_t sz = n;
    sz *= 4;
    // ruleid: vygl.c.integer-overflow.size-arithmetic-before-alloc
    return malloc(sz);
}

char *checked(int count, int width)
{
    size_t sz;
    if (__builtin_mul_overflow((size_t)count, (size_t)width, &sz))
        return NULL;
    // ok: vygl.c.integer-overflow.size-arithmetic-before-alloc
    return malloc(sz);
}

char *fixed(void)
{
    size_t sz = sizeof(int);
    // ok: vygl.c.integer-overflow.size-arithmetic-before-alloc
    return malloc(sz);
}

int main(void) { return 0; }
