#include <stdio.h>
#include <stdlib.h>

void read_records(FILE *fp, char *buf, int count, int width)
{
    // ruleid: vygl.c.integer-overflow.fread-fwrite-multiplied-size
    fread(buf, count * width, 1, fp);
}

void read_bytes(FILE *fp, char *buf, int count, int width)
{
    // ruleid: vygl.c.integer-overflow.fread-fwrite-multiplied-size
    fread(buf, 1, count * width, fp);
}

void write_records(FILE *fp, const char *buf, int count, int width)
{
    // ruleid: vygl.c.integer-overflow.fread-fwrite-multiplied-size
    fwrite(buf, count * width, 1, fp);
}

void read_proper(FILE *fp, char *buf, int count)
{
    // ok: vygl.c.integer-overflow.fread-fwrite-multiplied-size
    fread(buf, sizeof(int), count, fp);
}

void read_fixed(FILE *fp, char *buf)
{
    // ok: vygl.c.integer-overflow.fread-fwrite-multiplied-size
    fread(buf, 1, 256, fp);
}

int main(void) { return 0; }
