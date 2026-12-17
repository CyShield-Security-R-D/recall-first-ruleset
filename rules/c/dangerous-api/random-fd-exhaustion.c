#include <fcntl.h>
#include <stdint.h>
#include <sys/random.h>
#include <unistd.h>

void new_session_id(uint8_t id[16])
{
    int rng = open("/dev/urandom", O_RDONLY);
    // ruleid: vygl.c.dangerous-api.random-fd-exhaustion
    read(rng, id, 16);
    close(rng);
}

uint64_t roll_nonce(void)
{
    uint64_t nonce = 0;
    int rng;
    rng = open("/dev/random", O_RDONLY | O_CLOEXEC);
    if (rng < 0)
        return 0;
    // ruleid: vygl.c.dangerous-api.random-fd-exhaustion
    read(rng, &nonce, sizeof nonce);
    close(rng);
    return nonce;
}

int new_session_id_checked(uint8_t id[16])
{
    ssize_t got;
    int rng = open("/dev/urandom", O_RDONLY);
    if (rng < 0)
        return -1;
    // ok: vygl.c.dangerous-api.random-fd-exhaustion
    got = read(rng, id, 16);
    close(rng);
    return got == 16 ? 0 : -1;
}

int load_settings(char *dst, size_t cap)
{
    int cfg = open("/etc/acme/settings.ini", O_RDONLY);
    // ok: vygl.c.dangerous-api.random-fd-exhaustion
    read(cfg, dst, cap);
    return close(cfg);
}

int roll_nonce_syscall(uint64_t *nonce)
{
    // ok: vygl.c.dangerous-api.random-fd-exhaustion
    return getrandom(nonce, sizeof *nonce, 0) == sizeof *nonce ? 0 : -1;
}
