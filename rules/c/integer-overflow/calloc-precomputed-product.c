#include <stdlib.h>

struct rec { int id; char buf[32]; };

void *header_plus_body(int n)
{
    // ruleid: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(1, n * sizeof(struct rec));
}

void *count_product(int rows, int cols)
{
    // ruleid: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(rows * cols, sizeof(int));
}

void *added_size(int n)
{
    // ruleid: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(1, n + 16);
}

void *double_product(int rows, int cols)
{
    // ruleid: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(rows * cols, 4 * 8);
}

void *proper_calloc(int n)
{
    // ok: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(n, sizeof(struct rec));
}

void *single_struct(void)
{
    // ok: vygl.c.integer-overflow.calloc-precomputed-product
    return calloc(1, sizeof(struct rec));
}

int main(void) { return 0; }
