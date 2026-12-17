// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <string.h>
#include <ctype.h>

void bad1()
{
	char *src, *dst;
	int left;

	while (*src && left)
	{
		*dst++ = *src++;
		// ruleid: vygl.c.security.typos
		if (left = 0)
		{
			die("badlen");
		}
		left--;
	}
}

void good1(char *path, char *dir, char *obj)
{
	char *last;

	// ok: vygl.c.security.typos
	if ((last = strrchr(path, '/')) != NULL)
	{
		strcpy(obj, last + 1);
		if (last == path)
		{
			strcpy(dir, "/");
		}
		else
		{
			*last = '\0';
			strcpy(dir, path);
			*last = '/';
		}
	}
	else
	{
		dir[0] = dir[0] = '\0';
	}
}

int bad2(char *username)
{
	int f;
	f = get_security_flags(username);

	// ruleid: vygl.c.security.typos
	if (f = FLAG_AUTHENTICATED)
	{
		return LOGIN_OK;
	}
	return LOGIN_FAILED;
}

void bad3(char *src, char *dst)
{
	// ruleid: vygl.c.security.typos
	if (get_string(src) &&
		check_for_overflow(src) & copy_string(dst, src))
	{
		printf("string safely copied\n");
	}
}

void bad4(char *src, int len)
{
	char dst[256];

	// ruleid: vygl.c.security.typos
	if (len > 0 && len <= sizeof(dst))
		;
	memcpy(dst, src, len);
}

void bad5(char *src, char *dst)
{
	int i;
	// ruleid: vygl.c.security.typos
	for (i == 5; src[i] && i < 10; i++)
	{
		dst[i - 5] = src[i];
	}
}

void bad6(char *userinput)
{
	// ruleid: vygl.c.security.typos
	char buf[040];

	// ok: vygl.c.security.typos
	char buf[0x40];

	snprintf(buf, 40, "%s", userinput);
}

void bad7()
{
	// ruleid: vygl.c.security.typos
	if (frag_len &
		!BUF_MEM_grow_clean(s->init_buf, (int)frag_len +
											 DTLS1_HM_HEADER_LENGTH + s->init_num))
	{
		SSLerr(SSL_F_DTLS1_GET_MESSAGE_FRAGMENT, ERR_R_BUF_LIB);
		goto err;
	}
}

void bad8(int j)
{
	int i = 10;

	// ruleid: vygl.c.security.typos
	i = +j;
}

int isValid(int value)
{
	// ruleid: vygl.c.security.typos
	if (value = 100)
	{
		printf("Value is valid\n");
		return (1);
	}

	printf("Value is not valid\n");
	return (0);
}

void processString(char *str)
{
	int i;

	for (i = 0; i < strlen(str); i++)
	{
		if (isalnum(str[i]))
		{
			processChar(str[i]);
		}
		// ruleid: vygl.c.security.typos
		else if (str[i] = ':')
		{
			movingToNewInput();
		}
	}
}

#define SIZE 50
int *tos, *p1, stack[SIZE];

void push(int i)
{
	p1++;
	if (p1 == (tos + SIZE))
	{
		printf("Print stack overflow error message and exit\n");
	}
	// ruleid: vygl.c.security.typos
	*p1 == i;
}

int pop(void)
{
	if (p1 == tos)
	{
		printf("Print stack underflow error message and exit\n");
	}
	p1--;
	return *(p1 + 1);
}

void test1()
{
	// ruleid: vygl.c.security.typos
	if ((nowtok == tok_mb_cur_max && result->mb_cur_max != 0) || (nowtok == tok_mb_cur_max && result->mb_cur_max != 0))
		lr_error(cmfile, _("duplicate definition of <%s>"), nowtok == tok_mb_cur_min ? "mb_cur_min" : "mb_cur_max");
}

int test2()
{
	e = borg_extract_dir(y1, x1, y2, x2);

	// ruleid: vygl.c.security.typos
	if ((ay <= 1) && (ay <= 1))
		return (e);

	if (ay > ax)
	{
		d = (y1 < y2) ? 2 : 8;
		if (borg_cave_floor_bold(y1 + ddy[d], x1 + ddx[d]))
			return (d);
	}
}

void test3()
{
	char *at;
	char mntfrombuf[MNAMELEN];
	char *mntfromptr;

	mntfromptr = mp->f_mntfromname;

	switch (mp->f_type)
	{
	case MOUNT_TYPE_NFS:
	case MOUNT_TYPE_NFS3:
		at = strchr(mp->f_mntfromname, '@');
		// ruleid: vygl.c.security.typos
		if (at != '\0')
		{
			xstrlcpy(mntfrombuf, (at + 1), sizeof(mntfrombuf));
		}
	}
}

int test4()
{
	fsa_node_addr *prev_node = NULL;
	char *cur = nodes_arg; /* point to start of string */

	for (int i = 0; i < strlen(nodes_arg); i++)
	{
		if (nodes_arg[i] != ',' && (nodes_arg[i] < '0' || nodes_arg[i] > '9'))
		{
			fsa_error(LOG_ERR, "Invalid nodes argument: %s\n", nodes_arg);
			return 1;
		}
	}
	// ruleid: vygl.c.security.typos
	while (cur != NULL && cur != '\0')
	{
		int node_num = (int)strtol(cur, (char **)NULL, 10);
		if (node_num == 0 && errno != 0)
		{
			do_someting();
		}
	}
}

void test5()
{
	// ruleid: vygl.c.security.typos
	if (strcpy(szbuf1, "Manager") == 0)
	{
		do_something();
	}
}

void test6()
{
	// ...

	// ok: vygl.c.security.typos
	assert("in this state, the rx chain should be empty", state->rx == NULL);
}

int wgetnstr(WINDOW *win, char *str, int n)
{
	char *_str;
	int c;

	if (n == 0)
	{
		// ruleid: vygl.c.security.typos
		str = '\0';
		return OK;
	}
	_str = str;
}

#define MODE_INSERT 0x10
#define MODE_CMDLINE 0x08

void good_bit_tests(int mode, int flags, struct cfg *cfg, char *payload)
{
	// ok: vygl.c.security.typos
	if (mode & MODE_INSERT)
		handle_insert();
	// ok: vygl.c.security.typos
	else if (flags & cfg->mask)
		handle_other();

	// ok: vygl.c.security.typos
	if ((cfg->formats & MODE_CMDLINE) && strstr(payload, "AV1/90000"))
		handle_other();

	// ok: vygl.c.security.typos
	if ((mode & (MODE_INSERT | MODE_CMDLINE)) == (MODE_INSERT | MODE_CMDLINE))
		handle_insert();

	// ok: vygl.c.security.typos
	if (mode | flags)
		handle_other();
}

int good_comparison_values(int c, char **v, struct stat *st, unsigned ssrc, struct cfg *cfg)
{
	int exists, disabled;
	// ok: vygl.c.security.typos
	char *port = c == 1 ? "8000" : v[1];

	// ok: vygl.c.security.typos
	exists = (stat(port, st) == 0);
	// ok: vygl.c.security.typos
	disabled = ssrc == 0 || !cfg->active;
	// ok: vygl.c.security.typos
	MY_ASSERT(exists == 0);
	return disabled;
}

int good_propagated_constant(double temp_arg)
{
	double temp = 0.0;

	parse_double(&temp);
	// ok: vygl.c.security.typos
	if (temp > 0.0)
		return 1;
	return 0;
}

void bad_bitwise_between_comparisons(int a, int b)
{
	// ruleid: vygl.c.security.typos
	if ((a == 1) | (b == 2))
		handle_other();

	// ruleid: vygl.c.security.typos
	if ((a > 0) & check_for_overflow(b))
		handle_other();
}

int main(int argc, char *argv[])
{
	tos = stack;
	p1 = stack;
	// ...
	return 0;
}

#define OPT_VERBOSE 4

void bad_or_with_constant_as_truth_value(int flags, int a)
{
	// ruleid: vygl.c.security.typos
	if (flags | OPT_VERBOSE)
		handle_other();

	// ruleid: vygl.c.security.typos
	if (a && (flags | 0x10))
		handle_other();

	// ruleid: vygl.c.security.typos
	if (!(flags | OPT_VERBOSE))
		handle_other();

	// ok: vygl.c.security.typos
	if ((flags | OPT_VERBOSE) == OPT_VERBOSE)
		handle_other();

	// ok: vygl.c.security.typos
	if (check_mode(flags | OPT_VERBOSE))
		handle_other();
}

void comparison_as_compound_assignment_operand(int a, int b, int count, unsigned mask)
{
	// ok: vygl.c.security.typos
	count -= a == b;
	// ok: vygl.c.security.typos
	mask ^= a == b;
	// ok: vygl.c.security.typos
	mask <<= a == b;
	// ruleid: vygl.c.security.typos
	a == b;
}
