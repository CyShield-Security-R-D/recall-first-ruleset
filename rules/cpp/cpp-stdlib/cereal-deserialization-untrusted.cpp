#include <cereal/archives/json.hpp>
#include <cereal/archives/binary.hpp>
#include <httplib.h>
#include <sstream>
#include <fstream>
#include <string>

struct Account { int id; std::string name; };

void load_json(const httplib::Request &req) {
    std::istringstream iss(req.body);
    // ruleid: vygl.cpp.cpp-stdlib.cereal-deserialization-untrusted
    cereal::JSONInputArchive ar(iss);
    Account a;
    ar(a);
}

void load_binary(const std::string &payload) {
    std::istringstream iss(payload);
    // ruleid: vygl.cpp.cpp-stdlib.cereal-deserialization-untrusted
    cereal::BinaryInputArchive ar(iss);
    Account a;
    ar(a);
}

void save_json(const Account &a) {
    std::ofstream ofs("acct.json");
    // ok: vygl.cpp.cpp-stdlib.cereal-deserialization-untrusted
    cereal::JSONOutputArchive ar(ofs);
    ar(a);
}
