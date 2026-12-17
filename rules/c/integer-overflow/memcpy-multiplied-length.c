#include <stdlib.h>
#include <string.h>

void copy_rows(char *dst, const char *src, int rows, int cols)
{
    // ruleid: vygl.c.integer-overflow.memcpy-multiplied-length
    memcpy(dst, src, rows * cols);
}

void move_grid(char *dst, const char *src, int w, int h)
{
    // ruleid: vygl.c.integer-overflow.memcpy-multiplied-length
    memmove(dst, src, w * h);
}

void zero_matrix(char *dst, int n, int m)
{
    // ruleid: vygl.c.integer-overflow.memcpy-multiplied-length
    memset(dst, 0, n * m);
}

void copy_fixed(char *dst, const char *src)
{
    // ok: vygl.c.integer-overflow.memcpy-multiplied-length
    memcpy(dst, src, 16 * 4);
}

void copy_clamped(char *dst, const char *src, int rows, int cols)
{
    size_t total;
    if (__builtin_mul_overflow((size_t)rows, (size_t)cols, &total) || total > 4096)
        return;
    // ok: vygl.c.integer-overflow.memcpy-multiplied-length
    memcpy(dst, src, total);
}

int main(void) { return 0; }
