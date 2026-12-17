#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define DSTSIZE 64

void copy_from_socket(int sockfd)
{
    char dst[DSTSIZE];
    char src[1024];
    int n = recv(sockfd, src, sizeof(src), 0);

    // ruleid: vygl.c.c-memory.memcpy-tainted-length
    memcpy(dst, src, n);
}

void copy_from_arg(int argc, char **argv)
{
    char dst[DSTSIZE];
    char src[1024];
    int n = atoi(argv[1]);

    // ruleid: vygl.c.c-memory.memcpy-tainted-length
    memmove(dst, src, n);
}

void copy_clamped(int sockfd)
{
    char dst[DSTSIZE];
    char src[1024];
    int n = recv(sockfd, src, sizeof(src), 0);
    if (n < 0)
        return;
    size_t safe = (size_t)n < sizeof(dst) ? (size_t)n : sizeof(dst);

    // ok: vygl.c.c-memory.memcpy-tainted-length
    memcpy(dst, src, safe);
}

void copy_fixed(char *src)
{
    char dst[DSTSIZE];

    // ok: vygl.c.c-memory.memcpy-tainted-length
    memcpy(dst, src, sizeof(dst));
}

int main(void)
{
    return 0;
}
