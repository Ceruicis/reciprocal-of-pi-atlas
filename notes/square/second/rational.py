"""Exact checks of the graphs, the two fourth-degree coverings, and the paired sums.
Run beside rational.json and quadratic.py without -O. Requires SymPy."""
import sympy as sp
from fractions import Fraction as F
from collections import Counter
from functools import cache
import math, json
import sympy as s
x,y,n=s.symbols('x y n')
def sq(N):
 h=1;z=1
 for t,p in zip(s.fraction(s.cancel(N)),[1,-1]):
  k,fac=s.factor_list(t)
  h*=F(k)**p
  for f,e in fac:
   assert not e%2
   z*=f**(e*p//2)
 assert h>0
 return h,z
def split(Q,z):
 num,den=s.fraction(s.cancel(Q))
 nn=s.Poly(num,z)
 dd=s.Poly(den,z)
 if nn.is_zero:return 0,0,s.Poly(0,z)
 def order(p,t):
  a=0
  while p.eval(t)==0:a+=1;p=p.exquo(s.Poly(z-t,z))
  return a,p
 i,nn=order(nn,0);j,dd=order(dd,0)
 k,nn=order(nn,1);l,dd=order(dd,1)
 assert dd.degree()==0
 return i-j,k-l,nn.mul_ground((-1)**(k+l))/dd.as_expr()
def mons(ret,add=0,rev=0):
 for i,m,r,S in ret:
  if rev:
   for (p,),coef in s.Poly((S*x**add).subs(x,1-x),x).terms():
    yield i-add,m+p,r,F(coef)
  else:
   for (p,),coef in s.Poly(S*(1-x)**add,x).terms():
    yield i+p,m-add,r,F(coef)
def pol(z):return sum(s.Rational(v)*x**i for i,v in enumerate(z))
@cache
def curve(row):
 core,R,S=row
 a,b,c,d,e,u,v,A,B,C,X=core
 U=pol(R);V=pol(S)
 H=(1-x)**e*(1-u*x**a*(1-x)**b*y**B-v*x**c*(1-x)**d/y**A)
 h,f=sq(-H.subs(y,U/V))
 if U==1 and V==1:FF=f
 elif V==1:
  L=(A+1)//2
  FF=s.cancel(f*U**L)/y**L
 else:
  l=(A+1)//2;r=(B+1)//2
  a0=s.Poly(V**(l+r),x,domain=s.QQ);b0=s.Poly(U**(l+r),x,domain=s.QQ)
  P=s.invert(a0,b0);Q=(1-P*a0).exquo(b0)
  FF=s.cancel(f*U**l*V**r)*(P.as_expr()/y**l+Q.as_expr()*y**r)
 assert s.cancel(FF.subs(y,U/V)-f)==0
 G=V*y-U
 T=lambda V0:V0.diff(x)*V-G.diff(x)*V0.diff(y)
 J=s.cancel(x*y*(2*H*T(FF)-FF*T(H))/G)
 ret=[]
 p,k,P=split(J,y)
 assert k==0
 for (r,),Q in s.Poly(P,y).terms():
  i,m,Z=split(Q,x)
  ret.append([i,m,r+p,Z])
 return h,ret
def label(core,K):
 a,b,c,d,e,u,v,A,B,C,X=core
 p,h,r,coef=K
 i0=(-r*pow(B,-1,A))%A
 j0=(B*i0+r)//A
 z=-a*i0-c*j0-p
 g=b*i0+d*j0+h+1-2*e
 m=-min(i0//A,j0//B,z//C)
 return i0+m*A,j0+m*B,z+m*C,g+m*X,coef
def rat(core,bot,line,l=0):
 a,b,c,d,e,u,v,A,B,C,X=core
 L=A+B
 i,j,z,g,coef=line
 i+=A*l;j+=B*l;z+=C*l;g+=X*l
 d=Counter()
 D=F(2)*coef*u**i*v**j
 def add(a,b,k,r=1):
  nonlocal D
  st,en=(0,k) if k>=0 else (k,0)
  if k<0:r=-r
  for l in range(st,en):
   if a:D*=F(a)**r;d[F(b+l,a)]+=r
   else:D*=F(b+l)**r
 for z0 in bot:
  d[z0]+=1;D/=z0
 add(L,F(1,2)+i+j,1);add(L,F(1,2),i+j)
 add(A,1,i,-1);add(B,1,j,-1)
 w=F(2-e,2)
 add(C-X,w,z-g);add(-X,w,-g,-1);add(C,1,z,-1)
 return D,d
def rise(a,k):
 return math.prod(a+i for i in range(k))
def finterm(core,line,m):
 a,b,c,d,e,u,v,A,B,C,X=core
 i,j,z,g,coef=line
 i+=A*m;j+=B*m;z+=C*m;g+=X*m
 if min(i,j,z)<0:return F(0)
 return coef*u**i*v**j*rise(F(3,2),i+j)*rise(F(2-e,2)-g,z)/(math.factorial(i)*math.factorial(j)*math.factorial(z))
def scale(core):
 a,b,c,d,e,u,v,A,B,C,X=core
 return F((-1)**C*(A+B)**(A+B),A**A*B**B*C**C)*u**A*v**B*F(X)**X/F(X-C)**(X-C)
def checkshape(q,top,bot,core):
 a,b,c,d,e,u,v,A,B,C,X=core
 assert A>0 and B>0 and C>0 and math.gcd(A,B)==1 and (e==1 or (e==0 and X<0))
 assert C==-a*A-c*B and X==b*A+d*B
 assert 0<abs(q)<1 and scale(core)==q
 assert len(top)==len(bot)+3 and 4<=len(top)<=12
 assert all(0<z<1 for z in top+bot) and set(top).isdisjoint(bot)
 assert math.gcd(A,B)==1
 cnt=Counter(top)
 cnt.subtract(bot);cnt[F(0)]-=3
 assert all(not all(cnt[(a+t)%1]==k for a,k in cnt.items()) for t in cnt if t and cnt[t]==-3)
 # The adjacent-term quotient of the unshifted moment.
 d=Counter();c0=u**A*v**B
 w=F(2-e,2)
 for L,z,r in [(A+B,F(1,2),1),(A,F(1),-1),(B,F(1),-1),(C,F(1),-1),(C-X,w,1),(-X,w,-1)]:
  if L<0:r=-r;z=1-z;L=-L;c0*=(-1)**L
  if not L:continue
  c0*=F(L)**(L*r)
  for j in range(L):d[(z+j)/L]+=r
 d.subtract(top);d.update(bot);d[1]+=3
 assert c0==q and not any(d.values())
def verifyweights(core,q,top,bot,lines,weights,scalev,corr):
 shifts=dict(corr);assert len(corr)==len(shifts) and all(0<=k<len(lines) for k in shifts)
 a,b,c,d,e,u,v,A,B,C,X=core
 den=Counter();vals=[]
 # Verify the rational identity by clearing all linear factors.
 M=1
 for j,line in enumerate(lines):
  for shift,z in [(0,1-shifts.get(j,F(0))),(-1,shifts.get(j,F(0)))]:
   if not z:continue
   v0,d0=rat(core,bot,line,shift)
   den|=-d0
   vals.append((scalev*z*v0,d0))
   if not e:
    i,r,k,g,p=line;g+=shift*X;k+=shift*C
    M=max(M,-(-g//(-X)),-((k-g)//(C-X)))
 degree=max([len(weights)-1]+[sum(d0.values()) for _,d0 in vals])
 size=degree+sum(den.values())+1
 W=Counter()
 for z,d0 in vals:
  assert min((d0[k]+den[k] for k in d0),default=0)>=0
  for k,t in enumerate(numf(z,d0,den)):W[k]+=t
 for m,z in enumerate(weights):
  for k,t in enumerate(numf(-z,Counter(),den)):W[k+m]+=t
 assert not any(W.values()) and all(k<size for k in W)
 # Initial terms use direct, finite binomial coefficients.
 for n0 in range(M):
  s0=sum((1-shifts.get(j,0))*finterm(core,line,n0)+shifts.get(j,0)*finterm(core,line,n0-1) for j,line in enumerate(lines))
  rhs=q**n0*math.prod(rise(z,n0) for z in top)/math.prod(rise(z+1,n0) for z in bot)/math.factorial(n0)**3
  assert scalev*s0==rhs*sum(z*n0**i for i,z in enumerate(weights))
 return size,M
def numf(scale,d,m):
 p=[scale]
 for z,e in (d+m).items():
  for _ in range(e):
   p=[v*z+w for v,w in zip(p+[0],[0]+p)]
 return p
from fractions import Fraction as Q
from math import prod,factorial,gcd,lcm
from collections import Counter
from pathlib import Path
import sympy as s,json,sys
from quadratic import kernel,ratio,poly,initial
t=s.symbols('t')
def square(H):
 a,b=s.fraction(s.cancel(H));h=Q(1);f=s.S.One
 for p,k in [(a,1),(b,-1)]:
  z,fac=s.factor_list(p)
  h*=Q(z)**k
  for r,m in fac:
   assert not m%2,(r,m)
   f*=r**(k*m//2)
 assert h>0 and not s.cancel(H-s.Rational(h)*f**2)
 return h,f
def lines0(N,A,B,M,X,e,P,R,u,v):
 U=1-t**N;g=gcd(A,B);a=A//g;b=B//g
 assert not s.cancel(P**A*R**B-U**X/t**(N*M))
 h,F=square(U**e*(s.Rational(u)*P+s.Rational(v)*R-1))
 res=[]
 for W,z,ss,rr in [(P,u,1,range(1,b+1)),(R,v,-1,range(1-a,1))]:
  V=-s.Rational(z)*U**e*W
  J=ss*t*(2*V*F.diff(t)-F*V.diff(t))
  for r in rr:
   j0=(r*pow(a,-1,a+b)+1)%(a+b)-1
   for m in range(j0,j0+A+B,a+b):
    i=(a*m-r)//(a+b);j=(b*m+r)//(a+b)
    assert i+j==m and b*i-a*j==-r
    raw=s.cancel(J*P**i*R**j)
    if not raw:continue
    top,bot=s.fraction(raw)
    d=s.Poly(bot,t);f=min(w[0] for w in d.monoms())
    p=0
    while s.rem(U**p,d.exquo(s.Poly(t**f,t)).as_expr(),t)!=0:
     p+=1;assert p<60
    pp=s.Poly(s.cancel(raw*U**p*t**f),t,domain=s.QQ)
    while pp and pp.rem(s.Poly(U,t)).is_zero:pp=pp.exquo(s.Poly(U,t));p-=1
    res.extend((i,j,(f-l)//N,-p-e,Q(cf)) for (l,),cf in pp.terms() if (f-l)%N==0)
 return h,F,res
def normalize(P):
 d=lcm(*(w.denominator for w in P))
 z=gcd(*(int(d*w) for w in P))
 S=Q(d,z)*(1 if P[0]>0 else -1)
 return [int(p*S)for p in P],S
def weights(A,B,M,X,e,u,v,up,low,lines):
 deg=len(up)-2
 variants=[];opts=[];n0=2
 for k,(i,j,z,g,c)in enumerate(lines):
  variants.append((i,j,z,g,c))
 for k,(i,j,z,g,c)in enumerate(lines):
  if min(i-A,j-B,z-M)<0:
   opts.append(k)
   variants.append((i-A,j-B,z-M,g-X,c))
 data=[ratio(M,X,e,A,B,low,u,v,l)for l in variants]
 den=Counter()
 for _,fac in data:den|=-fac
 p0=poly({},den)
 pp=[poly(fac,den) for _,fac in data]
 n0=max([2]+[1-int(r) for r in den if r<=0 and r.denominator==1])
 for i,j,z,g,c in variants:
  n0=max(n0,-(i//A),-(j//B),-(z//M))
  if not e:n0=max(n0,-(g//X),-((g-z)//(X-M)))
 k=max([len(p0)+deg]+list(map(len,pp)))
 baseline=[]
 q=u**A*v**B*Q((A+B)**(A+B),A**A*B**B)*Q((-1)**M,M**M)*Q(X)**X/Q(X-M)**(X-M)
 for n in range(n0):
  baseline.append(Q(q**n*prod(s.rf(a,n)for a in up)/prod(s.rf(a+1,n)for a in low)/factorial(n)**3))
 def init(l,n):
  t0=initial(M,X,e,A,B,u,v,l,n)
  return (Q(0) if not t0 else t0)/baseline[n]
 cols=[[Q(n)**m for n in range(n0)]+[Q(0)]*m+p0+[Q(0)]*(k-m-len(p0))for m in range(deg+1)]
 vecs=[[init(l,n)for n in range(n0)]+[z*c for c in p]+[Q(0)]*(k-len(p)) for l,(z,_),p in zip(variants,data,pp)]
 for i,m in enumerate(opts):cols.append([a-b for a,b in zip(vecs[m],vecs[len(lines)+i])])
 rhs=[sum(t)for t in zip(*vecs[:len(lines)])]
 if not rhs:return 'no trace'
 mat=s.Matrix(cols+[rhs]).T
 z,piv=mat.rref()
 if len(cols)in piv:return 'pole'
 sol=[Q(0)]*len(cols)
 for i,m in enumerate(piv):sol[m]=Q(z[i,-1])
 assert all(sum(c*v for c,v in zip(row,sol))==b for row,b in zip(zip(*cols),rhs))
 if not sol[deg]:return 'zero'
 W,S=normalize(sol[:deg+1])
 return W,S,[(m,str(c))for m,c in zip(opts,sol[deg+1:])if c]
def array(v):return ','.join(map(str,v))
def vec(s):return tuple(map(Q,s.split(',')))
def plusone(v):return array([1+t for t in vec(v)])
def val(q):
 q=Q(q)
 z=Counter(sp.factorint(abs(q.numerator)));z.subtract(sp.factorint(q.denominator))
 return [[int(p),int(e)]for p,e in sorted(z.items())if e%p]
def doubled(r):
 z=sp.Symbol('n')
 def poly(P):return sum(k*z**i for i,k in enumerate(P))
 def halves(v):return [t for p in v for t in (p/2,(p+1)/2)]
 A=vec(r['upper']);B=(Q(1),)*3+vec(r['extra_lower']);q=Q(r['q'])
 AA=sorted(halves(A));Bb=halves(B)
 BB=sorted(x+int(x<1)for x in Bb)
 assert len(AA)==len(BB) and not set(AA)&set(b-1 for b in BB)
 R=poly(vec(r['weights']))
 gain=prod((z+t)/t for t in Bb if t<1)
 V=sp.cancel(gain*(R.subs(z,2*z)+sp.Rational(q)*R.subs(z,2*z+1)*prod((2*z+a)/(2*z+b) for a,b in zip(A,B))))
 c,p=sp.Poly(V,z,domain=sp.QQ).primitive()
 assert p.degree()==len(AA)-2 and c>0
 return dict(q=str(q*q),upper=array(AA),extra_lower=array(BB[3:]),weights=array(reversed(p.all_coeffs())),power=str(Q(r['C2'])**2/Q(c)**4),content=str(c),proof='pair')
def readnums(x):return tuple(map(Q,x.split(',')))
def verify_graph(r):
 a,b,c,d,e,u,v,A,B,M,X=r['core']
 assert e==1
 core=(a,b,c,d,e,Q(u),Q(v),A,B,M,X)
 U=tuple(map(Q,r['R']));V=tuple(map(Q,r['T']))
 q=Q(r['q']);top=readnums(r['upper']);bot=tuple(w-1 for w in readnums(r['extra_lower']))
 checkshape(q,top,bot,core)
 h,ret=curve((core,U,V))
 assert Q(r['h'])==h and s.gcd(pol(U),pol(V))==1
 lines=[label(core,m) for m in mons(ret)]
 adj=[(int(k),Q(v))for k,v in r['shift']]
 verifyweights(core,q,top,bot,lines,readnums(r['weights']),Q(r['scale']),adj)
 assert all(0<=min(i//A,j//B,z//M)<1 for i,j,z,g,c in lines)
 assert Q(r['power'])==16*Q(r['scale'])**4/h**2
def verify_quartic(row):
 A,B,M,X,e=row['A'],row['B'],row['M'],row['X'],row['eps']
 u,v=Q(row['u']),Q(row['v'])
 assert (A,B,X,e)==(4,4,8,0) and M in (1,3)
 def fun(ex):
  a,b,c,d=ex
  return t**a*(1-t)**b*(1+t)**c*(1+t**2)**d
 q=u**A*v**B*Q((A+B)**(A+B),A**A*B**B)*Q((-1)**M,M**M)*Q(X)**X/Q(X-M)**(X-M)
 assert q==Q(row['q'])
 h,F,ls=lines0(4,A,B,M,X,e,fun(row['L']),fun(row['R']),u,v)
 assert h==Q(row['h'])
 up,low=kernel(A,B,M,X,e)
 assert tuple(up)==readnums(row['upper']) and tuple(1+b for b in low)==readnums(row['extra_lower'])
 W,S,adj=weights(A,B,M,X,e,u,v,up,low,ls)
 assert not adj and not row['shift']
 assert tuple(W)==readnums(row['weights']) and S==Q(row['scale'])
 assert Q(row['power'])==16*S**4/h**2
def verify_pair(row):
 r=row['parent']
 a,b,c,d,e,u,v,A,B,M,X=r['core'].split(',')
 core=(int(a),int(b),int(c),int(d),int(e),Q(u),Q(v),int(A),int(B),int(M),int(X))
 z=dict(core=core,R=r['R'].split(','),T=r['S'].split(','),shift=list(r['shift'].items()),power=str(Q(r['C2'])**2))
 for k in ['q','upper','extra_lower','h','scale','weights']:z[k]=r[k]
 assert r['expansion']==[0,0]
 verify_graph(z)
 for k,v in doubled(r).items():assert row[k]==v
def isolate(r):
 # Rational arithmetic: show 1 < pi sqrt(h) times the magnitude of the integral < 3.
 q=Q(r['q']);top=readnums(r['upper']);bot=readnums(r['extra_lower'])+(Q(1),)*3
 w=readnums(r['weights']);h=Q(r['h']);scale=Q(r['scale'])
 assert len(top)==len(bot)==len(w)+1 and w[-1] and 0<abs(q)<1
 assert all(0<a<1 for a in top) and all(1<=a<2 for a in bot)
 s0=Q(0);u=Q(1)
 for k in range(1,600):
  s0+=u*sum(a*(k-1)**i for i,a in enumerate(w))
  u*=q*prod(k-1+a for a in top)/prod(k-1+b for b in bot)
  f=abs(q)*Q(k+1,k)**(len(w)-1)
  if f>=1:continue
  err=abs(u)*sum(abs(a)*k**i for i,a in enumerate(w))/(1-f)
  if s0>err and h*(3*(s0-err))**2>scale**2 and h*(22*(s0+err))**2<(21*scale)**2:return k
 raise AssertionError('integer not isolated')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Run without -O.')
 rows=json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8'))
 assert len(set(r['q'] for r in rows))==len(rows)==15
 for r in rows:
  assert val(r['q'])==r['valuation'] and r['valuation']
  assert 8<=len(readnums(r['upper']))<=12
  if r['proof']=='pair':
   verify_pair(r)
   k=isolate(r['parent'])
  else:
   if r['proof']=='graph':verify_graph(r)
   else:
    assert r['proof']=='quartic'
    verify_quartic(r)
   k=isolate(r)
  print(r['id'],r['proof'],'verified',k)
