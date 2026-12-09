#pragma once
#include "transaction.hpp"
#include <utility>
inline std::pair<std::uint64_t,std::uint64_t> wire_bytes(const Transaction&t){if(t.kind=="read"||t.kind=="snoop")return {16,16+t.payload};if(t.kind=="write")return {16+t.payload,16};if(t.kind=="atomic")return {16+t.payload,16+t.payload};return {16,16};}
