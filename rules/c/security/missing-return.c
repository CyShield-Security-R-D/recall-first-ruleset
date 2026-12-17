// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>

// ok: vygl.c.security.missing-return
int bad();

// ok: vygl.c.security.missing-return
int baddie(int foo);

// ruleid: vygl.c.security.missing-return
int bad1(void)
{
	printf("Hello, World!");
}

// ok: vygl.c.security.missing-return
void good1(void)
{
	printf("Hello, World!");
}

// ok: vygl.c.security.missing-return
int main(int argc, char **argv)
{
	printf("Hello, World!");
	return 0;
}
