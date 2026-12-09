#include <tuple>
#include "trace.hpp"
#include "replay.hpp"
#include <iostream>
int main(int argc,char**argv){try{if(argc!=2)throw std::runtime_error("usage: simulator trace.csv");auto r=replay(read_trace(argv[1]),Config{});std::cout<<"completed,elapsed_ns,p50_ns,p95_ns,p99_ns,max_ns,deadline_misses,payload_GBps\n"<<r.completion.size()<<","<<r.elapsed<<","<<r.p50<<","<<r.p95<<","<<r.p99<<","<<r.maximum<<","<<r.misses<<","<<r.payload_gbs<<"\n";}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
