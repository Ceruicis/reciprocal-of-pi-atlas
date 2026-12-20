"""Exact algebra and interval checks for the quintic rate. Python 3 + SymPy."""
import sympy as S
from sympy.polys.rings import ring
from functools import cache


t,n=S.symbols('t n')
M=t**5-3*t**4-15*t**3+12*t*t+27*t+9
K=S.QQ.alg_field_from_poly(S.Poly(M,t),alias="h",root_index=4)
R,x,y=ring('x y',K)
h=K.unit
D=h*(4*h*h+21*h+12)/K(15)
a=h*(2*h*h-12*h-9)/(D*15)
e=K.one/(3*(h+1))
A=12*e**3
B=(3*a*a-K.one/D)*e**3
U=2-x-x**2*a
W=(h-x)**2*x**2*(K.one/D)
b=(h-x)*(3*U**2-W)*e**3
f=U*(U**2-3*W)*e**3
P=x**5*B+A
assert P+b==(U**2+W)*e**2
assert f**2*D+x*x*b*b==(P+b)**3*D
G=y-b
C=x*x*y*y-(P+y)**3*D
def T(u):return u.diff(x)+b.diff(x)*u.diff(y)
L=K(1)/K(5)-4*f[(6,0)]/(5*B)
def J(L):
 g=f+x*G*L
 return (2*C*T(g)-g*T(C)).exquo(G)
q=D**5*A**3*B**2*K(15**15)/K(4*3**3*10**10)
@cache
def moment(l,r,j):
 def rf(t,a):return S.rf(t,a) if a>=0 else 1/S.rf(t+a,-a)
 return S.cancel((2*n+1)*S.rf(5*n+1,4)/12*rf(5*n+S.Rational(1,2),l+1)*rf(15*n+1,3*l)/rf(5*n+1,l)/rf(2*n+1,r)/rf(10*n+1,2*l+j)/rf(3*n+1,l-r-j))
def weight(L):
 T=J(L)
 Q=[K.zero for i in range(7)]
 for l in range(5):
  terms=[]
  for (I,Y),m in T.items():
   i,j=I-2,2-Y
   if (2*l-i)%5:continue
   r=(2*l-i)//5
   terms.append((-m*D**l*B**r*A**(l-r-j),moment(l,r,j)))
  den=S.lcm([v.as_numer_denom()[1] for m,v in terms])
  print(l,S.factor(den),len(terms))
  Rs=R.zero
  for m,v in terms:
   poly=S.Poly(S.cancel(v*den),n)
   for (i,),c in poly.terms():
    Rs+=x**i*(K.convert(c)*m)
  den1=sum(x**i*K.convert(c) for (i,),c in S.Poly(den,n).terms())
  p,r=divmod(Rs,den1)

  assert not r
  for (i,_),c in p.items():Q[i]+=c
 return Q
def eval_poly(c,h):
    v=K.zero
    for a in reversed(c): v=v*h+K(int(a))
    return v
mat=[
[9240,120960,161140,-101640,-53060],
[148668,281352,74108,-132058,-65452],
[81156,-94104,-313877,190945,96111],
[-76494,-155700,-49733,80254,37084],
[198,24360,33621,-28748,-14018],
[4506,7908,905,-3596,-1432],
[-474,-1176,-564,843,367]]
C0=21870*eval_poly([-2463,-7698,-4154,3904,1613],h)
Q=weight(L)
assert sum((x**i*(C0*v) for i,v in enumerate(Q)),R.zero)==sum(((15*x+7)**i*eval_poly(c,h) for i,c in enumerate(mat)),R.zero)
qpoly=[-2278125,731254022532,-329791640586848,12892142585241984,28137554400000,10000000000]
assert not eval_poly(qpoly,q)
assert S.Poly(sum(t**i*v for i,v in enumerate(qpoly)),t,modulus=11).is_irreducible
assert S.Poly(M,t,modulus=2).is_irreducible
lo=S.Rational('5.2288850327833275972041279760')
hi=lo+S.Rational(1,10**28)
assert M.subs(t,lo)<0<M.subs(t,hi)
def bound(v):
    a=b=S.Integer(0)
    for c in v.to_list():
        u=[a*lo,a*hi,b*lo,b*hi]
        a,b=min(u)+S.Rational(c),max(u)+S.Rational(c)
    return a,b
def between(v,a,b):
    l,r=bound(v)
    assert S.Rational(a)<l<=r<S.Rational(b),(float(l),float(r),a,b)
between(D,80,81)
between(A,0,'0.00184')
between(B,0,'0.000000604')
between(q,'0.00000311975641944819','0.00000311975641944820')
between(C0,0,10**11)
for v in Q: between(v,0,310)
between(D*(A+4**5*B+K.one/K(100))**3*625,0,'0.1')
# Use x in the polynomial ring for i*t in the half-angle substitution.
r=sum(((1+x)**i*(1-x)**(5-i)*(4**i*m) for (i,_),m in b.items()),R.zero)
r1=sum(((-x)**i*m for (i,_),m in r.items()),R.zero)
z=r*r1*10000-(1-x*x)**5
for j,(u,v) in enumerate([(-1,0),(-5,-4),(-4,-3),(79,80),(396,397),(378,379)]):
    between(z[2*j,0]*((-1)**j),u,v)
assert S.cancel(S.prod(n+S.Rational(k,15) for k in [1,2,4,7,8,11,13,14])/
    (n+1)**3/S.prod(n+S.Rational(k,10) for k in [12,14,15,16,18])*
    (2*n+3)*S.rf(5*n+6,4)/((2*n+1)*S.rf(5*n+1,4))-
    S.Rational(4*27*10**10,15**15)*S.rf(5*n+S.Rational(1,2),5)*S.rf(15*n+1,15)/
    (S.rf(5*n+1,5)*S.rf(2*n+1,2)*S.rf(3*n+1,3)*S.rf(10*n+1,10)))==0
print('Polynomial, pairing, five blocks, sign, rate, and Pochhammer ratio verified.')
