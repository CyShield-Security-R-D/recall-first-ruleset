#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

void load_argv(int argc, char **argv)
{
    // ruleid: vygl.c.path-traversal.library-load-tainted-path
    void *h = dlopen(argv[1], RTLD_NOW);
    (void)h;
}

void load_env(void)
{
    char *p = getenv("PLUGIN_SO");
    // ruleid: vygl.c.path-traversal.library-load-tainted-path
    void *h = dlopen(p, RTLD_LAZY);
    (void)h;
}

void load_concat(int argc, char **argv)
{
    char path[256];
    strcpy(path, "/opt/plugins/");
    strcat(path, argv[1]);
    // ruleid: vygl.c.path-traversal.library-load-tainted-path
    void *h = dlopen(path, RTLD_NOW);
    (void)h;
}

void load_snprintf(int argc, char **argv)
{
    char path[256];
    snprintf(path, sizeof(path), "%s/mod.so", getenv("MODDIR"));
    // ruleid: vygl.c.path-traversal.library-load-tainted-path
    void *h = dlopen(path, RTLD_NOW);
    (void)h;
}

void load_fixed(void)
{
    // ok: vygl.c.path-traversal.library-load-tainted-path
    void *h = dlopen("/usr/lib/app/core.so", RTLD_NOW);
    (void)h;
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    return 0;
}
