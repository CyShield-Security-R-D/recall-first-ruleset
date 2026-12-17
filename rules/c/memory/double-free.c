// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <stdlib.h>

#define MEMSIZE 256
#define BUFSIZE1 128
#define BUFSIZE2 256

void alloc_and_free1()
{
	int bailout = 1;
	char *ptr = (char *)malloc(MEMSIZE);

	// this should be caught but it isn't, due to a documented limitation in semgrep
	// https://semgrep.dev/docs/writing-rules/pattern-syntax/#ellipses-and-statement-blocks
	// todoruleid: vygl.c.memory.double-free
	if (bailout)
		free(ptr);

	free(ptr);
	// ruleid: vygl.c.memory.double-free
	free(ptr);
}

void alloc_and_free2()
{
	char *ptr = (char *)malloc(MEMSIZE);

	free(ptr);
	ptr = NULL;
	// ok: vygl.c.memory.double-free
	free(ptr);
}

void alloc_and_free3()
{
	char *ptr = (char *)malloc(MEMSIZE);

	free(ptr);
	ptr = (char *)malloc(MEMSIZE);
	// ok: vygl.c.memory.double-free
	free(ptr);
}

void double_free(int argc, char **argv)
{
	char *buf1R1;
	char *buf2R1;
	char *buf1R2;
	buf1R1 = (char *)malloc(BUFSIZE2);
	buf2R1 = (char *)malloc(BUFSIZE2);
	free(buf1R1);
	free(buf2R1);
	buf1R2 = (char *)malloc(BUFSIZE1);
	strncpy(buf1R2, argv[1], BUFSIZE1 - 1);
	// ruleid: vygl.c.memory.double-free
	free(buf2R1);
	free(buf1R2);
}

Packet *getNextPacket()
{
	// ...
	Packet *y = (Packet *)malloc(1024);
	retval = waitForPacket(y);
	if (retval == OK)
	{
		return y;
	}
	else
	{
		return NULL;
	}
}

int bad()
{
	// ...
	free(logData);
	pkt = getNextPacket();
	if (!pkt)
	{
		return NULL;
	}
	logPktData(pkt);
	// ruleid: vygl.c.memory.double-free
	free(logData);
	processPacket(pkt);
}

int main()
{
	printf("Hello, World!");
	return 0;
}

struct job { char *path; char *name; };

struct job *separate_exit_paths(struct job *j, int fd)
{
	char *path = strdup(j->path);
	char *name = strdup(j->name);

	if (!load(fd, path, name))
		goto failed;
	free(path);
	free(name);
	return j;

failed:
	// ok: vygl.c.memory.double-free
	free(path);
	// ok: vygl.c.memory.double-free
	free(name);
	return NULL;
}

void same_path_twice(struct job *j, int fd)
{
	char *name = strdup(j->name);

	submit(fd, name);
	free(name);
	if (fd < 0)
		return;
	close(fd);
	// ruleid: vygl.c.memory.double-free
	free(name);
}

void goto_into_second_free(char *buf, int err)
{
	free(buf);
	if (err)
		goto out;
	log_ok();
out:
	// ruleid: vygl.c.memory.double-free
	free(buf);
}

int two_cleanup_labels(char *buf, FILE *fp, int err)
{
	if (err == 1)
		goto parse_error;
	if (err == 2)
		goto failed;
	free(buf);
	return 0;

parse_error:
	log_error(err);
failed:
	// ok: vygl.c.memory.double-free
	free(buf);
	return -1;
}

/* The label is reachable after the first free(): a goto sits between the calls. */
int goto_after_first_free(char *buf, int err)
{
	free(buf);
	if (err)
		goto out;
	return 0;
out:
	// ruleid: vygl.c.memory.double-free
	free(buf);
	return -1;
}

int goto_after_first_free_two_labels(char *buf, int err)
{
	free(buf);
	if (err) {
		log_error(err);
		goto fail;
	}
	return 0;
other:
	log_error(err);
fail:
	// ruleid: vygl.c.memory.double-free
	free(buf);
	return -1;
}

/* The return in front of the label is conditional: execution falls through. */
int conditional_return_before_label(char *buf, int err)
{
	free(buf);
	if (err) {
		return 0;
	}
out:
	// ruleid: vygl.c.memory.double-free
	free(buf);
	return -1;
}

int loop_return_before_label(char *buf, int n)
{
	free(buf);
	while (n--) {
		if (n == 3)
			return 0;
	}
out:
	log_error(n);
	// ruleid: vygl.c.memory.double-free
	free(buf);
	return -1;
}

void void_cleanup_label(char *buf, int err)
{
	if (err)
		goto out;
	free(buf);
	return;
out:
	log_error(err);
	// ok: vygl.c.memory.double-free
	free(buf);
}
