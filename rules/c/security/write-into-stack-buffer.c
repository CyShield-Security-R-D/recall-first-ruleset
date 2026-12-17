// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define BUFSIZE 256

void copy_string1(char *string)
{
	char buf[BUFSIZE];
	static char globuf[BUFSIZE];
	char *ptr;

	// ruleid: vygl.c.security.write-into-stack-buffer
	snprintf(buf, BUFSIZE, "%s", string);

	// ok: vygl.c.security.write-into-stack-buffer
	snprintf(globuf, BUFSIZE, "%s", string);

	ptr = (char *)malloc(BUFSIZE);

	// ok: vygl.c.security.write-into-stack-buffer
	snprintf(ptr, BUFSIZE, "%s", string);
}

void copy_string2(char *string)
{
	char buf[BUFSIZE];
	static char globuf[BUFSIZE];

	// ruleid: vygl.c.security.write-into-stack-buffer
	strlcpy(buf, string, BUFSIZE);

	// ok: vygl.c.security.write-into-stack-buffer
	strlcpy(buf, "Hello, world!", BUFSIZE);

	// ok: vygl.c.security.write-into-stack-buffer
	strlcpy(globuf, string, BUFSIZE);
}

void copy_string3(char *string)
{
	char buf[BUFSIZE];
	static char globuf[BUFSIZE];

	// ruleid: vygl.c.security.write-into-stack-buffer
	memcpy(buf, string, BUFSIZE);

	// ok: vygl.c.security.write-into-stack-buffer
	memcpy(globuf, string, BUFSIZE);
}

void bad(int limit)
{
	char buf[BUFSIZE];

	for (int i = 0; i < limit; i++)
	{
		// this should be caught, but there are too many false positives
		// todoruleid: vygl.c.security.write-into-stack-buffer
		buf[i] = "A";
	}
}

int main()
{
	printf("Hello, World!");
	return 0;
}

#define ARRAY_SIZE(a) (sizeof(a) / sizeof((a)[0]))

void bounded_by_own_size(char *string, FILE *fp, int fd)
{
	char buf[BUFSIZE];
	wchar_t wbuf[BUFSIZE];

	// ok: vygl.c.security.write-into-stack-buffer
	snprintf(buf, sizeof(buf), "%s", string);
	// ok: vygl.c.security.write-into-stack-buffer
	strncpy(buf, string, sizeof(buf) - 1);
	// ok: vygl.c.security.write-into-stack-buffer
	strncpy(buf, string, ARRAY_SIZE(buf) - 1);
	// ok: vygl.c.security.write-into-stack-buffer
	strlcpy(buf, string, sizeof buf);
	// ok: vygl.c.security.write-into-stack-buffer
	fgets(buf, sizeof(buf), fp);
	// ok: vygl.c.security.write-into-stack-buffer
	recv(fd, buf, sizeof(buf), 0);
	// ok: vygl.c.security.write-into-stack-buffer
	read(fd, buf, sizeof(buf) - 1);
	// ok: vygl.c.security.write-into-stack-buffer
	strncat(buf, string, sizeof(buf) - strlen(buf) - 1);
	// ok: vygl.c.security.write-into-stack-buffer
	wcsncpy(wbuf, L"x", sizeof(wbuf) / sizeof(wbuf[0]));
}

void not_bounded_by_own_size(char *string, wchar_t *wstring, FILE *fp, int fd, size_t n)
{
	char buf[BUFSIZE];
	char other[16];
	wchar_t wbuf[BUFSIZE];

	// ruleid: vygl.c.security.write-into-stack-buffer
	strcpy(buf, string);
	// ruleid: vygl.c.security.write-into-stack-buffer
	strncpy(buf, string, n);
	// ruleid: vygl.c.security.write-into-stack-buffer
	strncpy(other, string, sizeof(buf));
	// ruleid: vygl.c.security.write-into-stack-buffer
	strncat(buf, string, sizeof(buf));
	// ruleid: vygl.c.security.write-into-stack-buffer
	wcsncpy(wbuf, wstring, sizeof(wbuf));
	// ruleid: vygl.c.security.write-into-stack-buffer
	fgets(buf, n, fp);
	// ruleid: vygl.c.security.write-into-stack-buffer
	read(fd, buf, n);
	// ruleid: vygl.c.security.write-into-stack-buffer
	strncpy(buf, string, strlen(string));
}

void fread_element_size(FILE *fp, size_t count)
{
	char record[64];

	/* count elements of sizeof(record) bytes each */
	// ruleid: vygl.c.security.write-into-stack-buffer
	fread(record, sizeof(record), count, fp);
	// ok: vygl.c.security.write-into-stack-buffer
	fread(record, sizeof(record), 1, fp);
}
