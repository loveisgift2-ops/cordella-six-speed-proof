"""Exact lower and upper certificates for all twelve physical inputs, Python 3.10+."""
from math import lcm
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
def distance(x):return min(x%1,(-x)%1)
def solve(W):
    ds={u+v for u,v in combinations(W,2)}|{2*u for u in W}
    times={F(i,q) for q in ds for i in range(q//2+1)}
    r,t=max((min(distance(w*t) for w in W),-t) for t in times)
    t=-t
    p,q=r.numerator,r.denominator
    D=lcm(*W)*q
    arcs=sorted(((j*q-p)*(D//(q*w)),(j*q+p)*(D//(q*w)),w,j) for w in W for j in range(w+1))
    # Emit a compact covering chain. Each closed interval starts before the last ends.
    end=0;pos=0;cover=[]
    while end<D:
        opt=None
        while pos<len(arcs) and arcs[pos][0]<=end:
            row=arcs[pos];pos+=1
            if opt is None or row[1]>opt[1]:opt=row
        assert opt is not None and opt[1]>end
        end=opt[1];cover.append(list(opt[2:]))
    assert min(distance(w*t) for w in W)==r
    return dict(W=W,value=str(r),attained_at=str(t),cover=cover)
def check(v):
    W,r,t=v['W'],F(v['value']),F(v['attained_at'])
    assert min(distance(w*t) for w in W)==r
    reach=F(0)
    for w,j in v['cover']:
        assert w in W and (j-r)/w<=reach<=(j+r)/w
        reach=(j+r)/w
    assert reach>=1
def main():
    root=Path(__file__).resolve().parent
    U=set()
    for k in (3,4):
        row=json.loads((root/'checks'/'cross210'/f'PHYSICAL_{k}.json').read_text())
        U.update(tuple(x[0]) for x in row['clocks']+row['peaks'])
    results=[solve(w) for w in sorted(U)]
    for v in results:check(v)
    assert len(U)==12
    out=root/'twelve_values.json'
    if out.exists():assert json.loads(out.read_text())==json.loads(json.dumps(results))
    else:out.write_text(json.dumps(results,indent=1)+'\n')
    for v in results:print(v['W'],v['value'],v['attained_at'],len(v['cover']))
if __name__=='__main__':main()

