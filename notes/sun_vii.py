"""Algebraic reduction and numerical checks for VII2 and VII7.
The proofs use two_angle_corner_series.py (VII2) and sun_vii7_square.py (VII7)."""
import sympy as sp
import flint as fl
from flint import arb
from math import factorial
def algebra():
    w,e,h,x,y=sp.symbols("w e h x y")
    for b,c,M,A,B,H,C,E,L,t,rhs,aa,bb in [
      (4,9,28**2,5,24,15+2*(x+y)-3*x*y,28,1,7,sp.Rational(2,7),(1+sp.sqrt(2))/3,-sp.Rational(40,49),-sp.Rational(2,21)),
      (73,576,434**2,435257,2800512,870-73*(x+y)-48*x*y,6330324,4447,217,sp.Rational(242,217),221*sp.sqrt(2),sp.Rational(23337600,47089),sp.Rational(29280,217))]:
        sign=-1 if b==4 else 1
        U=4*(b+sign*2*sp.sqrt(c)*x)*(b+sign*2*sp.sqrt(c)*y)/M
        k=sp.cancel((1-U)/H)
        assert k.is_Rational and k>0
        r=49/sp.sqrt(3) if b==4 else sp.Rational(47089,1)/sp.sqrt(48)
        assert sp.expand((A+(sp.Integer(B)/2-A)*U)/k**sp.Rational(3,2)-r*(C-E*H))==0
        assert not sp.factor(H.subs({x:(3*x-1)/(1+x),y:(3*y-1)/(1+y)})*(1+x)*(1+y)-4*L*(t+x+y))
        F=sp.Rational(C,4*L)
        assert aa==-2*F*(t-1)*(t-2)/3 and bb==F*(1-t/3)-E
        assert not sp.simplify(rhs*sp.sqrt(L)-2*F/(3*sp.sqrt(t))-(sp.sqrt(7)/3 if b==4 else 0))
        if b!=4:assert bb/aa==sp.Rational(13237,48620)
    # Symmetric fourth power, followed by the Laplace transform.
    f=[1,e/4]
    for i in range(1,5):
        p=f[i]
        nxt=sp.expand((e-sp.Rational(i,2))*p+w*sp.diff(p,w)-i*w**2*f[i-1]/4)
        f.append(nxt/(4-i) if i<4 else nxt)
    a=sp.expand(f[-1])
    res=0
    for j in range(0,5,2):
        v=a.coeff(w,j).subs(e,-e-sp.Rational(1,2))*sp.prod(e-k for k in range(j))
        res+=sp.cancel(-192*v/((e-j+1)*(e-j+2)))*h**(4-j)
    op=h**4*(2*e+1)*(2*e+3)*(2*e+5)-h**2*(2*e+1)*(20*e**2+20*e+9)+16*e*(e-1)*(2*e-1)
    assert not sp.expand(res-op)
    A,B,C,D=sp.Poly(op,e).all_coeffs()
    P=h*(h*h-1)*(h*h-4)
    p=sp.diff(P,h)/(2*P)
    q=(5*h*h-9)*h/(16*P)
    assert not sp.factor((3*A+B)/(A*h)-3*p)
    assert not sp.factor((A+B+C)/(A*h*h)-sp.diff(p,h)-2*p*p-4*q)
    assert not sp.factor(D/(A*h**3)-2*sp.diff(q,h)-4*p*q)
    print("Algebraic reductions and differential operators verified.")
def numeric():
    fl.ctx.prec=3000
    N=940
    # Moments of s-1/2 for ds/sqrt(s-s^3).
    a=arb(1)/4
    M=[a.gamma()*arb.pi().sqrt()/(2*(3*a).gamma())]
    M.append(arb.pi()/M[0]-M[0]/2)
    for i in range(N-2):
        M.append((3*i*M[i-1]+(2*i+1)*M[i]-12*(i+1)*M[i+1])/(4*(2*i+3)))
    v=fl.arb_poly([z/factorial(i) for i,z in enumerate(M)])
    v=v*v
    for h in (arb(2)/7,arb(242)/217):
        r=1/(1+h)
        S=T=arb(0)
        b=r.sqrt()
        for i in range(N):
            term=b*v[i]
            S+=term
            T-=(i+a*2)*r*term
            b*=-r*(i+a*2)
        err=M[0]**2*r.sqrt()*r**N/(1-r)
        I=S+arb(0,err)
        Ip=T+arb(0,err*r*(N+a*2+r/(1-r)))
        if h<1:d=-40*Ip/49-2*I/21-arb.pi()*arb(7).sqrt()/3
        else:d=Ip/I+arb(13237)/48620
        assert abs(d)<arb('1e-95')
        print("Numerical residual only:",d.str(5))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    algebra()
    numeric()
