import heapq,math
from collections import defaultdict
from packets import wire_bytes
from metrics import percentile
def replay(trace,c):
    pending=list(sorted(trace,key=lambda t:(t.time_ns,t.uid)));active=[];waiting=[];done={};free=defaultdict(int);inflight=defaultdict(int);busy=defaultdict(int);peak=0;stall=0;now=0;seq=0
    def send(a,b,n,ready):
        key=(a,b);start=max(ready,free[key]);duration=math.ceil(n/c.bytes_per_ns);free[key]=start+duration;busy[key]+=duration;return free[key]+c.propagation_ns
    def eligible(t):
        if inflight[t.source]>=c.credits:return False
        older=[x for x in waiting if x.source==t.source and (x.time_ns,x.uid)<(t.time_ns,t.uid)]+[x[2] for x in active if x[2].source==t.source and (x[2].time_ns,x[2].uid)<(t.time_ns,t.uid)]
        if any(x.kind=="barrier" for x in older) or (t.kind=="barrier" and older):return False
        return not any(c.ordering=="strict" or (c.ordering=="per_id" and x.domain==t.domain) for x in older)
    while pending or waiting or active:
        while active and active[0][0]<=now:
            end,_,t=heapq.heappop(active);done[t.uid]=end;inflight[t.source]-=1
        while pending and pending[0].time_ns<=now and len(waiting)<c.buffer_entries:waiting.append(pending.pop(0))
        peak=max(peak,len(waiting))
        candidates=[t for t in waiting if eligible(t)]
        if candidates:
            key=lambda t:(t.time_ns,t.uid)
            if c.arbitration=="priority":key=lambda t:(-t.priority,t.time_ns,t.uid)
            if c.arbitration=="deadline":key=lambda t:(t.time_ns+t.deadline_ns if t.deadline_ns else math.inf,t.uid)
            t=min(candidates,key=key);waiting.remove(t);req,resp=wire_bytes(t)
            arrival=send(t.source,t.destination,req,now)
            end=send(t.destination,t.source,resp,arrival+t.service_ns)
            seq+=1;heapq.heappush(active,(end,seq,t));inflight[t.source]+=1;continue
        if not(pending or waiting or active):break
        times=[active[0][0]] if active else []
        if pending and len(waiting)<c.buffer_entries and pending[0].time_ns>now:times.append(pending[0].time_ns)
        if not times:raise RuntimeError("no progress")
        nxt=min(times);stall+=int(bool(waiting))*max(0,nxt-now);now=nxt
    lat=[done[t.uid]-t.time_ns for t in trace];span=max(done.values(),default=0)-min((t.time_ns for t in trace),default=0)
    return {"completed":len(done),"elapsed_ns":span,"p50_ns":percentile(lat,50),"p95_ns":percentile(lat,95),"p99_ns":percentile(lat,99),"max_ns":max(lat,default=0),"deadline_misses":sum(t.deadline_ns>0 and done[t.uid]-t.time_ns>t.deadline_ns for t in trace),"peak_waiting":peak,"blocked_time_ns":stall,"payload_GBps":sum(t.payload for t in trace)/max(1,span),"completion":done,"direction_busy_ns":{a+"->"+b:v for (a,b),v in busy.items()}}
