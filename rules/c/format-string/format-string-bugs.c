// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <syslog.h>
#include <glib.h>

#define BUFSIZE 256

void build_string(char *string)
{
	char buf[BUFSIZE];

	// ruleid: vygl.c.format-string.format-string-bugs
	snprintf(buf, BUFSIZE, string);

	// ok: vygl.c.format-string.format-string-bugs
	snprintf(buf, BUFSIZE, "%s", string);
}

void print_stuff(char *string)
{
	char buf[BUFSIZE];

	// ruleid: vygl.c.format-string.format-string-bugs
	printf(string);

	// ok: vygl.c.format-string.format-string-bugs
	printf("%s\n", string);
}

void log_stuff(char *string)
{
	char buf[BUFSIZE];

	// ruleid: vygl.c.format-string.format-string-bugs
	syslog(LOG_ERR, string);

	// ok: vygl.c.format-string.format-string-bugs
	syslog(LOG_ERR, "%s", string);
}

void log_error(char *fmt, ...)
{
	char buf[BUFSIZE];
	va_list ap;

	va_start(ap, fmt);
	// ruleid: vygl.c.format-string.format-string-bugs
	vsnprintf(buf, sizeof(buf), fmt, ap);
	va_end(ap);
	// ruleid: vygl.c.format-string.format-string-bugs
	syslog(LOG_NOTICE, buf);
}

void printWrapper(char *string)
{
	// ruleid: vygl.c.format-string.format-string-bugs
	printf(string);
}

namespace basic_tests
{

	void test_001()
	{
		const char *env_001 = getenv("PATH");

		// ruleid: vygl.c.format-string.format-string-bugs
		printf(env_001, 1);

		// ok: vygl.c.format-string.format-string-bugs
		printf("%s", env_001);

		// ruleid: vygl.c.format-string.format-string-bugs
		scanf(env_001, &d);
	}
}

int test_002(int argc, char **argv)
{
	int d = 0;
	// ruleid: vygl.c.format-string.format-string-bugs
	scanf(argv[1], &d);
}

int test_003(int argc, char **argv)
{
	static const size_t n_quads = 300;

	sord_free(NULL); // Shouldn't crash

	SordWorld *world = sord_world_new();

	// ok: vygl.c.format-string.format-string-bugs
	fprintf(stderr, "expected ");

	// ruleid: vygl.c.format-string.format-string-bugs
	fprintf(stderr, argv[1]);

	return finished(world, sord, EXIT_SUCCESS);
}

// --- GLib logging family (format string is the FIRST argument) ---
void glib_logging(char *msg)
{
	// ruleid: vygl.c.format-string.format-string-bugs
	g_warning(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_message(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_error(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_critical(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_print(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_debug(msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	char *s = g_strdup_printf(msg);

	// ok: vygl.c.format-string.format-string-bugs
	g_warning("%s", msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_log("dom", G_LOG_LEVEL_WARNING, msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	g_snprintf(buf, sizeof(buf), msg);
}

// --- Fortified _chk variants ---
void chk_variants(char *msg, char *buf)
{
	// ruleid: vygl.c.format-string.format-string-bugs
	__printf_chk(1, msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	__fprintf_chk(stderr, 1, msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	__sprintf_chk(buf, 0, 256, msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	__snprintf_chk(buf, 256, 0, 256, msg);

	// ruleid: vygl.c.format-string.format-string-bugs
	__syslog_chk(LOG_ERR, 1, msg);

	// ok: vygl.c.format-string.format-string-bugs
	__printf_chk(1, "%s", msg);
}

// --- Apple / CoreFoundation ---
void apple_sinks(char *msg)
{
	// ruleid: vygl.c.format-string.format-string-bugs
	NSLog(msg);

	// ok: vygl.c.format-string.format-string-bugs
	NSLog("%s", msg);
}

// --- Apache Portable Runtime ---
void apr_sinks(void *pool, char *msg)
{
	// ruleid: vygl.c.format-string.format-string-bugs
	char *r = apr_psprintf(pool, msg);

	// ok: vygl.c.format-string.format-string-bugs
	char *r2 = apr_psprintf(pool, "%s", msg);
}

int main(int argc, char **argv)
{
	char buf[5012];
	memcpy(buf, argv[1], 5012);
	printWrapper(argv[1]);
	return 0;
}

#define LLU "%llu"

/* A literal concatenated with a macro is a constant format. The fixture can only
 * spell the "MACRO literal" order: the test engine's C parser rejects the
 * "literal MACRO" order ("%" PRIu64, "" LLU) as a syntax error, which --strict
 * turns into a test failure. The production engine parses that order and the
 * rule treats it the same way (checked on real code using sscanf(s, "" LLU, &v)). */
void literal_concatenation(char *value, int verbose, char *who)
{
	unsigned long long v;
	uint64_t w = 0;

	// ok: vygl.c.format-string.format-string-bugs
	sscanf(value, LLU "", &v);
	// ok: vygl.c.format-string.format-string-bugs
	fprintf(stderr, PRIu64 "\n", w);
	// ok: vygl.c.format-string.format-string-bugs
	printf("value=%llu" "\n", v);
	// ok: vygl.c.format-string.format-string-bugs
	sscanf(value, SCNu64, &w);
	// ok: vygl.c.format-string.format-string-bugs
	snprintf(value, 8, PRIx64 " bytes", w);
	// ok: vygl.c.format-string.format-string-bugs
	printf(verbose ? "hello %s (verbose)\n" : "hello %s\n", who);
	// ruleid: vygl.c.format-string.format-string-bugs
	printf(verbose ? value : "hello %s\n", who);
	// ruleid: vygl.c.format-string.format-string-bugs
	fprintf(stderr, who, w);
}

void redis_store(redisContext *c, redisAsyncContext *ac, void *priv, char *key, char *val)
{
	char cmd[256];

	snprintf(cmd, sizeof(cmd), "SET %s %%s", key);
	// ruleid: vygl.c.format-string.format-string-bugs
	redisCommand(c, cmd, val);
	// ruleid: vygl.c.format-string.format-string-bugs
	redisAsyncCommand(ac, NULL, priv, cmd, val);
	// ruleid: vygl.c.format-string.format-string-bugs
	redisAppendCommand(c, key);

	// ok: vygl.c.format-string.format-string-bugs
	redisCommand(c, "SET %s %s", key, val);
	// ok: vygl.c.format-string.format-string-bugs
	redisAsyncCommand(ac, NULL, priv, "SET %s %s", key, val);
	// ok: vygl.c.format-string.format-string-bugs
	redisAppendCommand(c, "GET %s", key);
}
