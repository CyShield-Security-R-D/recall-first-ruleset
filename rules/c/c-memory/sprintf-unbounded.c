#include <stdio.h>
#include <stdarg.h>

void build_path(const char *user)
{
    char path[64];

    // ruleid: vygl.c.c-memory.sprintf-unbounded
    sprintf(path, "/home/%s/.config", user);
}

void build_log(const char *fmt, ...)
{
    char line[128];
    va_list ap;
    va_start(ap, fmt);

    // ruleid: vygl.c.c-memory.sprintf-unbounded
    vsprintf(line, fmt, ap);
    va_end(ap);
}

void build_path_safe(const char *user)
{
    char path[64];

    // ok: vygl.c.c-memory.sprintf-unbounded
    snprintf(path, sizeof(path), "/home/%s/.config", user);
}

void build_log_safe(const char *fmt, ...)
{
    char line[128];
    va_list ap;
    va_start(ap, fmt);

    // ok: vygl.c.c-memory.sprintf-unbounded
    vsnprintf(line, sizeof(line), fmt, ap);
    va_end(ap);
}

int main(void)
{
    return 0;
}
