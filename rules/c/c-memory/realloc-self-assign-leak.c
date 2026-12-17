#include <stdlib.h>

int grow_bad(char **out, size_t newsz)
{
    char *p = *out;

    // ruleid: vygl.c.c-memory.realloc-self-assign-leak
    p = realloc(p, newsz);
    if (!p)
        return -1;
    *out = p;
    return 0;
}

int grow_good(char **out, size_t newsz)
{
    char *tmp = realloc(*out, newsz);
    if (!tmp)
        return -1;

    // ok: vygl.c.c-memory.realloc-self-assign-leak
    *out = tmp;
    return 0;
}

int main(void)
{
    return 0;
}
