#include <stdio.h>

void read_line(void)
{
    char buf[64];

    // ruleid: vygl.c.c-memory.gets-scanf-unbounded
    gets(buf);
}

void read_name(void)
{
    char name[32];

    // ruleid: vygl.c.c-memory.gets-scanf-unbounded
    scanf("%s", name);
}

void parse_pair(const char *line)
{
    char key[32], val[32];

    // ruleid: vygl.c.c-memory.gets-scanf-unbounded
    sscanf(line, "%s %s", key, val);
}

void read_line_safe(void)
{
    char buf[64];

    // ok: vygl.c.c-memory.gets-scanf-unbounded
    fgets(buf, sizeof(buf), stdin);
}

void read_name_safe(void)
{
    char name[32];

    // ok: vygl.c.c-memory.gets-scanf-unbounded
    scanf("%31s", name);
}

int main(void)
{
    return 0;
}
