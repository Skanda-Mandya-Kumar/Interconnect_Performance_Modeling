import math
def percentile(values,p):
    if not 0<=p<=100:raise ValueError("percentile")
    if not values:return 0
    s=sorted(values);return s[max(0,math.ceil(len(s)*p/100)-1)]
def bdp_outstanding(bw_gbs,rtt_ns,payload):
    if payload<=0:raise ValueError("payload")
    return math.ceil(bw_gbs*rtt_ns/payload)
