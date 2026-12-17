#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <wordexp.h>
#include <sys/socket.h>

void run_env_cmd(void)
{
    char *cmd = getenv("CMD");

    // ruleid: vygl.c.c-memory.system-popen-tainted
    system(cmd);
}

void run_env_directly(void)
{
    // ruleid: vygl.c.c-memory.system-popen-tainted
    system(getenv("CMD"));
}

void run_fixed_popen(void)
{
    // ok: vygl.c.c-memory.system-popen-tainted
    FILE *fp = popen("/bin/ls -la", "r");
    pclose(fp);
}

void run_input_cmd(void)
{
    char host[128];
    fgets(host, sizeof(host), stdin);

    // ruleid: vygl.c.c-memory.system-popen-tainted
    execlp(host, host, (char *)NULL);
}

void run_wordexp(void)
{
    char *cmd = getenv("PATTERN");
    wordexp_t p;
    // ruleid: vygl.c.c-memory.system-popen-tainted
    wordexp(cmd, &p, 0);
}

void run_popen_recv(int s)
{
    char buf[256];
    recv(s, buf, sizeof(buf), 0);
    // ruleid: vygl.c.c-memory.system-popen-tainted
    FILE *fp = popen(buf, "r");
    pclose(fp);
}

void run_fixed_cmd(void)
{
    // ok: vygl.c.c-memory.system-popen-tainted
    system("/usr/bin/uptime");
}

void run_validated(int argc, char **argv)
{
    char *args[] = {"/bin/ping", "-c1", "127.0.0.1", NULL};
    // ok: vygl.c.c-memory.system-popen-tainted
    execve("/bin/ping", args, NULL);
}

int main(int argc, char **argv)
{
    return 0;
}
