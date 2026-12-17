#include <vector>
#include <string>
#include <iostream>
#include <httplib.h>

void resize_from_param(const httplib::Request &req) {
    int n = std::stoi(req.get_param_value("count"));
    std::vector<char> buf;
    // ruleid: vygl.cpp.cpp-stdlib.tainted-allocation-size
    buf.resize(n);
}

char *alloc_from_stdin() {
    size_t n;
    std::cin >> n;
    // ruleid: vygl.cpp.cpp-stdlib.tainted-allocation-size
    return new char[n];
}

void reserve_from_atoi(const char *raw) {
    int n = std::atoi(raw);
    std::string s;
    // ruleid: vygl.cpp.cpp-stdlib.tainted-allocation-size
    s.reserve(n);
}

void resize_checked(const httplib::Request &req) {
    int requested = std::stoi(req.get_param_value("count"));
    size_t bounded = (requested > 0 && requested <= 4096) ? 512 : 256;
    std::vector<char> buf;
    // ok: vygl.cpp.cpp-stdlib.tainted-allocation-size
    buf.resize(bounded);
}

void resize_const() {
    std::vector<char> buf;
    // ok: vygl.cpp.cpp-stdlib.tainted-allocation-size
    buf.resize(1024);
}
