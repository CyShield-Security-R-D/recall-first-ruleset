#include <stdlib.h>
#include <stdio.h>

void fill_from_arg(const char *arg)
{
    int buf[64];
    int i;
    // ruleid: vygl.c.integer-overflow.loop-bound-from-untrusted
    int n = atoi(arg);
    for (i = 0; i < n; i++) { buf[i] = i; }
    (void)buf;
}

void fill_from_strtol(const char *arg)
{
    char data[128];
    int i;
    // ruleid: vygl.c.integer-overflow.loop-bound-from-untrusted
    long n = strtol(arg, NULL, 10);
    for (i = 0; i < n; i++) { data[i] = 0; }
    (void)data;
}

void fill_bounded(void)
{
    int buf[64];
    int i;
    // ok: vygl.c.integer-overflow.loop-bound-from-untrusted
    int n = sizeof(buf) / sizeof(buf[0]);
    for (i = 0; i < n; i++) { buf[i] = i; }
    (void)buf;
}

int main(void) { return 0; }
