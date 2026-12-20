"""Check both sphere maps, the two representative sums and the polynomial family.
Run with Python 3, SymPy and mpmath. All finite sums use integer arithmetic.
"""
from math import comb
from functools import cache
import mpmath as mp
mp.mp.dps=100
@cache
def B(m):return comb(2*m,m)
def C(m):return B(m)//(m+1)
def U(m):return 16*C(m)+C(m+1)
def V(m):return 64*B(m)+4*B(m+1)+B(m+2)
def A(n):return sum(comb(n,k)*U(n+k)*V(2*n-k) for k in range(n+1))
def W(m):return 512*C(m)+32*C(m+1)+3*C(m+2)
def Z(m):return 2048*B(m)+128*B(m+1)+12*B(m+2)+3*B(m+3)
def h(f,n,k):return sum(comb(k,i)*64**(k-i)*f(n+2*k+i) for i in range(k+1))
def E(n):return sum(comb(n,k)*h(W,n,k)*h(Z,n,n-k) for k in range(n+1))
def Hex1(n):
 return sum(comb(n,k)*comb(n-k,k-j)*B(n-2*k)*B(j)*2**j*(14*n-20*k+15*j+2) for k in range(n//2+1) for j in range(k+1))

import sympy as sp
def fast_hex(n):
    total=0
    for k in range(n//2+1):
        r=comb(n,k)*comb(n-k,k)*B(n-2*k)
        for j in range(k+1):
            total+=r*(14*n-20*k+15*j+2)
            r=r*4*(k-j)*(2*j+1)//((n-2*k+1+j)*(j+1))
    return total

def geometry():
    x,y,u,v,a,b,c,p,q,r,t=sp.symbols("x y u v a b c p q r t")
    def reduce(g):
        return sp.reduced(sp.expand(g),[u*u+x*x-1,v*v+y*y-1],u,v,x,y)[1]
    z=x*y-u*v
    f=sp.Matrix([a*x,b*y,c*z])
    du=sp.Matrix([-a*u,0,-c*(x*v+y*u)])
    dv=sp.Matrix([0,-b*v,-c*(x*v+y*u)])
    assert reduce(f.dot(du.cross(dv))-a*b*c*(x*y*z-1))==0
    assert reduce(1+2*x*y*z-x*x-y*y-z*z)==0
    # p=P(s), q=P(t), r=P'(s), t=P'(t)
    f=sp.Matrix([x*q,y*p,u*v])
    du=sp.Matrix([-u*q,-2*x*y*u*r,x*v])
    dv=sp.Matrix([-2*x*y*v*t,-v*p,u*y])
    assert reduce(f.dot(du.cross(dv))-p*q+x*x*y*y*(p+2*u*u*r)*(q+2*v*v*t))==0

def family(m):
    z=sp.Symbol('z')
    M=2**(5*m-1)
    g=M-sum(C(i-1)*32**(m-i)*z**i for i in range(1,m+1))
    U=g-2*z*g.diff(z)
    V=(4+z)*g+2*z*(4-z)*g.diff(z)
    R=sp.expand((g*g-M*M*(1-z/8))/z)
    assert sp.degree(R,z)==2*m-1
    assert all(c>=0 for f in [U,V,R] for c in sp.Poly(f,z).all_coeffs())
    def evaluate(n):
        def moment(f,k,b):
            return sum(int(c)*b(n+j) for (j,),c in sp.Poly(f*R**k,z).terms())
        return sum(comb(n,k)*moment(U,k,C)*moment(V,n-k,B) for k in range(n+1))
    return evaluate

def verify(f,d,N,rhs,linear):
    # Horner accumulation, no rounding before comparison with pi.
    z=0
    for n in range(N+1):
        z=d*z+B(n)*f(n)*((2*n+1) if linear else 1)
    err=abs(mp.pi*z/(d**N)/rhs-1)
    print(f.__name__, N+1, "terms", mp.nstr(err,8))
    assert err<mp.mpf("1e-72")

if __name__=="__main__":
    geometry()
    for n in range(26):
        assert fast_hex(n)==Hex1(n)
    for m,f in [(1,A),(2,E)]:
        kernel=family(m)
        for n in range(6):
            assert kernel(n)==f(n)
    verify(fast_hex,40,390,10*mp.sqrt(5),False)
    verify(A,-2**12,88,2**12,True)
    verify(E,-2**22,55,2**22,True)
