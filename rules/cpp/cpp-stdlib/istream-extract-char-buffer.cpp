#include <iostream>
#include <iomanip>
#include <string>

void read_name() {
    char name[32];
    // ruleid: vygl.cpp.cpp-stdlib.istream-extract-char-buffer
    std::cin >> name;
}

void read_token(std::istream &in) {
    char token[16];
    // ruleid: vygl.cpp.cpp-stdlib.istream-extract-char-buffer
    in >> token;
}

void read_bounded() {
    char name[32];
    // ok: vygl.cpp.cpp-stdlib.istream-extract-char-buffer
    std::cin >> std::setw(sizeof(name)) >> name;
}

void read_string() {
    std::string name;
    // ok: vygl.cpp.cpp-stdlib.istream-extract-char-buffer
    std::cin >> name;
}
