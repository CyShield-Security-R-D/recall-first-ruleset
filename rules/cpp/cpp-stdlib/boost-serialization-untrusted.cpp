#include <boost/archive/text_iarchive.hpp>
#include <boost/archive/text_oarchive.hpp>
#include <boost/archive/binary_iarchive.hpp>
#include <httplib.h>
#include <sstream>
#include <iostream>
#include <fstream>
#include <string>

struct Account { int id; std::string name; };

void load_from_request(const httplib::Request &req) {
    std::istringstream iss(req.body);
    boost::archive::text_iarchive ar(iss);
    Account a;
    // ruleid: vygl.cpp.cpp-stdlib.boost-serialization-untrusted
    ar >> a;
}

void load_from_stream() {
    std::stringstream ss;
    std::string data;
    std::getline(std::cin, data);
    ss << data;
    boost::archive::binary_iarchive iar(ss);
    Account a;
    // ruleid: vygl.cpp.cpp-stdlib.boost-serialization-untrusted
    iar >> a;
}

void serialize_out(const Account &a) {
    std::ofstream ofs("acct.dat");
    boost::archive::text_oarchive oar(ofs);
    // ok: vygl.cpp.cpp-stdlib.boost-serialization-untrusted
    oar << a;
}

void read_int_from_console() {
    int n;
    // ok: vygl.cpp.cpp-stdlib.boost-serialization-untrusted
    std::cin >> n;
}
