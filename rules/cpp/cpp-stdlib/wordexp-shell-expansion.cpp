#include <cstdlib>
#include <cstdio>
#include <iostream>
#include <string>
#include <wordexp.h>

void expand_from_env() {
    std::string pat = std::getenv("GLOB");
    wordexp_t p;
    // ruleid: vygl.cpp.cpp-stdlib.wordexp-shell-expansion
    wordexp(pat.c_str(), &p, 0);
    wordfree(&p);
}

void expand_from_argv(char **argv) {
    std::string pat = argv[1];
    wordexp_t p;
    // ruleid: vygl.cpp.cpp-stdlib.wordexp-shell-expansion
    wordexp(pat.c_str(), &p, 0);
    wordfree(&p);
}

void expand_from_stdin() {
    std::string line;
    std::getline(std::cin, line);
    wordexp_t p;
    // ruleid: vygl.cpp.cpp-stdlib.wordexp-shell-expansion
    ::wordexp(line.c_str(), &p, 0);
    wordfree(&p);
}

void expand_constant() {
    wordexp_t p;
    // ok: vygl.cpp.cpp-stdlib.wordexp-shell-expansion
    wordexp("/var/log/*.log", &p, 0);
    wordfree(&p);
}
