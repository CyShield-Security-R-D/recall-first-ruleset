#include <vector>
#include <string>
#include <iostream>
#include <cstdlib>

int read_vector(const std::vector<int> &v, const std::string &raw) {
    int idx = std::stoi(raw);
    // ruleid: vygl.cpp.cpp-stdlib.tainted-container-index
    return v[idx];
}

char read_string(const std::string &s, const char *raw) {
    int idx = std::atoi(raw);
    // ruleid: vygl.cpp.cpp-stdlib.tainted-container-index
    return s[idx];
}

int read_from_cin(const std::vector<int> &v) {
    int idx;
    std::cin >> idx;
    // ruleid: vygl.cpp.cpp-stdlib.tainted-container-index
    return v[idx];
}

int read_checked(const std::vector<int> &v, const std::string &raw) {
    int idx = std::stoi(raw);
    // ok: vygl.cpp.cpp-stdlib.tainted-container-index
    return v.at(idx);
}

int read_constant(const std::vector<int> &v) {
    // ok: vygl.cpp.cpp-stdlib.tainted-container-index
    return v[0];
}
