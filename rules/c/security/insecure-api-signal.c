// Marco Ivaldi <raptor@0xdeadbeef.info>

#include <stdio.h>
#include <unistd.h>
#include <signal.h>

char *logMessage;

void handler(int sigNum)
{
	syslog(LOG_NOTICE, "%s\n", logMessage);
	free(logMessage);

	sleep(10);
	exit(0);
}

int bad_main(int argc, char *argv[])
{
	logMessage = strdup(argv[1]);

	// ruleid: vygl.c.security.insecure-api-signal
	signal(SIGHUP, handler);
	// ruleid: vygl.c.security.insecure-api-signal
	signal(SIGTERM, handler);

	sleep(10);

	return 0;
}

int good_main(int argc, char *argv[])
{
	logMessage = strdup(argv[1]);

	struct sigaction sa;
	sa.sa_handler = handler;

	// ok: vygl.c.security.insecure-api-signal
	sigaction(SIGHUP, &sa, NULL);
	// ok: vygl.c.security.insecure-api-signal
	sigaction(SIGTERM, &sa, NULL);

	sleep(10);

	return 0;
}