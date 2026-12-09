from itertools import product
from dataclasses import asdict
from config import Config
from replay import replay
def sweep(trace,target_ns=250,min_gbs=0,allowed_ordering=("per_id",)):
    rows=[]
    for w,f,c,b,o in product((64,128,256,512),(1,2),(8,32),(8,32),allowed_ordering):
        cfg=Config(w,f,5,c,b,o)
        m=replay(trace,cfg)
        # Proxy only; no technology-specific PPA claim.
        cost=w*b+64*c
        rows.append({"config":asdict(cfg),"metrics":{k:v for k,v in m.items() if k!="completion"},"cost_proxy":cost,"feasible":m["p99_ns"]<=target_ns and m["payload_GBps"]>=min_gbs and m["deadline_misses"]==0})
    return sorted(rows,key=lambda r:(not r["feasible"],r["cost_proxy"],r["metrics"]["p99_ns"]))
