#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <wordexp.h>
#include <sys/socket.h>

void we_env(void)
{
    char *pat = getenv("GLOB");
    wordexp_t p;
    // ruleid: vygl.c.command-exec.wordexp-tainted
    wordexp(pat, &p, 0);
}

void we_argv(int argc, char **argv)
{
    wordexp_t p;
    // ruleid: vygl.c.command-exec.wordexp-tainted
    wordexp(argv[1], &p, WRDE_NOCMD);
}

void we_stdin(void)
{
    char line[256];
    fgets(line, sizeof(line), stdin);
    wordexp_t p;
    // ruleid: vygl.c.command-exec.wordexp-tainted
    wordexp(line, &p, 0);
}

void we_recv(int s)
{
    char buf[256];
    recv(s, buf, sizeof(buf), 0);
    wordexp_t p;
    // ruleid: vygl.c.command-exec.wordexp-tainted
    wordexp(buf, &p, 0);
}

void we_aliased(int argc, char **argv)
{
    char *pat = argv[1];
    wordexp_t p;
    // ruleid: vygl.c.command-exec.wordexp-tainted
    wordexp(pat, &p, 0);
}

void we_safe(void)
{
    wordexp_t p;
    // ok: vygl.c.command-exec.wordexp-tainted
    wordexp("/etc/*.conf", &p, WRDE_NOCMD);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
