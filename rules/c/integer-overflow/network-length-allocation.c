#include <stdlib.h>
#include <string.h>
#include <arpa/inet.h>

char *alloc_from_wire(const unsigned int *hdr)
{
    unsigned int len = ntohl(hdr[0]);
    // ruleid: vygl.c.integer-overflow.network-length-allocation
    return malloc(len * 4);
}

void copy_from_wire(char *dst, const char *src, const unsigned short *hdr)
{
    unsigned short len = ntohs(hdr[0]);
    // ruleid: vygl.c.integer-overflow.network-length-allocation
    memcpy(dst, src, len);
}

char *grow_from_wire(void *p, const unsigned int *hdr)
{
    unsigned int len = be32toh(hdr[0]);
    // ruleid: vygl.c.integer-overflow.network-length-allocation
    return realloc(p, len);
}

char *alloc_clamped(const unsigned int *hdr)
{
    unsigned int len = ntohl(hdr[0]);
    unsigned int safe = len > 65536 ? 65536 : len;
    // ok: vygl.c.integer-overflow.network-length-allocation
    return malloc(safe);
}

char *alloc_fixed(void)
{
    // ok: vygl.c.integer-overflow.network-length-allocation
    return malloc(1024);
}

int main(void) { return 0; }
