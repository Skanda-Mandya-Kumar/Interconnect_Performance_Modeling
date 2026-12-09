#include <tuple>
#pragma once
#include "transaction.hpp"
#include <fstream>
#include <sstream>
#include <vector>
#include <set>
#include <algorithm>
#include <stdexcept>
inline std::vector<Transaction> read_trace(const std::string& path){
 std::ifstream f(path);if(!f)throw std::runtime_error("open trace");std::string line;std::getline(f,line);if(!line.empty()&&line.back()=='\r')line.pop_back();if(line!="time_ns,uid,source,destination,kind,payload,domain,priority,service_ns,deadline_ns")throw std::runtime_error("header");
 std::vector<Transaction> out;std::set<std::uint64_t> ids;
 while(std::getline(f,line)){if(!line.empty()&&line.back()=='\r')line.pop_back();if(line.empty())continue;std::stringstream ss(line);std::vector<std::string> a;std::string x;while(std::getline(ss,x,','))a.push_back(x);if(a.size()!=10)throw std::runtime_error("columns");auto n=[&](int i){if(a[i].empty()||a[i].find_first_not_of("0123456789")!=std::string::npos)throw std::runtime_error("number");return std::stoull(a[i]);};Transaction t{n(0),n(1),a[2],a[3],a[4],n(5),n(6),n(7),n(8),n(9)};if(!ids.insert(t.uid).second||t.source.empty()||t.destination.empty()||t.source==t.destination||(t.kind!="read"&&t.kind!="write"&&t.kind!="atomic"&&t.kind!="snoop"&&t.kind!="barrier"))throw std::runtime_error("transaction");out.push_back(t);}
 std::sort(out.begin(),out.end(),[](auto&a,auto&b){return std::tie(a.time,a.uid)<std::tie(b.time,b.uid);});return out;
}
