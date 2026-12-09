#pragma once
#include "config.hpp"
#include "packets.hpp"
#include "metrics.hpp"
#include <map>
#include <tuple>
#include <limits>
#include <algorithm>
struct Result{std::map<std::uint64_t,std::uint64_t> completion;std::uint64_t elapsed=0,p50=0,p95=0,p99=0,maximum=0,misses=0,peak=0;double payload_gbs=0;};
inline Result replay(std::vector<Transaction> trace,const Config&c){
 using U=std::uint64_t;using Key=std::pair<std::string,std::string>;double rate=c.rate();Result r;std::sort(trace.begin(),trace.end(),[](auto&a,auto&b){return std::tie(a.time,a.uid)<std::tie(b.time,b.uid);});std::map<Key,U> free;std::map<std::string,unsigned> inflight;std::vector<Transaction> waiting;std::vector<std::pair<U,Transaction>> active;size_t next=0;U now=0;
 auto send=[&](const std::string&a,const std::string&b,U bytes,U ready){auto&f=free[{a,b}];f=std::max(f,ready)+U(std::ceil(bytes/rate));return f+c.propagation;};
 auto older=[](const Transaction&a,const Transaction&b){return a.source==b.source&&std::tie(a.time,a.uid)<std::tie(b.time,b.uid);};
 auto blocks=[&](const Transaction&a,const Transaction&b){return older(a,b)&&(a.kind=="barrier"||b.kind=="barrier"||c.ordering=="strict"||(c.ordering=="per_id"&&a.domain==b.domain));};
 auto before=[&](const Transaction&a,const Transaction&b){if(c.arbitration=="priority"&&a.priority!=b.priority)return a.priority>b.priority;if(c.arbitration=="deadline"){U x=a.deadline?a.time+a.deadline:std::numeric_limits<U>::max(),y=b.deadline?b.time+b.deadline:std::numeric_limits<U>::max();if(x!=y)return x<y;return a.uid<b.uid;}return std::tie(a.time,a.uid)<std::tie(b.time,b.uid);};
 while(next<trace.size()||!waiting.empty()||!active.empty()){
 for(auto i=active.begin();i!=active.end();)if(i->first<=now){r.completion[i->second.uid]=i->first;--inflight[i->second.source];i=active.erase(i);}else ++i;
 while(next<trace.size()&&trace[next].time<=now&&waiting.size()<c.buffer)waiting.push_back(trace[next++]);r.peak=std::max(r.peak,U(waiting.size()));
 auto best=waiting.end();for(auto i=waiting.begin();i!=waiting.end();++i){if(inflight[i->source]>=c.credits)continue;bool blocked=false;for(auto&a:waiting)blocked|=blocks(a,*i);for(auto&a:active)blocked|=blocks(a.second,*i);if(!blocked&&(best==waiting.end()||before(*i,*best)))best=i;}
 if(best!=waiting.end()){auto t=*best;waiting.erase(best);auto [req,resp]=wire_bytes(t);U a=send(t.source,t.destination,req,now);U end=send(t.destination,t.source,resp,a+t.service);active.emplace_back(end,t);++inflight[t.source];continue;}
 if(next==trace.size()&&waiting.empty()&&active.empty())break;U future=std::numeric_limits<U>::max();for(auto&a:active)future=std::min(future,a.first);if(next<trace.size()&&waiting.size()<c.buffer&&trace[next].time>now)future=std::min(future,trace[next].time);if(future==std::numeric_limits<U>::max())throw std::runtime_error("no progress");now=future;
 }
 std::vector<U> lat;U bytes=0,end=0;for(auto&t:trace){U finish=r.completion.at(t.uid),l=finish-t.time;lat.push_back(l);end=std::max(end,finish);bytes+=t.payload;r.misses+=t.deadline&&l>t.deadline;}r.elapsed=trace.empty()?0:end-trace.front().time;r.p50=percentile(lat,50);r.p95=percentile(lat,95);r.p99=percentile(lat,99);r.maximum=percentile(lat,100);r.payload_gbs=double(bytes)/std::max(U(1),r.elapsed);return r;
}
