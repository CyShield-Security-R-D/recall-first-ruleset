#include <stdlib.h>

char *alloc_pages(int n)
{
    // ruleid: vygl.c.integer-overflow.shift-overflow-allocation
    return malloc(n << 12);
}

char *grow_pow2(void *p, int count, int shift)
{
    // ruleid: vygl.c.integer-overflow.shift-overflow-allocation
    return realloc(p, count << shift);
}

void *alloc_blocks(int n)
{
    // ruleid: vygl.c.integer-overflow.shift-overflow-allocation
    return calloc(n << 4, 8);
}

char *fixed_alloc(void)
{
    // ok: vygl.c.integer-overflow.shift-overflow-allocation
    return malloc(4096);
}

char *checked(int n)
{
    if (n > (1 << 16))
        return NULL;
    // ok: vygl.c.integer-overflow.shift-overflow-allocation
    return malloc((size_t)n * 4096);
}

int main(void) { return 0; }
