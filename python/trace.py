import csv
from dataclasses import dataclass
@dataclass(frozen=True)
class Transaction:
    time_ns:int
    uid:int
    source:str
    destination:str
    kind:str
    payload:int
    domain:int
    priority:int
    service_ns:int
    deadline_ns:int
    def __post_init__(self):
        if self.kind not in ("read","write","atomic","barrier","snoop") or min(self.time_ns,self.uid,self.payload,self.domain,self.priority,self.service_ns,self.deadline_ns)<0 or not self.source or not self.destination or self.source==self.destination:raise ValueError("invalid transaction")
def read_trace(path):
    with open(path,newline="") as f:
        rows=[Transaction(int(r["time_ns"]),int(r["uid"]),r["source"],r["destination"],r["kind"],int(r["payload"]),int(r["domain"]),int(r["priority"]),int(r["service_ns"]),int(r["deadline_ns"])) for r in csv.DictReader(f)]
    if len({r.uid for r in rows})!=len(rows):raise ValueError("duplicate uid")
    return sorted(rows,key=lambda r:(r.time_ns,r.uid))
