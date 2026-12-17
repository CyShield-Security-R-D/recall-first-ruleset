#include <stdlib.h>
#include <stdio.h>

static int table[256];

int read_entry(const char *arg)
{
    int idx = atoi(arg);
    // ruleid: vygl.c.integer-overflow.array-index-from-strtol
    return table[idx];
}

void write_entry(const char *arg, int val)
{
    long idx = strtol(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.array-index-from-strtol
    table[idx] = val;
}

int read_unsigned(const char *arg)
{
    unsigned long idx = strtoul(arg, NULL, 10);
    // ruleid: vygl.c.integer-overflow.array-index-from-strtol
    return table[idx];
}

int wrapped(const char *arg)
{
    int idx = atoi(arg) % 256;
    // ok: vygl.c.integer-overflow.array-index-from-strtol
    return table[idx];
}

int fixed_index(void)
{
    // ok: vygl.c.integer-overflow.array-index-from-strtol
    return table[0];
}

int main(void) { return 0; }
