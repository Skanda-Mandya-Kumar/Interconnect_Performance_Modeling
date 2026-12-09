#pragma once
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdint>
inline std::uint64_t percentile(std::vector<std::uint64_t> v,double p){if(v.empty())return 0;std::sort(v.begin(),v.end());return v[std::max(1.0,std::ceil(v.size()*p/100))-1];}
