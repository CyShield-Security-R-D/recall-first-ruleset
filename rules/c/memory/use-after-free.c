#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Tiny playlist manager for a kiosk media player. */

struct track {
    char *title;
    int duration_sec;
    struct track *next;
};

struct playlist {
    struct track *head;
    size_t count;
    char *owner;
};

int playlist_pop_front(struct playlist *pl)
{
    struct track *first = pl->head;

    if (first == NULL)
        return -1;
    free(first->title);
    free(first);
    // ruleid: vygl.c.memory.use-after-free
    pl->head = first->next;
    pl->count--;
    return 0;
}

long total_runtime(int *durations, size_t n)
{
    long total = 0;

    free(durations);
    for (size_t i = 0; i < n; i++) {
        // ruleid: vygl.c.memory.use-after-free
        total += durations[i];
    }
    return total;
}

void track_discard(struct track *t, FILE *audit)
{
    free(t->title);
    // ruleid: vygl.c.memory.use-after-free
    fprintf(audit, "discarded '%s'\n", t->title);
}

void track_rename(struct track *t, const char *new_title)
{
    free(t->title);
    /* the stale title is read before the field is re-pointed */
    // todoruleid: vygl.c.memory.use-after-free
    fprintf(stderr, "renaming '%s'\n", t->title);
    t->title = strdup(new_title);
}

struct track *track_detach(struct track *t)
{
    free(t->title);
    free(t);
    // ruleid: vygl.c.memory.use-after-free
    return t;
}

int vote_tally_close(int *votes)
{
    free(votes);
    // ruleid: vygl.c.memory.use-after-free
    return (*votes) > 10;
}

void playlist_clear(struct playlist *pl)
{
    struct track *cur = pl->head;

    while (cur != NULL) {
        struct track *following = cur->next;
        free(cur->title);
        free(cur);
        // ok: vygl.c.memory.use-after-free
        cur = following;
    }
    pl->head = NULL;
    pl->count = 0;
}

int playlist_set_owner(struct playlist *pl, const char *who)
{
    free(pl->owner);
    pl->owner = strdup(who);
    // ok: vygl.c.memory.use-after-free
    return printf("playlist owner is now %s\n", pl->owner);
}

void track_print_and_release(struct track *t)
{
    // ok: vygl.c.memory.use-after-free
    printf("%s (%d s)\n", t->title, t->duration_sec);
    free(t->title);
    free(t);
}

void track_reset(struct track *t, int failed)
{
    if (failed) {
        free(t->title);
    } else {
        // ok: vygl.c.memory.use-after-free
        printf("keeping %s\n", t->title);
    }
}

void playlist_drop_alias(struct playlist *pl)
{
    struct track *cursor = pl->head;

    free(pl->head);
    // todoruleid: vygl.c.memory.use-after-free
    cursor->duration_sec = 0;
}
