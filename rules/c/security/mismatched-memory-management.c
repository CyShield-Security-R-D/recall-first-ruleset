// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <stdlib.h>

void bad1()
{
	int localArray[2] = {11, 22};
	int *p = localArray;

	// ruleid: vygl.c.security.mismatched-memory-management
	free(p);
}

void good1()
{
	int *ptr;
	ptr = (int *)malloc(sizeof(int));

	// ok: vygl.c.security.mismatched-memory-management
	free(ptr);
}

struct item { char *name; char *compressed; };

void good_member(struct item *it)
{
	// ok: vygl.c.security.mismatched-memory-management
	free(it->compressed);
	// ok: vygl.c.security.mismatched-memory-management
	free(it);
}

void good_decl_init(size_t n)
{
	char *msg = malloc(n);
	char *copy = strdup("x");

	// ok: vygl.c.security.mismatched-memory-management
	free(msg);
	// ok: vygl.c.security.mismatched-memory-management
	free(copy);
}

void good_param(char *owned)
{
	// ok: vygl.c.security.mismatched-memory-management
	free(owned);
}

void good_small_buffer(size_t n)
{
	char stackbuf[64];
	char *buf = stackbuf;

	if (n > sizeof(stackbuf))
		buf = malloc(n);
	// ok: vygl.c.security.mismatched-memory-management
	if (buf != stackbuf)
		free(buf);
}

void good_repointed(size_t n)
{
	char tmp[16];
	char *p = tmp;

	p = malloc(n);
	// ok: vygl.c.security.mismatched-memory-management
	free(p);
}

void bad_alias_by_assignment(void)
{
	char tmp[16];
	char *p;

	p = tmp;
	// ruleid: vygl.c.security.mismatched-memory-management
	free(p);
}

void bad_array(void)
{
	char name[32];

	// ruleid: vygl.c.security.mismatched-memory-management
	free(name);
}

void bad_alloca(size_t n)
{
	char *scratch = alloca(n);

	// ruleid: vygl.c.security.mismatched-memory-management
	free(scratch);
}

void bad_address_of(void)
{
	struct item it;

	// ruleid: vygl.c.security.mismatched-memory-management
	free(&it);
}

void bad_literal(void)
{
	// ruleid: vygl.c.security.mismatched-memory-management
	free("constant");
}

void bad_small_buffer_unguarded(size_t n)
{
	char stackbuf[64];
	char *buf = stackbuf;

	if (n > sizeof(stackbuf))
		buf = malloc(n);
	// ruleid: vygl.c.security.mismatched-memory-management
	free(buf);
}

int main()
{
	printf("Hello, World!");
	return 0;
}
