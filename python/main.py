import argparse,json
from trace import read_trace
from analyze import characterize
from config import Config
from replay import replay
from sweep import sweep
from specification import specification
def main():
    p=argparse.ArgumentParser();p.add_argument("trace");p.add_argument("--window",type=int,default=100);p.add_argument("--target",type=float,default=250);p.add_argument("--min-gbs",type=float,default=0);p.add_argument("--sweep",action="store_true");a=p.parse_args()
    t=read_trace(a.trace);out={"characterization":characterize(t,a.window),"baseline":replay(t,Config())}
    if a.sweep:out["specification"]=specification(t,sweep(t,a.target,a.min_gbs),{"p99_ns":a.target,"min_payload_GBps":a.min_gbs})
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
