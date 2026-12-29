import json, math, sys
from fractions import Fraction as F
CASES=[('one_year',12,.002,.01,.003),('ten_year',120,.001,.005,.002),('no_decrements',12,0,0,.003),('one_month',1,.02,.1,.01),('no_lapse_discount',24,.003,0,0)]
FIELDS=['pv_premiums','pv_claims','pv_net']
def oracle(c):
    _,n,q,l,i=c
    q,l,i=map(lambda x:F(str(x)),(q,l,i))
    v=1/(1+i); r=(1-q)*(1-l)*v
    a=n if r==1 else (1-r**n)/(1-r)
    p=100*a; d=100000*q*v*a
    return dict(zip(FIELDS,map(float,(p,d,p-d))))
def projection(c):
    _,n,q,l,i=c; s=1.; p=d=0.
    for t in range(n):
        p+=100*s/(1+i)**t; d+=100000*s*q/(1+i)**(t+1); s=(s-s*q)*(1-l)
    return dict(zip(FIELDS,(p,d,p-d)))
def score(data):
    results={}
    for c in CASES:
        for k,v in oracle(c).items():
            x=data.get(c[0],{}).get(k) if isinstance(data.get(c[0],{}),dict) else None
            results[c[0]+'.'+k]=type(x) in (int,float) and math.isfinite(x) and abs(x-v)<=.005000001
    return results
if __name__=='__main__':
    if sys.argv[1:]==['--self-test']:
        data={c[0]:projection(c) for c in CASES}; assert all(score(data).values()); assert not any(score({}).values()); data['one_month']['pv_claims']+=1; assert sum(score(data).values())==14; print('15/15 reference checks; missing and corrupted answer tests passed')
    else:
        with open(sys.argv[1]) as f: data=json.load(f)
        r=score(data); print(json.dumps({'passed':sum(r.values()),'total':len(r),'checks':r},indent=2))
