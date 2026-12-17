#include <stdlib.h>
#include <string.h>

char *slice(size_t start, size_t end)
{
    // ruleid: vygl.c.integer-overflow.unsigned-subtraction-underflow
    return malloc(end - start);
}

void copy_tail(char *dst, const char *src, size_t total, size_t offset)
{
    // ruleid: vygl.c.integer-overflow.unsigned-subtraction-underflow
    memcpy(dst, src + offset, total - offset);
}

char *remaining(size_t cap, size_t used)
{
    // ruleid: vygl.c.integer-overflow.unsigned-subtraction-underflow
    return realloc(NULL, cap - used);
}

char *guarded(size_t end, size_t start)
{
    if (end >= start) {
        // ok: vygl.c.integer-overflow.unsigned-subtraction-underflow
        return malloc(end - start);
    }
    return NULL;
}

char *minus_header(size_t total)
{
    // ok: vygl.c.integer-overflow.unsigned-subtraction-underflow
    return malloc(total - sizeof(int));
}

int main(void) { return 0; }
