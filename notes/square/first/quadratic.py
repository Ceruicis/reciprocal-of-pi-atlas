"""Exact certificates for triangle square completions in two real quadratic fields."""
from fractions import Fraction as Q
from math import prod,factorial,gcd,lcm,isqrt
from collections import Counter
from pathlib import Path
import sys
import json
class S:
    d=2
    def __init__(self,a=0,b=0):
        if isinstance(a,S): self.a,self.b=a.a,a.b
        else:self.a,self.b=Q(a),Q(b)
    def __add__(self,o):
        o=S(o)
        return S(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return S(-self.a,-self.b)
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return o+(-self)
    def __mul__(self,o):
        if not isinstance(o,S):return S(self.a*o,self.b*o)
        return S(self.a*o.a+self.d*self.b*o.b,self.b*o.a+self.a*o.b)
    __rmul__=__mul__
    def __truediv__(self,o):
        if not isinstance(o,S):return S(self.a/o,self.b/o)
        return (self*S(o.a,-o.b))/(o.a**2-self.d*o.b**2)
    def __rtruediv__(self,o):return S(o)/self
    def __pow__(self,n):
        if n<0:return S(1)/(self**(-n))
        return prod((self for _ in range(n)),start=S(1))
    def __bool__(self):return bool(self.a or self.b)
    def __eq__(self,o):return not (self-o)
    def __lt__(self,o):
        z=self-o
        if z.a*z.b>=0:return z.a+z.b<0
        return (z.a<0)==(z.a**2>z.d*z.b**2)
    def __gt__(self,o):return S(o)<self
    def __abs__(self):return self if self>0 else -self
    def __str__(self):
        if not self.b:return str(self.a)
        t='+' if self.b>0 and self.a else ''
        v=str(self.a) if self.a else ''
        return v+t+str(self.b)+'*sqrt('+str(self.d)+')'
    __repr__=__str__
    def pair(self):return [str(self.a),str(self.b)]

def kernel(A,B,M,X):
    d=Counter()
    for L,r in [(A+B,1),(M-X,1),(-X,-1)]:
        if L<0:r=-r; L=-L
        for j in range(L):d[Q(2*j+1,2*L)]+=r
    for L in [A,B,M]:
        for j in range(1,L+1):d[Q(j,L)]-=1
    assert d[1]==-3
    d[1]=0
    upper=sorted((+d).elements());lower=sorted((-d).elements())
    assert len(upper)==len(lower)+3
    assert set(upper).isdisjoint(lower)
    d[1]=-3
    for t in list(d):
        if t==1 or d[t]!=-3:continue
        assert any(d[(z+t)%1 or 1]!=k for z,k in list(d.items()))
    return upper,lower

def slopes(m,A,B):
    if m==3:return A+2*B,2*B-A
    return 2*A+m*B,3*A-B

def system(m,A,B,branch):
    assert gcd(A,B)==1 and min(A,B)>0 and branch in (-1,1)
    S.d=5 if m==1 else 2
    rt=S(0,branch)
    L=A+B
    M,X=slopes(m,A,B)
    lines=[]
    if m==3:
        u,v,h=3-2*rt,S(1),S(1)
        assert [-1,3-u,-2]==[-1,2*rt,-rt*rt]
        for a in range(1,B+1):
            for i,c in enumerate([u,u*rt]):lines.append((i-2,0,a,c))
        for a in range(1-A,1):
            for i,c in enumerate([u,-rt]):lines.append((i-2,2,a,c))
    else:
        if m==2:
            u=v=(2-rt)/4
            p,r,h=S(-1),-rt/2,2*u
        else:
            assert m==1 and branch==1
            u,v,p,r=(rt-1)/8,rt-2,1-rt,S(-1)
            h=u
        assert [h,2*h*p,h*(p*p+2*r),2*h*p*r,h*r*r]==[u+v*(m==2),-4*u+v*(m==1),6*u-1,-4*u+1,u]
        for s in range(1,B+1):
            for i,cc in enumerate([4+2*p,2*p+4*r]):
                if cc:lines.append((i-2,3,s,-u*cc))
        for s in range(1-A,1):
            for i,cc in enumerate([m-2,m*p,(m+2)*r]):
                if cc:lines.append((i-m-1,0,s,v*cc))
    assert u>0 and v>0 and h>0
    q=(u**A*v**B*Q(L**L,A**A*B**B)*Q((-1)**M,M**M)*Q(X)**X/Q(X-M)**(X-M))
    assert abs(q)<1
    upper,lower=kernel(A,B,M,X)
    def moment(line):
        p,b,r,coef=line
        w=(r*pow(A,-1,L)+1)%L-1
        i=(A*w-r)//L
        j=(B*w+r)//L
        assert B*i-A*j==-r and i+j==w
        assert (i,j)==(-1,0) if r==B else (0<=i<A and 0<=j<B)
        z,g=slopes(m,i,j)
        return i,j,z-p,g+b-1,coef
    return q,upper,lower,u,v,h,list(map(moment,lines))
half=Q(1,2)
def poly(factors,den):
    t=[Q(1)]
    for y in set(factors)|set(den):
        k=factors.get(y,0)+den.get(y,0)
        assert k>=0
        for _ in range(k):t=[a*y+b for a,b in zip(t+[0],[0]+t)]
    return t
def ratio(m,A,B,low,u,v,line,l):
    L=A+B;M,X=slopes(m,A,B)
    i,j,z,g,c=line
    i+=A*l;j+=B*l;z+=M*l;g+=X*l
    t=2*c*u**i*v**j
    fac=Counter()
    def rf(a,b,k,x=1):
        nonlocal t
        if k<0:return rf(a,b+k,-k,-x)
        for r in range(k):
            if a:
                t*=Q(a)**x
                fac[Q(b+r,a)]+=x
            else:t*=Q(b+r)**x
    for r in low:fac[r]+=1;t/=r
    rf(L,half,i+j+1)
    rf(A,1,i,-1);rf(B,1,j,-1)
    rf(M-X,half,z-g);rf(-X,half,-g,-1);rf(M,1,z,-1)
    return t,fac
def rise(a,n):return prod(a+i for i in range(n))
def initial(m,A,B,u,v,line,l):
    i,j,z,g,c=line
    i+=A*l;j+=B*l;M,X=slopes(m,A,B);z+=M*l;g+=X*l
    if min(i,j,z)<0:return S(0)
    return c*u**i*v**j*rise(3*half,i+j)*rise(half-g,z)/(factorial(i)*factorial(j)*factorial(z))

# (field m, A, B), with m=2 for Q(sqrt(2)) and m=1 for Q(sqrt(5)).
# Intervals [a,b] below represent [a/D,b/D]. Round outwards only.
def box(z,D):
    a,b=z.a,z.b
    r=isqrt(S.d*D*D)
    l,h=sorted((a*D+b*r,a*D+b*(r+1)))
    return l//1,-((-h)//1)

def times(r,s,D):
    p=[u*v for u in r for v in s]
    return min(p)//D,-((-max(p))//D)

def bound(r):return max(abs(t) for t in r)

def quantize(P,q,up,low,height):
    # The normalized integral times pi*sqrt(height) is an integer in (1,3).
    D=10**70
    t=(D,D);part=(0,0);qp=box(q,D);C=list(box(z,D) for z in P)
    for n in range(6000):
        weights=tuple(sum(c*n**i for i,c in enumerate(col)) for col in zip(*C))
        term=times(t,weights,D)
        part=tuple(r+s for r,s in zip(part,term))
        ratio=prod(n+a for a in up)/prod(n+1+a for a in low)/(n+1)**3
        assert 0<ratio<1
        l,h=times(t,qp,D)
        t=(l*ratio//1,-((-h*ratio)//1))
        N=n+1
        R=Q(bound(qp),D)*Q(N+1,N)**(len(P)-1)
        if R>=1:continue
        e=Q(bound(t),D)*sum(bound(c)*N**i for i,c in enumerate(C))/(1-R)
        # 3<pi<22/7, part and e still scaled by D
        if part[0]>e and height*(3*(part[0]-e))**2>D**2 and height*(22*(part[1]+e))**2<(21*D)**2:return N
    raise ArithmeticError('integer not isolated')

cases=[(2,1,3),(2,2,3),(1,1,3),(1,1,4),(1,3,4),(1,2,3),(1,3,2),(2,3,5),(2,1,5),(1,3,1),(2,2,3,-1),(2,3,5,-1),
       (3,2,3),(3,3,1),(3,3,2),(3,1,4),(3,1,3),(3,1,4,-1),(3,1,3,-1),(3,4,1)]

def certificate(m,A,B,branch=1):
    q,up,low,u,v,h,lines=system(m,A,B,branch)
    deg=len(up)-2
    data=[ratio(m,A,B,low,u,v,line,0) for line in lines]
    den=Counter()
    for _,fac in data:den|=-fac
    p0=poly({},den)
    pp=[poly(fac,den) for _,fac in data]
    k=max(len(p0)+deg,max(map(len,pp)))
    rhs=[S(0)]*k
    for (scale,_),num in zip(data,pp):
        for i,r in enumerate(num):rhs[i]+=scale*r
    P=[S(0)]*(deg+1)
    for i in reversed(range(deg+1)):
        P[i]=rhs[i+len(p0)-1]
        for j,v0 in enumerate(p0):rhs[i+j]-=P[i]*v0
    assert not any(rhs) and P[-1]
    for n in range(3):
        part=sum(initial(m,A,B,u,v,l,n) for l in lines)
        term=q**n*prod(rise(t,n) for t in up)/prod(rise(1+t,n) for t in low)/factorial(n)**3
        assert part==term*sum(t*n**j for j,t in enumerate(P))
    sign=branch if m==3 else -branch
    N=quantize([sign*z for z in P],q,up,low,h)
    D=lcm(*(x.denominator for w in P for x in (w.a,w.b)))
    g=gcd(*(int(x*D) for w in P for x in (w.a,w.b)))
    scale=Q(D,g)
    W=[sign*scale*z for z in P]
    assert W[0]>0 and all(y.denominator==1 for x in W for y in (x.a,x.b))
    return dict(m=m,A=A,B=B,branch=branch,terms=N,radicand=S.d,
                upper=','.join(map(str,up)),extra_lower=','.join(str(1+a) for a in low),
                q=q.pair(),h=h.pair(),C_numerator=str(2*scale),
                weights=[[int(t.a),int(t.b)] for t in W])
def certificates():return [certificate(*row) for row in cases]
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without -O.")
    rows=certificates()
    assert json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf-8'))==rows
    print('Verified',len(rows),'quadratic-argument square completions.')
