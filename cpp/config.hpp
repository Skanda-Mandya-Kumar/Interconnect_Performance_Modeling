#pragma once
#include <string>
#include <stdexcept>
struct Config{unsigned width=128;double ghz=1;unsigned propagation=5,credits=16,buffer=16;std::string ordering="per_id",arbitration="fifo";double rate()const{if(!width||width%8||!(ghz>0)||!credits||!buffer||(ordering!="strict"&&ordering!="per_id"&&ordering!="relaxed")||(arbitration!="fifo"&&arbitration!="priority"&&arbitration!="deadline"))throw std::invalid_argument("config");return width*ghz/8;}};
