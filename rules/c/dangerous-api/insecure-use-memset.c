#include <stdlib.h>
#include <string.h>

int unlock_vault(const char *user);
int derive(unsigned char *out, size_t n);

int login_once(const char *user)
{
    char passphrase[96];
    read_line(passphrase, sizeof passphrase);
    int rc = check_login(user, passphrase);
    // ruleid: vygl.c.dangerous-api.insecure-use-memset
    memset(passphrase, 0, sizeof passphrase);
    return rc;
}

void drop_session(struct session *s)
{
    // ruleid: vygl.c.dangerous-api.insecure-use-memset
    memset(s->hmac_secret, 0xff, HMAC_LEN);
    free(s->hmac_secret);
}

int make_api_key(unsigned char *out)
{
    unsigned char api_key[32];
    // todook: vygl.c.dangerous-api.insecure-use-memset
    memset(api_key, 0, sizeof api_key);
    derive(api_key, sizeof api_key);
    memcpy(out, api_key, sizeof api_key);
    return 0;
}

void reset_histogram(void)
{
    unsigned int buckets[16];
    // todook: vygl.c.dangerous-api.insecure-use-memset
    memset(buckets, 0, sizeof buckets);
}

int login_scrubbed(const char *user)
{
    char passphrase[96];
    read_line(passphrase, sizeof passphrase);
    int rc = check_login(user, passphrase);
    // ok: vygl.c.dangerous-api.insecure-use-memset
    explicit_bzero(passphrase, sizeof passphrase);
    return rc;
}
