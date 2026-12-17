#include <string.h>
#include <stdio.h>

void copy_no_term(const char *src)
{
    char dst[32];

    // ruleid: vygl.c.c-memory.strncpy-missing-nul
    strncpy(dst, src, sizeof(dst));
    printf("%s\n", dst);
}

void copy_terminated(const char *src)
{
    char dst[32];

    // ok: vygl.c.c-memory.strncpy-missing-nul
    strncpy(dst, src, sizeof(dst));
    dst[sizeof(dst) - 1] = '\0';
    printf("%s\n", dst);
}

void copy_with_strlcpy(const char *src)
{
    char dst[32];

    // ok: vygl.c.c-memory.strncpy-missing-nul
    strlcpy(dst, src, sizeof(dst));
    printf("%s\n", dst);
}

int main(void)
{
    return 0;
}
