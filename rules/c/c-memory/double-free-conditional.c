#include <stdlib.h>

void cleanup_bad(int err)
{
    char *buf = malloc(128);

    // ruleid: vygl.c.c-memory.double-free-conditional
    free(buf);

    if (err)
        return;

    free(buf);
}

void cleanup_nulled(void)
{
    char *buf = malloc(128);

    // ok: vygl.c.c-memory.double-free-conditional
    free(buf);
    buf = NULL;

    free(buf);
}

void cleanup_reassigned(void)
{
    char *buf = malloc(128);
    // ok: vygl.c.c-memory.double-free-conditional
    free(buf);
    buf = malloc(64);

    free(buf);
}

int main(void)
{
    return 0;
}

struct job { char *path; char *name; };

struct job *separate_exit_paths(struct job *j, int fd)
{
    char *path = strdup(j->path);
    char *name = strdup(j->name);

    if (!load(fd, path, name))
        goto failed;
    // ok: vygl.c.c-memory.double-free-conditional
    free(path);
    // ok: vygl.c.c-memory.double-free-conditional
    free(name);
    return j;

failed:
    free(path);
    free(name);
    return NULL;
}

void same_path_twice(struct job *j, int fd)
{
    char *name = strdup(j->name);

    submit(fd, name);
    // ruleid: vygl.c.c-memory.double-free-conditional
    free(name);
    if (fd < 0)
        return;
    close(fd);
    free(name);
}

void goto_into_second_free(char *buf, int err)
{
    // ruleid: vygl.c.c-memory.double-free-conditional
    free(buf);
    if (err)
        goto out;
    log_ok();
out:
    free(buf);
}

int two_cleanup_labels(char *buf, FILE *fp, int err)
{
    if (err == 1)
    	goto parse_error;
    if (err == 2)
    	goto failed;
    // ok: vygl.c.c-memory.double-free-conditional
    free(buf);
    return 0;

parse_error:
    log_error(err);
failed:
    free(buf);
    return -1;
}

/* The label is reachable after the first free(): a goto sits between the calls. */
int goto_after_first_free(char *buf, int err)
{
	// ruleid: vygl.c.c-memory.double-free-conditional
	free(buf);
	if (err)
		goto out;
	return 0;
out:
	free(buf);
	return -1;
}

int goto_after_first_free_two_labels(char *buf, int err)
{
	// ruleid: vygl.c.c-memory.double-free-conditional
	free(buf);
	if (err) {
		log_error(err);
		goto fail;
	}
	return 0;
other:
	log_error(err);
fail:
	free(buf);
	return -1;
}

/* The return in front of the label is conditional: execution falls through. */
int conditional_return_before_label(char *buf, int err)
{
	// ruleid: vygl.c.c-memory.double-free-conditional
	free(buf);
	if (err) {
		return 0;
	}
out:
	free(buf);
	return -1;
}

int loop_return_before_label(char *buf, int n)
{
	// ruleid: vygl.c.c-memory.double-free-conditional
	free(buf);
	while (n--) {
		if (n == 3)
			return 0;
	}
out:
	log_error(n);
	free(buf);
	return -1;
}

void void_cleanup_label(char *buf, int err)
{
	if (err)
		goto out;
	// ok: vygl.c.c-memory.double-free-conditional
	free(buf);
	return;
out:
	log_error(err);
	free(buf);
}
