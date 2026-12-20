"""Exact square and trace search for cycles 3 to 6. Run python cycles_3_6.py 26.
Dependencies: python-flint and sympy. Run cycles_3_6_table.py next.
"""
import sys
if not __debug__:
    raise RuntimeError("Enable assertions to verify the certificates.")
from flint import fmpz_poly as P
from math import comb
from functools import lru_cache
x=P([0,1]);one=P([1])
@lru_cache(None)
def orbit(N,m):
    e=([2*m,-m,-m] if N==3 else ([-m,0,m,0] if N==4 else [2*m,-2*m]))
    M=-min(e); M+=M%2
    f=one
    if N==3:f=(1-x)**(M+2*m)*(1+x+x*x)**(M-m)
    elif N==6:f=(1-x)**(M+2*m)*(1+x)**(M-2*m)*(1-x+x*x)**(M+m)*(1+x+x*x)**(M-m)
    else:
        f=(1-2*x+2*x*x)**(M+m)*(1+2*x+2*x*x)**(M-m)
        return M,[int(f[j])//2**((j+1)//2) for j in range(4*M+1)]
    return M,[int(f[j]) for j in range(N*M+1)]
@lru_cache(None)
def cheb(i):
    if i==0:return P([2])
    if i==1:return x
    return x*cheb(i-1)-cheb(i-2)
# Fourier projection: keep degrees divisible by N, convert k^j+k^-j
# to a polynomial in h. For N=4 w=-z^4 accounts for the half-turn offset.
def data(N,m,n):
    M,A=orbit(N,m);L,B=orbit(N,n)
    l=M//2+L
    def cc(i):
        c=[0]*(N*L+1)
        for a in range(max(0,N*i-2*N*L),min(N*i,N*M)+1):
            for b in range(max(0,N*i-a-N*L),min((N*i-a)//2,N*L)+1):
                d=N*i-a-b
                c[d-b]+=N*A[a]*B[b]*B[d]*((-1)**i*2**((a%2+b%2+d%2)//2) if N==4 else 1)
        return c[0]*one+sum((c[j]*cheb(j) for j in range(1,len(c)) if c[j]),P([]))
    U=[cc(i) for i in range(l+1)]
    E=[one]
    for c in ([0]*(M//2)+[1]*(L//2)):
        e=[P([]) for i in range(len(E)+1+c)]
        for j,a in enumerate(E):
            e[j]+=a
            if c:e[j+1]-=a*cheb(N);e[j+2]+=a
            else:e[j+1]-=a
        E=e
    return l,U+U[-2::-1],E
def value(A,w):
    return sum((v*w**i for i,v in enumerate(A)),P([]))
def strip(G,B):
    if not G:return G
    while (g:=G.gcd(B)).degree()>0:G=G//g
    return G//G.content()
def test(N,m,n,verbose=False):
    l,U,E=data(N,m,n)
    if l==0:return
    D=value(U,-1);Q=value(E,-1)**2
    if Q==0:return
    g=D.gcd(Q);D=D//g;Q=Q//g
    T=N*Q-D
    if not T:return
    bad=(cheb(N)**2-4)*T*Q
    G=P([])
    if m==0:
        G=strip(value(U,1)*Q-D*value(E,1)**2,bad)
        if G.degree()==0:return
    # sqrt V(w) times (2*T)^i, constant 1
    V=[one];p=[one]
    for j in range(1,l+1):
        p.append(p[-1]*2*T)
        R=Q*U[j]-D*sum(E[a]*E[j-a] for a in range(j+1))
        a=R*p[j-1]-sum(V[t]*V[j-t] for t in range(1,j))//2
        V.append(a)
        if 2*j==l and l%2==0:
            G=strip(G.gcd(a),bad)
        if 2*j>l:
            H=a+(-1)**l*V[l-j]*p[2*j-l]
            G=strip(G.gcd(H),bad)
        if G.degree()==0:return

    return G

def scan(cap):
 for N in (3,4,6):
  for m in range(-cap,cap+1):
   if N!=3 and m<0:continue
   M=orbit(N,m)[0]
   if m and M%4==0 and (N==6 or m%2==0 or m<0):continue
   for n in range(-cap//2,cap//2+1):
    if n==0 or (N!=3 and n<0):continue
    if M+2*orbit(N,n)[0]>cap:continue
    fac=test(N,m,n)
    if fac:
     for f,_ in fac.factor()[1]:
      yield N,m,n,f
import sympy as s
from sympy.polys.rings import ring
from flint import arb,acb,ctx
ctx.prec=220
def verify(N,m,n,fac):
 hvar=s.Symbol('h')
 K=s.QQ.alg_field_from_poly(s.Poly.from_list(list(reversed(list(map(int,fac)))),hvar),alias='h') if fac.degree()>1 else s.QQ
 h=K.unit if K!=s.QQ else K(-int(fac[0]),int(fac[1]))
 O=K.one;Z=K.zero
 def ev(f):return sum((int(v)*h**j for j,v in enumerate(f)),Z)
 l,U,E=data(N,m,n)
 E=list(map(ev,E));U=list(map(ev,U))
 D=sum((-1)**i*u for i,u in enumerate(U))/sum((-1)**i*v for i,v in enumerate(E))**2
 V=[O]
 for i in range(1,l+1):
  V.append(((U[i]-D*sum(E[j]*E[i-j] for j in range(i+1)))/(N-D)-sum(V[j]*V[i-j] for j in range(1,i)))/2)
 for i in range(2*l+1):
  assert U[i]==sum(D*E[j]*E[i-j]+(N-D)*V[j]*V[i-j] for j in range(max(i-l,0),min(i,l)+1))
 assert V==[(-1)**(l+1)*v for v in V[::-1]]
 R,p=ring('p',K)
 q=p*p-(8 if N==4 else 4)
 c={3:-3,4:-1,6:-3}[N]
 g=p*({3:-1,4:0,6:1}[N]*O/2);r=O if N==4 else O/2
 def factors(sign):
  if N==4:return p-sign*2,p*p-p*(sign*2*h)+2*h*h-4
  v1=p-sign*2;v2=(p-h*sign)**2
  if N==6:return v1*(p-sign),v2*(p*p-p*(h*sign)+h*h-3)
  return (v1,v2) if sign==1 else (p+1,p*p+p*h+h*h-3)
 def prod(sign):
  return sprod([factors(sign)[j]**max(0,v)+R.zero for j,v in enumerate((m,n))]+[factors(-sign)[j]**max(0,-v) for j,v in enumerate((m,n))])
 def sprod(A):
  out=R.one
  for v in A:out*=v
  return out
 P0,Q0=prod(1),prod(-1)
 d=P0.degree()
 assert d==Q0.degree() and P0.gcd(Q0)==R.one
 H={3:p**3-3*p,4:2-(p*p-4)**2*(O/4),6:(p**3-3*p)**2-2}[N]
 J={3:p*p-1,4:-p*(p*p-4)*(O/4),6:(p*p-1)*(p**3-3*p)}[N]
 f0=R.zero;f1=R.one*sum(u*u for u in E)
 a,b=R.zero,R.one;v,w=2*R.one,H
 for i in range(1,l+1):
  f0+=b*sum(V[j+i]*E[j]-E[j+i]*V[j] for j in range(l+1-i))
  f1+=w*sum(E[j+i]*E[j] for j in range(l+1-i))
  a,b=b,H*b-a;v,w=w,H*w-v
 f0=f0*J;f1=f1*2
 a=f0.gcd(f1);f0=f0//a;f1=f1//a
 def rot(A):
  a=b=R.zero
  for i in range(d,-1,-1):a,b=a*g+b*q*(c*r)+A.get((i,),Z),a*r+b*g
  return a,b
 a,b=rot(P0);u,v=rot(Q0)
 V0=a*u-c*q*b*v;R0=b*u-a*v;V1=u*u-c*q*v*v
 e=V0.gcd(V1).gcd(R0);V0=V0//e;V1=V1//e;R0=R0//e
 assert ((P0*Q0)**3)%(V1*f1)==R.zero
 assert (P0**2*V1+(Q0**2*V1 if N!=3 else R.zero)+2*V0*Q0*(P0+(Q0 if N==6 else R.zero)))*f1**2==(f1**2*D+q*f0**2*(N-D))*P0*Q0*V1
 def row(t):
  x=K(t)
  M=P0-Q0*x
  def red(a):return a.rem(M)
  def inv(a):
   b,_,gg=red(a).gcdex(M)
   assert gg==R.one
   return b
  def L(a):return red(Q0*a).get((d-1,),Z)*x/M[(d,)]
  i=inv(f1*V1);i1=red(i*V1);i2=red(i*f1)
  def der(A,B,u):return red((A.diff(p)-u*B.diff(p))*(i1 if B==f1 else i2))
  F=red(f0*i1);u=red(R0*i2);v=red(V0*i2)
  Fp=der(f0,f1,F);up=der(R0,V1,u);vp=der(V0,V1,v)
  l1=O+O/x if N==6 else O
  j0=L(q*(F*up-2*Fp*u)-p*F*u)*l1
  if N==6:j0-=L(F*q*u*(P0.diff(p)-Q0.diff(p)*x)*inv(Q0))/(x*x)
  return j0,L(F*(v*(q*up+p*u)-q*u*vp))*l1
 rows={k:row(k) for k in range(2,11)}
 res=[]
 for j in [0,1]:
  a=R.zero
  for k in rows:
   b=R.one
   for v in rows:
    if v!=k:b=b*(p-v)*K(s.QQ(1,k-v))
   a+=b*(rows[k][j]*k**4)
  res.append(a)
 return K,D,res,V

def red(N,D,res,K):
 Z=K.zero;O=K.one
 a,b=[{k-4:v for (k,),v in col.items()} for col in res]
 c=lambda j:a.get(j,Z)
 d=lambda j:b.get(j,Z)
 if N==3:
  assert set(a)<={-1,0,1} and set(b)<={-1,-2,0},(a,b)
  assert 3*(c(-1)+d(0))+2*D*d(-2)==Z
  a0=c(0)-d(-2)
  return a0,6*a0+2*D*(c(1)+d(-1))
 if N==4:
  assert set(a)<={-1,0,1} and set(b)<={0},(a,b)
  return c(0),4*c(0)+D*(c(1)+c(-1)+d(0))
 assert set(a)<={-2,-1,0,1,2} and set(b)<={-1,0,1,2} and c(1)==c(-1) and c(2)==c(-2) and d(2)==d(-1)==3*c(2) and d(0)==d(1),(a,b)
 e=(c(1)+d(0)+(2*D-2)*c(2))/3
 a0=c(0)-4*c(2)-2*e
 return a0,2*a0+2*(D+2)*(e-c(2))
import json,time
def pack(K,a):
 return list(map(str,a.to_list())) if K!=s.QQ else [str(a)]
import sympy as s
from sympy.polys.rings import ring
import json
def five(ix):
 t,w=s.symbols("t w")
 m=[4*t*t-8*t-2-w*(3*t+3),t*t-2*t+w*(2*t+1),11*t**3-99*t*t+330*t-365+w*(-11*t*t+11*t+72)][ix]
 poly=s.Poly(s.resultant(m,w*w-w-1,w),t).primitive()[1]
 K=s.QQ.alg_field_from_poly(poly,alias="t")
 T=K.unit;O=K.one;Z=K.zero
 def ev(h):return sum((int(v)*T**i for i,v in enumerate(reversed(s.Poly(h,t).all_coeffs()))),Z)
 h=-ev(m.subs(w,0))/ev(m.coeff(w))
 b=[20-12*h-(12-8*h)*T,5*h-8+(3-h)*T,((38*h+4)*T**2-(45+268*h)*T+457*h+13)/58][ix]
 l=[3-h+(4*h-3)*T,2-(2-h)*T,((3+h)*T**2-(6*h+16)*T+37+14*h)/4][ix]
 R,p=ring('p',K)
 q=p*p-4*O/T;c=-h-2;g=p*((h-1)/2);r=O/2
 def pair(v):return p*p+p*v+1+(v*v-4)/T
 P0=(p+1)**2*(p*p+p*b+(l-2)/T)*h
 Q0=pair(-h)**2
 d=P0.degree()
 f0=-(p**4-p**2*(3*O/T)+O/T**2)
 f1=p**5-p**3*(5*O/T)+p*(5*O/T**2)+1-5*O/T+5*O/T**2
 def rot(A):
  a=b=R.zero
  for i in range(d,-1,-1):a,b=a*g+b*q*(c*r)+A.get((i,),Z),a*r+b*g
  return a,b
 a,b=rot(P0);u,v=rot(Q0)
 V0=a*u-c*q*b*v;R0=b*u-a*v;V1=u*u-c*q*v*v
 e=V0.gcd(V1).gcd(R0);V0=V0//e;V1=V1//e;R0=R0//e

 assert (V0**2-c*q*R0**2)*Q0==V1**2*(P0+Q0)
 S=(P0+Q0)*((P0+2*Q0)*V1+2*Q0*V0)
 den=P0*Q0*V1
 d0=(f1**2-q*f0**2)*den
 d1=S*f1**2-h**5*q*f0**2*den
 D=d1.LC/d0.LC
 assert d1==D*d0
 # M(x) for finite extra poles
 E=pair(h-1)
 def norm(A):
  B=A.rem(E)
  u=B.get((1,),Z);v=B.get((0,),Z)
  return u*u*E.get((0,),Z)-u*v*(h-1)+v*v
 m0=norm(P0);m2=norm(Q0);m1=norm(P0-Q0)-m2-m0
 M0=p*p*m2+p*m1+m0
 assert M0.degree()==2
 J0=Q0**2*m0+P0*Q0*m1+P0**2*m2
 assert ((P0*Q0*J0)**4)%(V1*f1)==R.zero
 def row(t):
  x=K(t)
  M=P0-Q0*x
  def red(a):return a.rem(M)
  def inv(a):
   b,_,gg=red(a).gcdex(M)
   assert gg==R.one
   return b
  def L(a):return red(Q0*a).get((d-1,),Z)*x/M[(d,)]
  i=inv(f1*V1);i1=red(i*V1);i2=red(i*f1)
  def der(A,B,u):return red((A.diff(p)-u*B.diff(p))*(i1 if B==f1 else i2))
  F=red(f0*i1);u=red(R0*i2);v=red(V0*i2)
  Fp=der(f0,f1,F);up=der(R0,V1,u);vp=der(V0,V1,v)
  l1=O+O/x
  j0=L(q*(F*up-2*Fp*u)-p*F*u)*l1-L(F*q*u*(P0.diff(p)-Q0.diff(p)*x)*inv(Q0))/(x*x)
  j1=L(F*(v*(q*up+p*u)-q*u*vp))*l1
  j1=j1/(2*l1*(x+1))
  return j0-(x+3+2*O/x)*j1,j1
 def col(x):
  x=K(x);v=x*x*m2+x*m1+m0
  for A in [O,x]:
   G=(x+1)*A/v
   y=G*(x/(x+1)+(0 if A==O else 1)-x*(2*x*m2+m1)/v)
   yield 2*D*y+G*x/2,-2*y+G*(x-2)/(2*x+2)
 data=[]
 for i in range(2,25):
  a0,b0=row(i)
  (a1,b1),(a2,b2)=list(col(i))
  data.extend([[O,Z,a1,a2,a0],[Z,O,b1,b2,b0]])
 for k in range(4):
  u=next(i for i in range(k,len(data)) if data[i][k])
  data[u],data[k]=data[k],data[u]
  data[k]=[x/data[k][k] for x in data[k]]
  for i in range(len(data)):
   if i!=k:data[i]=[x-y*data[i][k] for x,y in zip(data[i],data[k])]
 assert not any(v[-1] for v in data[4:])
 return K,poly,h,D,data

def run(cap,path):
 with open(path,"w") as out:
  for ix in range(3):
   K,poly,h,D,rows=five(ix)
   a=rows[0][-1];b=2*(a+D*rows[1][-1])
   print(json.dumps([5,ix,0,list(map(int,reversed(poly.all_coeffs()))),*[pack(K,v) for v in [D,a,b]],[pack(K,v) for v in [h,rows[2][-1],rows[3][-1]]]]),file=out,flush=True)
  for N,m,n,f in scan(cap):
   print(N,m,n,f,flush=True)
   K,D,r,V=verify(N,m,n,f)
   a,b=red(N,D,r,K)
   print(json.dumps([N,m,n,list(map(int,f)),*[pack(K,v) for v in [D+(2 if N==6 else 0),a,b]],[pack(K,v) for v in V]]),file=out,flush=True)
if __name__=='__main__':
 from pathlib import Path
 run(int(sys.argv[1]) if len(sys.argv)>1 else 26,Path(__file__).with_name('cycles_3_6.jsonl'))
