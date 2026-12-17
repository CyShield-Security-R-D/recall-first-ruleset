#include <stdio.h>
#include <syslog.h>

#define _(text) gettext(text)

void greet(const char *nickname)
{
    // ruleid: vygl.c.info-leak.printf-non-formatted-string
    printf(nickname);
}

void audit(FILE *journal, const char *entry)
{
    // ruleid: vygl.c.info-leak.printf-non-formatted-string
    fprintf(journal, entry);
    // ruleid: vygl.c.info-leak.printf-non-formatted-string
    syslog(LOG_NOTICE, entry);
}

void reply(int client, char **fields)
{
    // ruleid: vygl.c.info-leak.printf-non-formatted-string
    dprintf(client, fields[2]);
}

void greet_safely(const char *nickname)
{
    // ok: vygl.c.info-leak.printf-non-formatted-string
    printf("%s", nickname);
    // ok: vygl.c.info-leak.printf-non-formatted-string
    printf("welcome back\n");
}

void audit_safely(FILE *journal, const char *entry)
{
    // ok: vygl.c.info-leak.printf-non-formatted-string
    fprintf(journal, "entry: %s\n", entry);
    // ok: vygl.c.info-leak.printf-non-formatted-string
    syslog(LOG_NOTICE, "rotation complete");
    // ok: vygl.c.info-leak.printf-non-formatted-string
    fprintf(journal, _("journal closed\n"));
    // ok: vygl.c.info-leak.printf-non-formatted-string
    fputs(entry, journal);
}
