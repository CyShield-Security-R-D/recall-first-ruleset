#include <regex>
#include <string>

bool validate_nested(const std::string &input) {
    // ruleid: vygl.cpp.cpp-stdlib.regex-redos-pattern
    std::regex re("(a+)+$");
    return std::regex_match(input, re);
}

bool validate_star(const std::string &input) {
    // ruleid: vygl.cpp.cpp-stdlib.regex-redos-pattern
    std::regex re = "(.*)*";
    return std::regex_search(input, re);
}

bool validate_alt(const std::string &input) {
    // ruleid: vygl.cpp.cpp-stdlib.regex-redos-pattern
    return std::regex_match(input, std::regex("(a|aa)+"));
}

bool validate_inline(const std::string &input) {
    // ruleid: vygl.cpp.cpp-stdlib.regex-redos-pattern
    return std::regex_search(input, std::regex("(\\d+)+"));
}

bool validate_safe(const std::string &input) {
    // ok: vygl.cpp.cpp-stdlib.regex-redos-pattern
    std::regex re("^[a-z0-9_]+$");
    return std::regex_match(input, re);
}

bool validate_simple(const std::string &input) {
    // ok: vygl.cpp.cpp-stdlib.regex-redos-pattern
    std::regex re("\\d{1,9}");
    return std::regex_match(input, re);
}
