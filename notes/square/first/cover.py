"""Exact verification of the covered graph formulas. Python 3, SymPy, mpmath."""
from fractions import Fraction as Q
from pathlib import Path
from math import prod, factorial, gcd, lcm
from collections import Counter
from functools import cache
import sys,json
import sympy as sp
x,y=sp.symbols("x Y")
U=1-x
half=Q(1,2)
def unpack(v):
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,z=v
 return (a,c,b,d,k,Q(e),Q(f),mu,rho,L,J,I,R,Q(z),lcm(Q(e).denominator,Q(f).denominator,Q(z).denominator))
def eq(v):
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,z,M=unpack(v)
 assert gcd(L,b)==1 and min(I,L,J)>0 and I==6*L+2*b and R==3*L+b
 K=-b
 assert (e or R>I or R<0) and (f or K>J or K<0)
 assert e==f==z==half and M==2 and J==2*L
def par(v):
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,gamma,M=unpack(v)
 def vec(t,h):
  return Counter({((Q(j,abs(t))-h/t)%1):(1 if t>0 else -1) for j in range(1,abs(t)+1)})
 u=vec(L,1-gamma);u.subtract(vec(L,Q(0)))
 for m,i,h in [(R,I,e),(-b,J,f)]:
  u.update(vec(m,h));u.subtract(vec(m-i,h));u.subtract(vec(i,Q(0)))
 assert u[0]==-3
 A=tuple(sorted((+u).elements()));B=tuple(sorted(1+z for z in (-u).elements()))
 assert len(A)==len(B) and 8<=len(A)<=12
 assert not set(A)&{b-1 for b in B}
 assert not any(all(u[(t+Q(1,j))%1]==w for t,w in list(u.items()) if w) for j in range(2,len(A)+1) if len(A)%j==0)
 def G(r,i):return Q(r)**r/Q(i)**i/Q(r-i)**(r-i)
 rate=Q(-4)**L*Q(-3)**b*G(R,I)*G(-b,J)
 assert 0<abs(rate)<1
 return A,B,rate
def moment(v,t,m):
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,gamma,M=unpack(v)
 i,j,g,z,_=t
 assert (b*m-j)%L==0
 s=(b*m-j)//L;u=-i+6*m+2*s;jw=2*m-z
 if min(m,jw,u)<0:return Q(0)
 def poch(r,l):
  return prod(r+j for j in range(l))/Q(factorial(l))
 return poch(1+gamma,m)*Q(-4)**m*Q(-3)**s*poch(f+1+s,jw)*poch(e+g-3*m-s,u)
def factors(v,t,l,B):
 # c * product (n+r)^b for the shifted moment divided by q^n K_n
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,gamma,M=unpack(v)
 i,j,g,z,_=t
 assert (b*l-j)%L==0
 s=(b*l-j)//L;u=-i+6*l+2*s;jw=2*l-z
 val=(Q(-4)**l/gamma)*Q(-3)**s
 w=Counter()
 for h in B:
  if h>1:w[h-1]+=1;val/=h-1
 def rf(A,r,m,sign=1):
  nonlocal val
  if m<0:return rf(A,r+m,-m,-sign)
  for idx in range(m):
   if A:
    val*=Q(A)**sign
    w[Q(r+idx,A)]+=sign
   else:val*=Q(r+idx)**sign
 rf(L,gamma,l+1);rf(L,1,l,-1)
 for D,E,h,r,p in [(-b,J,f,1+s,jw),(R,I,e,g-3*l-s,u)]:
  rf(E,1,p,-1)
  if h:
   rf(E-D,h,r+p);rf(-D,h,r,-1)
  elif D<0:
   val*=Q(-D,E-D)
   rf(E-D,0,r+p);rf(-D,0,r,-1)
  else:
   val*=(-1)**(p%2)
   rf(D,1,-r);rf(D-E,1,-r-p,-1)
 return val,{t:p for t,p in w.items() if p}
def polynomial(frac,den):
 c,w=frac
 v=[c]
 for r in sorted(set(w)|set(den)):
  assert den.get(r,0)+w.get(r,0)>=0
  for _ in range(den.get(r,0)+w.get(r,0)):
   v=[v[0]*r]+[v[j-1]+r*v[j] for j in range(1,len(v))]+[v[-1]]
 return v
def combine(v,select=None,extra=0):
 eq(v)
 A,B,rate=par(v)
 h,terms=curve(v)
 a,c,b,d,k,e,f,mu,rho,L,J,I,R,gamma,M=unpack(v)
 W=len(A)-2
 ref=[];opts=[];ff={};den=Counter();n0=0
 def put(m,l):
  nonlocal n0
  t=terms[m];i,j,g,z,_=t
  s=(b*l-j)//L;u=-i+6*l+2*s;jw=2*l-z
  for D,r in [(L,l),(J,jw),(I,u)]:
   n0=max(n0,-(r//D))
  F=factors(v,t,l,B)
  for r,o in F[1].items():
   den[r]=max(den[r],-o)
   if r<=0 and r.denominator==1:n0=max(n0,1-int(r))
  ff[m,l]=F
 for m,t in enumerate(terms):
  i,j,g,z,cf=t
  l=(j*pow(b,-1,L))%L
  ref.append(l);put(m,l)
 if select is None:
  for hop in [1,-1]+[q for t in range(2,extra+2) for q in (t,-t)]:
   for m,t in enumerate(terms):
    l=ref[m]+hop*L
    if hop>0 and any(moment(v,t,z) for z in range(ref[m],l,L)):continue
    opts.append((m,l));put(m,l)
 else:
  for m,l,s in select:
   assert (l-ref[m])%L==0 and not any(moment(v,terms[m],z) for z in range(ref[m],l,L))
   opts.append((m,l));put(m,l)
 dpol=polynomial((Q(1),{}),den)
 D=max(len(dpol)+W,1+sum(den.values())+max(sum(t[1].values()) for t in ff.values()))
 base=[Q(1)]
 for n in range(n0):base.append(base[-1]*rate*prod(t+n for t in A)/prod(t+n for t in B))
 cols=[]
 for j in range(W+1):
  X=[Q(0)]*j+dpol
  cols.append([Q(n)**j for n in range(n0)]+X+[Q(0)]*(D-len(X)))
 def col(m,l):
  X=polynomial(ff[m,l],den)
  zz=[moment(v,terms[m],n*L+l)/base[n] for n in range(n0)]
  return zz+X+[Q(0)]*(D-len(X))
 orig=[col(i,l) for i,l in enumerate(ref)]
 rhs=[sum(t[-1]*c for t,c in zip(terms,T)) for T in zip(*orig)]
 for m,l in opts:cols.append([u-z for u,z in zip(orig[m],col(m,l))])
 if select is None:
  mat=sp.Matrix(cols+[rhs]).T
  C,pivs=mat.rref()
  if len(cols) in pivs:raise ValueError('More groups required')
  sol=[Q(0)]*len(cols)
  for i,m in enumerate(pivs):sol[m]=Q(C[i,-1])
  select=[[m,l,str(w)] for (m,l),w in zip(opts,sol[W+1:]) if w]
 else:
  sol=[Q(0)]*(W+1)+[Q(r) for _,_,r in select]
  # Divide the numerator by the monic denominator, starting at top degree.
  for j in reversed(range(W+1)):
   pos=n0+len(dpol)-1+j
   sol[j]=rhs[pos]-sum(sol[w]*cols[w][pos] for w in range(j+1,len(cols)))
 assert all(sum(a*b for a,b in zip(sol,row))==r for row,r in zip(zip(*cols),rhs))
 P=sol[:W+1]
 z=lcm(*(w.denominator for w in P))
 t=gcd(*(int(w*z) for w in P))
 if not t or not P[-1]:raise ValueError('zero or reduced weight')
 scale=Q(t,z)*(1 if P[0]>0 else -1)
 ints=[int(q/scale) for q in P]
 m=unpack(v)[-1]
 R=quantize(A,B,rate,ints,scale,h,m)
 if R.pop('negative'):
  ints=[-c for c in ints];scale=-scale
 return dict(q=str(rate),upper=','.join(map(str,A)),extra_lower=','.join(map(str,B[3:])),weights=','.join(map(str,ints)),core=v,h=str(h),scale=str(scale),split=select,**R)
def quantize(A,B,q,P,scale,h,m):
 # b is the squared step in imaginary parts of the m-th roots.
 b={2:Q(1),3:Q(3,4),4:Q(1) if h>0 else Q(1,2),6:Q(3,4) if h>0 else Q(1,4)}[m]
 if m==2 and h>=0:raise ValueError('real phases')
 t=Q(1);v=Q(0)
 for n in range(5000):
  v+=t*sum(a*n**j for j,a in enumerate(P))
  t*=q*prod(n+a for a in A)/prod(n+b for b in B)
  r=abs(q)*Q(n+2,n+1)**(len(P)-1)
  if r>=1:continue
  w=abs(t)*sum(abs(a)*(n+1)**j for j,a in enumerate(P))/(1-r)
  if (2*abs(scale)*Q(22,7)*(abs(v)+w)/m)**(2*m)*h**2<b**m:
   return dict(M=m,power="0",integer=0,terms=n+1,negative=False)
  if abs(v)<=w or w*100>abs(v):continue
  sign=v<0
  part=abs(v)
  coef=(2*abs(scale)/m)**(2*m)*h**2/b**m
  import math
  j=round(float(part*2*abs(scale)/m)*math.pi*float(abs(h))**(1/m)/math.sqrt(float(b)))
  if j<1:raise ValueError('zero integer')
  lower=Q(314159265358979323846,10**20)
  upper=lower+Q(1,10**20)
  if (j-1)**(2*m)<coef*((part-w)*lower)**(2*m) and coef*((part+w)*upper)**(2*m)<(j+1)**(2*m):
   rad=Q(j**(2*m),coef)
   return dict(M=m,power=str(rad),integer=j,terms=n+1,negative=bool(sign))
 raise ValueError('sign or bounds')
def validate(D):
 check=combine(D['core'],D['split'])
 for f in check:assert D[f]==check[f],(f,D[f],check[f])


def curve(v):
    # Independent check of the two algebraic identities and the short
    # numerator. Here y denotes the second circle coordinate w in the proof.
    _,_,b,_,_,_,_,_,_,L,_,_,_,_,_=unpack(v)
    t=U/x**2
    V=1-y
    F=U*(2-x)*(1+t)/(x**2*y)
    S=-4*t**3/y**2
    X=(2-x)/U;Y=-y/V
    A=V*(Y*x*(F.diff(x)+F/(2*U))-X*y*(F.diff(y)+F/(2*V)))
    B=-S*A+V*F/2*(Y*x*S.diff(x)-X*y*S.diff(y))
    H=sp.cancel(-3*t*(A+B)/(V+3*t))
    assert sp.cancel((U*V*(1-S)+3*F**2).subs(y,1+3*t))==0
    # Triples (h,j,c) stand for c*t**h*w**j.
    HH=[(1,-1,-3),(2,-1,-6),(3,-1,6),(4,-2,18)]
    BB=[(3,-2,-6),(4,-2,-18)]
    for raw,poly in [(H,HH),(B,BB)]:
        assert sp.cancel(raw-sum(c*t**h*y**j for h,j,c in poly))==0
    C=Counter()
    for p in range(1,L+1):
        for h,j,c in HH:C[h,j,p]+=2*c
    for p in range(1-b,1):
        for h,j,c in BB:C[h,j,p]-=2*c
    for p in range(1,1-b):
        for h,j,c in BB:C[h,j,p]+=2*c
    sigma=L if 3*L+b==1 else 0
    # t**h=x**(-2*h)*U**h. Shift the primitive by y**sigma on the cover.
    return Q(-3),[(-2*h,p+sigma,-h,j,Q(c)) for (h,j,p),c in sorted(C.items()) if c]

def vec(L,b):
 return [0,0,b,0,0,'1/2','1/2','-1','1',L,2*L,6*L+2*b,3*L+b,'1/2']

def verify(records):
 import mpmath as mp
 mp.mp.dps=150
 for rec in records:
  assert rec['core']==vec(rec['L'],rec['b'])
  validate(rec)
  q=mp.mpf(rec['q'])
  A=list(map(mp.mpf,rec['upper'].split(',')))
  B=[mp.mpf(1)]*3+list(map(mp.mpf,rec['extra_lower'].split(',')))
  w=list(map(int,rec['weights'].split(',')))
  term=mp.mpf(1); total=mp.mpf(0)
  for n in range(10000):
   t=term*mp.polyval(w[::-1],n)
   total+=t
   term*=q*mp.fprod(n+x for x in A)/mp.fprod(n+x for x in B)
   if n>1 and abs(t)<mp.mpf('1e-135'):break
  val=4/(mp.sqrt(3)*abs(mp.mpf(rec['scale'])))
  assert rec['integer']==4
  assert abs(1-mp.pi*total/val)<mp.mpf('1e-125')
  print(rec['L'],rec['b'],len(A),rec['q'],sp.simplify(sp.Rational(rec['power'])**sp.Rational(1,4)))
if __name__=='__main__':
 if not __debug__:raise RuntimeError("Run without -O.")
 verify(json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8')))
