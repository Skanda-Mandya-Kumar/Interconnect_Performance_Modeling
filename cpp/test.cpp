#include "replay.hpp"
#include <stdexcept>
int main(){Transaction t{0,0,"cpu","mem","read",64,0,0,10,100};auto r=replay({t},Config{});if(r.p99!=26)throw std::runtime_error("single timing");t.uid=1;Transaction a=t;a.uid=0;r=replay({a,t},Config{});if(r.completion.at(1)!=52)throw std::runtime_error("ordering");}
