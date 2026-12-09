#pragma once
#include <string>
#include <cstdint>
struct Transaction{std::uint64_t time,uid;std::string source,destination,kind;std::uint64_t payload,domain,priority,service,deadline;};
