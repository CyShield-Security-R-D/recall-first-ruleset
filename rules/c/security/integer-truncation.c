// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>

void assign_int(int int_var)
{
	// ruleid: vygl.c.security.integer-truncation
	char char_var = int_var;
	short short_var;
	int int_var2;

	// ruleid: vygl.c.security.integer-truncation
	short_var = int_var;

	// ok: vygl.c.security.integer-truncation
	int_var2 = int_var + 1;
}

void assign_long(long long_var)
{
	short short_var;
	// ruleid: vygl.c.security.integer-truncation
	int int_var = long_var + 1;

	// ruleid: vygl.c.security.integer-truncation
	short_var = long_var;

	// ok: vygl.c.security.integer-truncation
	long long_var2 = long_var + 1;
}

void test_func()
{
	int intPrimitive;
	short shortPrimitive;
	intPrimitive = (int)(~((int)0) ^ (1 << (sizeof(int) * 8 - 1)));
	// ruleid: vygl.c.security.integer-truncation
	shortPrimitive = intPrimitive;
	printf("Int MAXINT: %d\nShort MAXINT: %d\n", intPrimitive, shortPrimitive);
}

// ruleid: vygl.c.security.integer-truncation
char func(void)
{
	int a = 42;
	return a;
}

int main()
{
	printf("Hello, World!");
	return 0;
}
