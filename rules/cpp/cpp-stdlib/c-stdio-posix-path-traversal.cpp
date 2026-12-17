#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
#include <dirent.h>
#include <string>
#include <vector>
#include <httplib.h>

void read_with_fopen(const httplib::Request &req) {
    std::string name = req.get_param_value("file");
    std::string path = std::string("/srv/data/") + name;
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    FILE *f = fopen(path.c_str(), "rb");
    if (f) fclose(f);
}

void open_posix(const httplib::Request &req) {
    std::string name = req.get_header_value("X-Path");
    std::string path = std::string("/srv/data/") + name;
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    int fd = open(path.c_str(), O_RDONLY);
    (void)fd;
}

void unlink_tainted(const httplib::Request &req) {
    std::string path = std::string("/srv/uploads/") + req.get_param_value("name");
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    unlink(path.c_str());
}

void rename_tainted(const httplib::Request &req) {
    std::string dst = std::string("/srv/data/") + req.get_param_value("dst");
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    rename("/tmp/in", dst.c_str());
}

void mkdir_from_argv(char **argv) {
    std::string path = std::string("/srv/data/") + std::string(argv[1]);
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    mkdir(path.c_str(), 0755);
}

void opendir_from_env() {
    const char *e = getenv("USER_DIR");
    std::string path = std::string("/srv/") + std::string(e ? e : "");
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    DIR *d = opendir(path.c_str());
    (void)d;
}

void stat_tainted(const httplib::Request &req) {
    std::string path = std::string("/srv/data/") + req.get_param_value("f");
    struct stat st;
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    stat(path.c_str(), &st);
}

void openat_tainted(const httplib::Request &req) {
    std::string name = req.get_param_value("f");
    std::string path = std::string("./") + name;
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    int fd = openat(AT_FDCWD, path.c_str(), O_RDONLY);
    (void)fd;
}

void access_from_stdin() {
    std::string name;
    std::getline(std::cin, name);
    std::string path = std::string("/srv/data/") + name;
    // ruleid: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    access(path.c_str(), R_OK);
}

void read_safe(const httplib::Request &req) {
    std::string name = req.get_param_value("file");
    std::string joined = std::string("/srv/data/") + name;
    char resolved[4096];
    if (!realpath(joined.c_str(), resolved)) return;
    if (strncmp(resolved, "/srv/data/", 10) != 0) return;
    // ok: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    FILE *f = fopen(resolved, "rb");
    if (f) fclose(f);
}

void open_constant() {
    // ok: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    FILE *f = fopen("/etc/app/config.ini", "rb");
    if (f) fclose(f);
}

// A non-argv container subscript is not a CLI source (the old catch-all
// `$ARGV[$I]` used to flag this).
void open_from_config_vec() {
    std::vector<std::string> config = {"/etc/app/a.ini", "/etc/app/b.ini"};
    // ok: vygl.cpp.cpp-stdlib.c-stdio-posix-path-traversal
    FILE *f = fopen(config[0].c_str(), "rb");
    if (f) fclose(f);
}
