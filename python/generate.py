import csv,sys,random
from dataclasses import asdict
from trace import Transaction
def generate(n=200,seed=42):
    r=random.Random(seed);out=[]
    for i in range(n):
        src=["cpu","gpu","npu","dma"][i%4];size={"cpu":64,"gpu":256,"npu":512,"dma":1024}[src]
        out.append(Transaction(i//16*100+i%16, i,src,"memory","read" if r.random()<.7 else "write",size,i%8,2 if src=="cpu" else 0,30,250 if src=="cpu" else 1000))
    return out
if __name__=="__main__":
    rows=[asdict(t) for t in generate(int(sys.argv[1]) if len(sys.argv)>1 else 200)]
    w=csv.DictWriter(sys.stdout,fieldnames=list(Transaction.__dataclass_fields__));w.writeheader();w.writerows(rows)
