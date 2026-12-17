#include <stdlib.h>
#include <string.h>

char *alloc_cast(int n)
{
    // ruleid: vygl.c.integer-overflow.cast-signed-to-size-t
    return malloc((size_t)n);
}

char *alloc_unsigned(int n)
{
    // ruleid: vygl.c.integer-overflow.cast-signed-to-size-t
    return malloc((unsigned)n);
}

void copy_cast(char *dst, const char *src, int len)
{
    // ruleid: vygl.c.integer-overflow.cast-signed-to-size-t
    memcpy(dst, src, (size_t)len);
}

char *constant_cast(void)
{
    // ok: vygl.c.integer-overflow.cast-signed-to-size-t
    return malloc((size_t)4096);
}

char *sizeof_cast(void)
{
    // ok: vygl.c.integer-overflow.cast-signed-to-size-t
    return malloc((size_t)sizeof(int));
}

int main(void) { return 0; }
