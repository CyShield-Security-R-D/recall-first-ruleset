#include <fstream>
#include <filesystem>
#include <string>
#include <vector>
#include <httplib.h>

namespace fs = std::filesystem;

std::string read_user_file(const httplib::Request &req) {
    std::string name = req.get_param_value("file");
    std::string path = std::string("/srv/data/") + name;
    std::ifstream f;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    f.open(path);
    return std::string((std::istreambuf_iterator<char>(f)), {});
}

void delete_user_file(const httplib::Request &req) {
    std::string name = req.get_param_value("name");
    fs::path target = fs::path("/srv/uploads") / name;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    fs::remove(target);
}

void open_from_argv(int argc, char **argv) {
    std::string name = argv[1];
    std::ofstream f;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    f.open(std::string("/srv/data/") + name);
    (void)f;
}

void ctor_ifstream(const httplib::Request &req) {
    std::string name = req.get_header_value("X-File");
    std::string path = std::string("/srv/data/") + name;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::ifstream f(path);
    (void)f;
}

void remove_all_tainted(const httplib::Request &req) {
    fs::path p = fs::path("/srv/data") / req.get_param_value("dir");
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::filesystem::remove_all(p);
}

void copy_tainted(const httplib::Request &req) {
    std::string src = req.get_param_value("src");
    fs::path p = fs::path("/srv/data");
    p /= src;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::filesystem::copy_file(p, "/tmp/out");
}

void rename_tainted(const httplib::Request &req) {
    std::string dst = req.get_param_value("dst");
    fs::path p = fs::path("/srv/data");
    p.append(dst);
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::filesystem::rename("/tmp/in", p);
}

void mkdir_tainted(const httplib::Request &req) {
    std::string name = req.get_param_value("name");
    fs::path p = fs::path("/srv/data") / name;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::filesystem::create_directories(p);
}

void iterate_tainted(const httplib::Request &req) {
    fs::path p = fs::path("/srv/data") / req.get_param_value("dir");
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    for (auto &e : fs::directory_iterator(p)) { (void)e; }
}

void exists_tainted(const httplib::Request &req) {
    fs::path p = fs::path("/srv/data") / req.get_param_value("f");
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    bool ok = std::filesystem::exists(p);
    (void)ok;
}

void from_stdin() {
    std::string name;
    std::getline(std::cin, name);
    fs::path p = fs::path("/srv/data") / name;
    // ruleid: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::ifstream f(p);
    (void)f;
}

bool is_within(const fs::path &base, const fs::path &p) {
    auto rel = std::filesystem::weakly_canonical(p).lexically_relative(base);
    return !rel.empty() && rel.native()[0] != '.';
}

std::string read_safe(const httplib::Request &req) {
    fs::path base = "/srv/data";
    std::string name = req.get_param_value("file");
    fs::path resolved = std::filesystem::weakly_canonical(base / name);
    if (!is_within(base, resolved)) return "";
    std::ifstream f;
    // ok: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    f.open(resolved);
    return std::string((std::istreambuf_iterator<char>(f)), {});
}

void open_constant() {
    // ok: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::ifstream f("/etc/app/config.ini");
    (void)f;
}

// A non-argv container subscript is not a CLI source (the old catch-all
// `$ARGV[$I]` used to flag this).
void open_from_paths_vec() {
    std::vector<std::string> paths = {"/etc/app/a.ini", "/etc/app/b.ini"};
    // ok: vygl.cpp.cpp-stdlib.filesystem-path-traversal
    std::ifstream f(paths[0]);
    (void)f;
}
