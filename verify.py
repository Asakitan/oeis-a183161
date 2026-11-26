from collections import deque
from math import comb
ONE={(0,0,0):1}
def mul(p,q):
    out={}
    for a,c in p.items():
        for b,d in q.items():
            t=tuple(i+j for i,j in zip(a,b))
            out[t]=(out.get(t,0)+c*d)%4
    return {t:v for t,v in out.items() if v}
def freeze(p):return tuple(sorted(p.items()))
f={(0,0,0):1,(0,2,-1):-1,(0,2,0):-2,(0,2,1):-1}
g={(0,0,0):1,**{(1,i-1,0):-comb(3,i) for i in range(4)}}
q=mul(f,g); q2=mul(q,q)
root=freeze(mul({(0,0,0):1,(0,1,0):-2},q))
def transition(p,i):
    h=mul(dict(p),q2)
    return freeze({((a-i)//2,b//2,c//2):v for (a,b,c),v in h.items()
                   if a%2==i and b%2==0 and c%2==0})
def output(p):
    ans=0
    for (a,b,c),v in p:
        if a==0 and b<=0 and b%2==0:
            j=-b//2
            if 0<=j-c<=2*j:ans+=v*(j+1)*comb(2*j,j-c)
    return ans%4
if __name__=='__main__':
    states=[root]; ids={root:0}; trans=[]
    for p in states:
        row=[]
        for i in (0,1):
            t=transition(p,i)
            if t not in ids:ids[t]=len(states);states.append(t)
            row.append(ids[t])
        trans.append(row)
    table=[(r[0],r[1],output(p)) for p,r in zip(states,trans)]
    assert table==[(0,1,1),(2,3,1),(0,1,1),(4,5,2),(6,7,2),(4,5,2),(6,4,2),(7,7,0)]
    print(len(states),sorted(set(map(output,states))))
    print([(i,*r,output(p)) for i,(p,r) in enumerate(zip(states,trans))])
