// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <string.h>

#define BUFSIZE 256

void copy_append_string1(char *string1, char *string2)
{
	char buf[BUFSIZE];

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(buf, string1);

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcat(buf, string2);
}

int copy_append_string2(const char *string1, const char *string2,
						char *buf, size_t bufsz)
{
	if (!string1 || !string2 || !buf || bufsz == 0)
		return -1;

	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	if (strlcpy(buf, string1, bufsz) >= bufsz)
		return -1; // truncation

	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	if (strlcat(buf, string2, bufsz) >= bufsz)
		return -1; // truncation

	return 0;
}

void copy_string(char *string)
{
	char buf[BUFSIZE];

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	stpcpy(buf, string);
}

void test_func()
{
	struct hostent *clienthp;
	char hostname[MAX_LEN];

	// ...

	int count = 0;
	for (count = 0; count < MAX_CONNECTIONS; count++)
	{

		int clientlen = sizeof(struct sockaddr_in);
		int clientsocket = accept(serversocket, (struct sockaddr *)&clientaddr, &clientlen);

		if (clientsocket >= 0)
		{
			clienthp = gethostbyaddr((char *)&clientaddr.sin_addr.s_addr, sizeof(clientaddr.sin_addr.s_addr), AF_INET);
			// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
			strcpy(hostname, clienthp->h_name);
			logOutput("Accepted client connection from host ", hostname);

			// ...

			close(clientsocket);
		}
	}
	close(serversocket);

	// ...
}

char *read_command(int sockfd)
{
	char username[32], buffer[1024];
	int n;

	if ((n = read(sockfd, buffer, sizeof(buffer) - 1) <= 0))
		return NULL;
	buffer[n] = '\0';

	switch (buffer[0])
	{
	case 'U':
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(username, &buffer[1]);
		break;
		// ...
	}
}

int process_email(char *email)
{
	char username[32], domain[128], *delim;
	int c;

	delim = strchr(email, '@');

	if (!delim)
		return -1;

	*delim++ = '\0';

	if (strlen(email) >= sizeof(username))
		return -1;

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(username, email);

	if (strlen(delim) >= sizeof(domain))
		return -1;

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(domain, delim);

	if (!strchr(delim, '.'))
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcat(domain, default_domain);

	// ...
}

void process_address(int sockfd)
{
	char username[256], domain[256], netbuf[256], *ptr;

	read_data(sockfd, netbuf, sizeof(netbuf));

	ptr = strchr(netbuf, ':');

	if (ptr)
		*ptr++ = '\0';

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(username, netbuf);

	if (ptr)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(domain, ptr);

	// ...
}

int main()
{
	printf("Hello, World!");
	return 0;
}

void sized_from_source(void *ctx, const char *filename)
{
	char *fname = talloc_size(ctx, strlen(filename) + 32);
	size_t n = strlen(filename);
	char *copy = (char *)malloc(n + 1);
	char *third;
	size_t total = strlen(filename) + 1;

	third = malloc(total);
	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(fname, filename);
	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(copy, filename);
	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(third, filename);
}

void guarded_by_length(char *dst, size_t dst_size, const char *name)
{
	int name_length = strlen(name);

	if (name_length < dst_size) {
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, name);
	}
	if (strlen(name) < dst_size) {
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, name);
	}
	if (dst_size > strlen(name))
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, name);
}

void not_sized_from_source(const char *filename, const char *other, char *dst, size_t dst_size)
{
	/* off by one: no room for the terminator */
	char *exact = malloc(strlen(filename));
	/* sized from a different string */
	char *wrong = malloc(strlen(other) + 1);
	/* sized for the source, but strcat also needs room for what is already there */
	char *joined = malloc(strlen(filename) + 1);

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(exact, filename);
	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(wrong, filename);
	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcat(joined, filename);
	if (strlen(filename) > dst_size) {
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, filename);
	}
	if (strlen(other) < dst_size) {
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, filename);
	}
	if (strlen(filename) < dst_size) {
		dst[0] = 0;
	} else {
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(dst, filename);
	}
	if (strlen(filename) < dst_size) {
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcat(dst, filename);
	}
}

void guard_does_not_bound(const char *src, int force)
{
	char buf[16];
	char big[64];
	size_t n = strlen(src);

	/* off by one: no room for the terminator */
	if (strlen(src) <= sizeof(buf))
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	if (n <= sizeof buf)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	/* negated: the branch taken when the source does NOT fit */
	if (!(strlen(src) < sizeof(buf)))
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	/* either operand is enough to enter the branch */
	if (strlen(src) < sizeof(buf) || force)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	/* a constant bound larger than the destination */
	if (strlen(src) < 4096)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	if (n < sizeof(buf) && n > 0)
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	if (n <= sizeof(buf) - 1)
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	if (strlen(src) < 64)
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(big, src);
}

void allocation_does_not_cover(const char *a, const char *b)
{
	/* the size expression only contains strlen(a) + 1 */
	char *half = malloc((strlen(a) + 1) / 2);
	char *moved = malloc(strlen(a) + 1);
	char *again = malloc(strlen(a) + 1);
	char *offset = malloc(strlen(a) + 1);
	char *both = malloc(strlen(a) + strlen(b) + 2);
	char *wide = (char *)malloc((strlen(a) + 1) * sizeof(char));

	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(half, a);
	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(both, a);
	// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(wide, a);
	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(offset + 8, a);
	free(again);
	again = malloc(4);
	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(again, a);
	a = b;
	// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
	strcpy(moved, a);
}

#define NAME_MAX_LEN 32

void bound_equals_declared_size(const char *src)
{
	char buf[16];
	char name[NAME_MAX_LEN];
	char path[NAME_MAX_LEN];
	size_t n = strlen(src);

	/* off by one: a 16-character source needs 17 bytes */
	if (strlen(src) <= 16)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(buf, src);
	if (NAME_MAX_LEN >= n)
		// ruleid: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(name, src);
	if (n < NAME_MAX_LEN)
		// ok: vygl.c.dangerous-api.insecure-api-strcpy-strcat
		strcpy(path, src);
}
