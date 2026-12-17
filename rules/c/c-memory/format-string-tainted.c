#include <stdio.h>
#include <stdlib.h>
#include <syslog.h>
#include <unistd.h>
#include <glib.h>

void log_env(void)
{
    char *user = getenv("USER_MSG");

    // ruleid: vygl.c.c-memory.format-string-tainted
    printf(user);
}

void log_arg(int argc, char **argv)
{
    // ruleid: vygl.c.c-memory.format-string-tainted
    syslog(LOG_INFO, argv[1]);
}

void log_input(void)
{
    char buf[256];
    fgets(buf, sizeof(buf), stdin);

    // ruleid: vygl.c.c-memory.format-string-tainted
    fprintf(stderr, buf);
}

void log_read(int fd)
{
    char buf[256];
    read(fd, buf, sizeof(buf));

    // ruleid: vygl.c.c-memory.format-string-tainted
    printf(buf);
}

void log_recv(int sock)
{
    char buf[256];
    recv(sock, buf, sizeof(buf), 0);

    // ruleid: vygl.c.c-memory.format-string-tainted
    snprintf(out, sizeof(out), buf);
}

void log_env_glib(void)
{
    char *user = getenv("USER_MSG");

    // ruleid: vygl.c.c-memory.format-string-tainted
    g_warning(user);
}

void log_env_asprintf(void)
{
    char *user = getenv("USER_MSG");
    char *out;

    // ruleid: vygl.c.c-memory.format-string-tainted
    asprintf(&out, user);
}

void log_safe(void)
{
    char *user = getenv("USER_MSG");

    // ok: vygl.c.c-memory.format-string-tainted
    printf("%s", user);
}

void log_arg_safe(int argc, char **argv)
{
    // ok: vygl.c.c-memory.format-string-tainted
    syslog(LOG_INFO, "%s", argv[1]);
}

int main(int argc, char **argv)
{
    return 0;
}
