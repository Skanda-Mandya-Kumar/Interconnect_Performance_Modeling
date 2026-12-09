from collections import Counter,defaultdict
from packets import wire_bytes
from metrics import percentile
def characterize(trace,window_ns=100,observation_ns=None):
    if window_ns<=0:raise ValueError("window")
    if not trace:return {}
    start=min(t.time_ns for t in trace);span=observation_ns or max(t.time_ns for t in trace)-start+1
    if span<=max(t.time_ns for t in trace)-start:raise ValueError("observation interval")
    n=(span+window_ns-1)//window_ns
    bins=defaultdict(Counter);total=Counter();kinds=Counter()
    for t in trace:
        req,resp=wire_bytes(t);kinds[t.kind]+=1
        for a,b,v in ((t.source,t.destination,req),(t.destination,t.source,resp)):
            key=a+"->"+b;total[key]+=v;bins[key][(t.time_ns-start)//window_ns]+=v
    # Response bytes are attributed to request arrival: offered demand, not measured response timing.
    return {"observation_ns":span,"window_ns":window_ns,"types":dict(kinds),"directions":{k:{"bytes":v,"average_GBps":v/span,"peak_window_GBps":max(bins[k].values())/window_ns,"p99_window_GBps":percentile([bins[k][i]/window_ns for i in range(n)],99)} for k,v in total.items()}}
