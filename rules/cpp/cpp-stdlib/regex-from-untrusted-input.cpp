#include <regex>
#include <cstdlib>
#include <iostream>
#include <string>

bool match_env_pattern(const std::string &subject) {
    std::string pat = std::getenv("FILTER_REGEX");
    // ruleid: vygl.cpp.cpp-stdlib.regex-from-untrusted-input
    std::regex re(pat);
    return std::regex_search(subject, re);
}

bool match_argv_pattern(int argc, char **argv, const std::string &subject) {
    std::string pat = argv[1];
    // ruleid: vygl.cpp.cpp-stdlib.regex-from-untrusted-input
    std::regex re = pat;
    return std::regex_match(subject, re);
}

bool match_stdin_pattern(const std::string &subject) {
    std::string pat;
    std::getline(std::cin, pat);
    // ruleid: vygl.cpp.cpp-stdlib.regex-from-untrusted-input
    return std::regex_search(subject, std::regex(pat));
}

bool match_fixed(const std::string &subject) {
    // ok: vygl.cpp.cpp-stdlib.regex-from-untrusted-input
    std::regex re("^[a-z]+$");
    return std::regex_match(subject, re);
}
