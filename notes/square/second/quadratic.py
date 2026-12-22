"""Exact certificates for triangle square completions in real quadratic fields."""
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

def kernel(A,B,M,X,eps):
    d=Counter()
    for idx,(L,r) in enumerate([(A+B,1),(M-X,1),(-X,-1)]):
        if L<0:r=-r; L=-L
        for j in range(L):d[Q(2*j+1,2*L) if eps or idx==0 else Q(j+1,L)]+=r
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


def product(*terms):
    p=(0,0,0,S(1))
    for a,b,c,w in terms:
        p=(p[0]+a,p[1]+b,p[2]+c,p[3]*w)
    return p

def theta(z,N):
    # t*d/dt on t^a (1-t)^b (1+t+...+t^(N-1))^c.
    a,b,c,w=z
    yield a,b,c,w*a
    yield a+1,b-1,c,-b*w
    for j in range(1,N):yield a+j,b,c-1,c*j*w

def clear(terms,N):
    # Return r and Laurent coefficients of (1-t^N)^(-r)*sum(terms).
    r=min(min(b,c) for a,b,c,w in terms)
    out={}
    for a,b,c,w in terms:
        if not w:continue
        z=[w]
        for _ in range(b-r):z=[u-v for u,v in zip(z+[0],[0]+z)]
        for _ in range(c-r):
            z=[sum(z[max(0,i+1-N):i+1]) for i in range(len(z)+N-1)]
        for i,y in enumerate(z):out[a+i]=out.get(a+i,S(0))+y
    return r,{i:y for i,y in out.items() if y}

def getdata(row):
    N=row['degree'];A=row['A'];B=row['B']
    eps=row['eps']
    assert N>=1 and eps in (0,1) and min(A,B)>0
    S.d=row['radicand']
    assert S.d>1 and isqrt(S.d)**2!=S.d and Q(row['C_numerator'])>0
    u,v,h=(S(*row[k]) for k in ('u','v','h'))
    (a,b,c),(g,j,k)=row['exponents']
    l=gcd(A,B)
    assert not (a*A+g*B)%N
    M=-(a*A+g*B)//N
    X=b*A+j*B
    assert M==row['M']>0 and X==row['X']==c*A+k*B
    assert l==N//gcd(N,(a*A+g*B)//l)
    assert eps or X>M
    L=A+B;A0=A//l;B0=B//l;L0=A0+B0
    q=u**A*v**B*Q(L**L,A**A*B**B)*Q((-1)**M,M**M)*Q(X)**X/Q(X-M)**(X-M)
    assert q.pair()==row['q'] and q.b and abs(q)<1 and h>0
    p,r,s=row['F_powers']
    F=[(p,r,s,S(1)),(p+1,r,s,S(*row['F_linear'])),(p+2,r,s,S(*row['F_quadratic']))]
    P=(a,b+eps,c+eps,-u);R=(g,j+eps,k+eps,-v)
    assert not clear([(0,eps,eps,S(1)),P,R]+[product(z,w,(0,0,0,h)) for z in F for w in F],N)[1]
    lines=[]
    for Z,sgn,ys in ((P,1,range(1,B0+1)),(R,-1,range(1-A0,1))):
        base=[product(Z,G,(0,0,0,2*sgn)) for z in F for G in theta(z,N)]
        base.extend(product(z,G,(0,0,0,-sgn)) for z in F for G in theta(Z,N))
        for y in ys:
            t0=(y*pow(A0,-1,L0)+1)%L0-1
            for w in range(t0,t0+L,L0):
                i0=(A0*w-y)//L0;j0=(B0*w+y)//L0
                assert i0+j0==w and B0*i0-A0*j0==-y
                assert (i0,j0)==(-1,0) if w==-1 else (0<=i0<A and 0<=j0<B)
                extra=(a*i0+g*j0,b*i0+j*j0,c*i0+k*j0,S(1))
                power,poly0=clear([product(z,extra) for z in base],N)
                for e,coef in poly0.items():
                    if e%N==0:lines.append((i0,j0,-e//N,power-eps,coef))
    up,low=kernel(A,B,M,X,eps)
    assert 8<=len(up)<=12
    assert ','.join(map(str,up))==row['upper']
    assert ','.join(str(1+t) for t in low)==row['extra_lower']
    return q,up,low,u,v,h,lines

half=Q(1,2)
def poly(factors,den):
    t=[Q(1)]
    for y in set(factors)|set(den):
        k=factors.get(y,0)+den.get(y,0)
        assert k>=0
        for _ in range(k):t=[a*y+b for a,b in zip(t+[0],[0]+t)]
    return t
def ratio(M,X,eps,A,B,low,u,v,line):
    L=A+B
    i,j,z,g,c=line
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
    if eps:rf(M-X,half,z-g);rf(-X,half,-g,-1)
    else:
        t*=(-1)**(z%2)
        rf(X,1,g);rf(X-M,1,g-z,-1)
    rf(M,1,z,-1)
    return t,fac
def rise(a,n):return prod(a+i for i in range(n))
def initial(M,X,eps,A,B,u,v,line,l):
    i,j,z,g,c=line
    i+=A*l;j+=B*l;z+=M*l;g+=X*l
    if min(i,j,z)<0:return S(0)
    return c*u**i*v**j*rise(3*half,i+j)*rise(eps*half-g,z)/(factorial(i)*factorial(j)*factorial(z))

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
    # It suffices to isolate the integer in (1,3).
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


def check(row):
    A,B,M,X,eps=[row[k] for k in ('A','B','M','X','eps')]
    q,up,low,u,v,h,lines=getdata(row)
    sign=row['branch']
    assert sign in (-1,1)
    deg=len(up)-2
    P=[S(*z)*2/Q(row['C_numerator']) for z in row['weights']]
    assert len(P)==deg+1 and P[-1] and P[0]>0
    data=[ratio(M,X,eps,A,B,low,u,v,line) for line in lines]
    den=Counter()
    for _,fac in data:den|=-fac
    p0=poly({},den)
    pp=[poly(fac,den) for _,fac in data]
    k=max(len(p0)+deg,max(map(len,pp)))
    rhs=[S(0)]*k
    for (scale,_),num in zip(data,pp):
        for i,r in enumerate(num):rhs[i]+=scale*r
    for i,t in enumerate(P):
        for j,v0 in enumerate(p0):rhs[i+j]-=sign*t*v0
    assert not any(rhs)
    n0=max([2]+[1-int(r) for r in den if r<=0 and r.denominator==1])
    for i,j,z,g,c in lines:n0=max(n0,-(i//A),-(j//B),-(z//M))
    if not eps:
        for i,j,z,g,c in lines:
            n0=max(n0,-(g//X),-((g-z)//(X-M)))
    for n in range(n0):
        part=sum(initial(M,X,eps,A,B,u,v,line,n) for line in lines)
        term=q**n*prod(rise(t,n) for t in up)/prod(rise(1+t,n) for t in low)/factorial(n)**3
        assert part==sign*term*sum(t*n**j for j,t in enumerate(P))
    assert quantize(P,q,up,low,h)==row['terms']

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run without -O.")
    rows=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_suffix('.json')).read_text(encoding='utf-8'))
    for row in rows:check(row)
    print('Verified',len(rows),'covered quadratic square completions.')
