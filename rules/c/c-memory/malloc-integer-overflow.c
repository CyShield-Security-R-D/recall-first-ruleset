#include <stdlib.h>
#include <stdio.h>

struct item { int id; char name[16]; };

void *alloc_array(int count, int width)
{
    // ruleid: vygl.c.c-memory.malloc-integer-overflow
    char *buf = malloc(count * width);
    return buf;
}

void *alloc_with_header(int n)
{
    // ruleid: vygl.c.c-memory.malloc-integer-overflow
    char *buf = malloc(n + 8);
    return buf;
}

void *grow(void *p, int count, int width)
{
    // ruleid: vygl.c.c-memory.malloc-integer-overflow
    return realloc(p, count * width);
}

void *alloc_calloc(int count)
{
    // calloc internally checks count*size for overflow
    // ok: vygl.c.c-memory.malloc-integer-overflow
    return calloc(count, sizeof(struct item));
}

void *alloc_checked(int count)
{
    size_t total;
    if (__builtin_mul_overflow((size_t)count, sizeof(struct item), &total))
        return NULL;
    // ok: vygl.c.c-memory.malloc-integer-overflow
    return malloc(total);
}

int main(void)
{
    return 0;
}
