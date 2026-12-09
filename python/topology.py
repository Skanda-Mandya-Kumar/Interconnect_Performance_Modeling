from collections import deque
def mesh(x,y):
    if min(x,y)<1:raise ValueError("geometry")
    return {(i,j):[(a,b) for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if 0<=a<x and 0<=b<y] for i in range(x) for j in range(y)}
def shortest(graph,source,dest):
    q=deque([(source,)]);seen={source}
    while q:
        p=q.popleft()
        if p[-1]==dest:return p
        for n in graph[p[-1]]:
            if n not in seen:seen.add(n);q.append(p+(n,))
    raise ValueError("unreachable")
def xy(source,dest):
    x,y=source;a,b=dest;p=[source]
    while x!=a:x+=1 if a>x else -1;p.append((x,y))
    while y!=b:y+=1 if b>y else -1;p.append((x,y))
    return p
