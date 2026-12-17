// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <string.h>

#define SIZE 256

int test1()
{
	char buf[1024];

	// ruleid: vygl.c.security.incorrect-use-of-memset
	memset(buf, sizeof(buf), 0);

	// ruleid: vygl.c.security.incorrect-use-of-memset
	memset(buf, sizeof(buf), 'A');

	// ok: vygl.c.security.incorrect-use-of-memset
	memset(buf, 0, sizeof(buf));

	return 0;
}

int test2()
{
	char buf[SIZE];

	// ruleid: vygl.c.security.incorrect-use-of-memset
	memset(buf, SIZE, 0);

	// ok: vygl.c.security.incorrect-use-of-memset
	memset(buf, 0, SIZE);

	return 0;
}

void test3()
{
	// ...
	if (!StartServiceCtrlDispatcher(steDispatchTable))
	{
		char szString[1024];

		// ruleid: vygl.c.security.incorrect-use-of-memset
		memset(szString, sizeof(szString), '\0');
		SvcFormatMessage(szString, sizeof(szString));
		SvcDebugOut(szString, 0);
	}
}

int main()
{
	printf("Hello, World!");
	return 0;
}
