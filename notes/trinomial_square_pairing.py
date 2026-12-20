"""Exact checks for the two-angle trinomial family. Python, SymPy, mpmath."""
from math import comb
from fractions import Fraction as Q
from functools import cache
import sympy as sp
import mpmath as mp

def check_hexagon():
    x,y,u,v=sp.symbols('x y u v')
    z=x*y-u*v
    f=sp.Matrix([x,y,z])
    fx=sp.Matrix([-u,0,-u*y-x*v])
    fy=sp.Matrix([0,-v,-u*y-x*v])
    def circle(p):
        return sp.reduced(sp.expand(p),[u**2+x**2-1,v**2+y**2-1],u,v,x,y)[1]
    assert circle(f.dot(f)-1-2*x*y*z)==0
    assert circle(f.dot(fx.cross(fy))-x*y*z+1)==0
    coeff=[]
    for n in range(391):
        w=sum(comb(n,k)*comb(2*k,k)*comb(2*n-4*k,n-2*k) for k in range(n//2+1))
        if n<=32:
            assert w==sum(comb(n,k)*4**(n-k)*(-1)**k*sum(comb(k,j)**3 for j in range(k+1)) for k in range(n+1))
        coeff.append(comb(2*n,n)*w)
    for d,a,b,t,N in [(32,1,6,8*mp.sqrt(2),390),
                      (416,157,990,104*mp.sqrt(26),65),
                      (-880,19,126,11*mp.sqrt(110)/2,52),
                      (-10384,719,6630,649*mp.sqrt(3894)/18,32),
                      (1123616,7897919,110039130,280904*mp.sqrt(70226)/3,18)]:
        s=sum(Q(coeff[n]*(a+b*n),d**n) for n in range(N+1))
        err=abs(mp.pi*s.numerator/s.denominator/t-1)
        print('Hexagon',d,N,mp.nstr(err,7))
        assert err<mp.mpf('1e-70')

def check_geometry():
    x,y,u,v,A,B=sp.symbols("x y u v A B")
    f=sp.Matrix([A*x,B*y,u*v])
    dx=sp.Matrix([-A*u,0,x*v])
    dy=sp.Matrix([0,-B*v,u*y])
    H=f.dot(f)
    def circle(p):
        return sp.expand(sp.expand(p).subs({u**2:1-x**2,v**2:1-y**2}))
    assert circle(f.dot(dx.cross(dy))-A*B*(1-x*x*y*y))==0
    a,b=4*B**2-2,4*A**2-2
    C=16-(a-2)*(b-2)
    assert circle(16*H-C-(4*x**2-2+a)*(4*y**2-2+b))==0
    assert sp.expand((A**2+B**2)*(A**2*x**2+B**2*y**2)
                     -(A**2*x-B**2*y)**2-A**2*B**2*(x+y)**2)==0

@cache
def T(n,a):
    if n<2:return Q(1) if n==0 else a
    return ((2*n-1)*a*T(n-1,a)+(n-1)*(4-a*a)*T(n-2,a))/n

def U(n,a):
    return T(n+1,a)+(2-a)*T(n,a)

def numerical(a,b,N):
    a,b=Q(a),Q(b)
    for r in (a,b):
        for n in range(12):
            assert T(n,r)==sum(comb(n,2*j)*comb(2*j,j)*r**(n-2*j)
                               for j in range(n//2+1))
    C=16-(a-2)*(b-2)
    assert (abs(a)+2)*(abs(b)+2)<C
    z=Q(0)
    for n in range(N):
        z+=Q(comb(2*n,n)*(2*n+1),(-4*C)**n)*(16*T(n,a)*T(n,b)-U(n,a)*U(n,b))
    if a==2:
        w=sum(Q(comb(2*n,n)**2,(-64)**n)*T(n,b)*(8+4*(6+b)*n+(b-2)/(n+1))
              for n in range(N))
        # Absorbing the shifted T leaves the last boundary term.
        last=Q(16*N*comb(2*N,N)**2,(-64)**N)*T(N,b)
        assert z/2-w==last
    m=lambda x:mp.mpf(x.numerator)/x.denominator
    err=abs(mp.pi*m(z)*mp.sqrt(m((a+2)*(b+2)))/(2*m(C)**mp.mpf("1.5"))-1)
    print(a,b,N,mp.nstr(err,7))
    assert err<mp.mpf('1e-70')

if __name__=='__main__':
    mp.mp.dps=105
    check_hexagon()
    check_geometry()
    for case in [(1,1,350),(2,1,650),(Q(1,2),1,300),(-1,1,480)]:
        numerical(*case)
