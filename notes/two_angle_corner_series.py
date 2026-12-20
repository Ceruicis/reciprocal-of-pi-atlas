"""Two-angle square completion with corner contributions.
Python >= 3.10, SymPy. The symbolic proof checks use only exact arithmetic.
Optional --sum runs direct independent numerical checks of both input series.
"""
import sys
from math import comb
import sympy as sp

s,t,x,y = sp.symbols("s t x y")
q,p = s+t,s*t
P = lambda u:u*(1-u**2)
def zero(expr):
    if sp.cancel(expr)!=0:
        raise AssertionError(sp.factor(expr))
def swap(f):
    return f.xreplace({s:t,t:s})

def square(Q,B,C,M,L):
    """G=(1-q+p)B+(2-q)pC, F=B+(2-q)C.
    On G=0, Z^2=-M*(L*(1-q)*(s-t)/F)^2.
    """
    F=B+(2-q)*C
    G=(1-q+p)*B+(2-q)*p*C
    R=2*q*B+(1+q)*(2-q)*C
    T=(2-q)*B+q*q*C
    zero(F*p-G-(q-1)*B)
    zero(F*(1-q+p)-G-(1-q)*(2-q)*C)
    zero(F*(1+q+p)-G-R)
    zero(F*(s-t)**2+4*G-(2-q)*T)
    zero(Q*B*C*R - M*L**2*T)
    return G

def half(N,H,Q):
    return (Q*sp.diff(P(s),s)-sp.diff(Q,s)*P(s))*N*H + 2*Q*P(s)*(sp.diff(N,s)*H-N*sp.diff(H,s))

def check_div(N,H,Q,d):
    # Verify 2 Q Z div V(N/H)=d after clearing the denominator H^2.
    zero(H-swap(H))
    m=half(N,H,Q)
    zero(m+swap(m)-d*H**2)

def reconstruct(N,H,Q,basis,weights):
    # Solve for the numerator and the coefficients of the target polynomial.
    cols=[]
    for f in basis:
        b=half(f,H,Q)
        cols.append(sp.Poly(b+swap(b),s,t).as_dict())
    for w in weights:
        cols.append(sp.Poly(-H**2*w,s,t).as_dict())
    exps=set().union(*(set(c) for c in cols))
    mat=sp.Matrix([[c.get(e,0) for c in cols] for e in sorted(exps)])
    ns=mat.nullspace()
    if len(ns)!=1:raise AssertionError(len(ns))
    cand=sp.expand(sum(c*f for c,f in zip(ns[0],basis)))
    zero(sp.Poly(cand,s,t).monic().as_expr()-sp.Poly(N,s,t).monic().as_expr())
    print("Recovered numerator up to scale:",sp.factor(cand/sp.Poly(cand,s,t).content()))

def flux(N,H,Q):
    # Contributions in units of pi. At (0,0) the first numerator vanishes
    # to order >=2, so f is bounded there even though H has a double zero.
    ans=[]
    for i,j in ((0,0),(1,0),(0,1),(1,1)):
        at={s:i,t:j}
        if H.subs(at)!=0:
            ans.append(0)
            continue
        u,v=1-2*i,1-2*j
        a=u*sp.diff(H,s).subs(at)
        b=v*sp.diff(H,t).subs(at)
        if a==b==0 and i==j==0:
            if min(sum(m) for m in sp.Poly(N,s,t).monoms())<2:
                raise AssertionError("Need a bounded f")
            if sp.Poly(sp.expand(H-9*q*q),s,t).total_degree()<3 or min(sum(m) for m in sp.Poly(H-9*q*q,s,t).monoms())<3:
                raise AssertionError("Wrong quadratic term")
            ans.append(0)
            continue
        if min(a,b)<=0:raise AssertionError((i,j,a,b))
        k=u*(1+i)*N.subs(at)
        zero(k-v*(1+j)*swap(N).subs(at))
        ans.append(sp.simplify(-k/sp.sqrt(Q.subs(at)*(1+i)*(1+j)*a*b)))
    print("Flux/pi in order 00,10,01,11:",ans)
    return sum(ans)

def angular(H,Q):
    zero(H.subs({x:(3*s-1)/(1+s),y:(3*t-1)/(1+t)})-4*Q/(1+q+p))
    zero((sp.diff((3*s-1)/(1+s),s)**2)/(1-((3*s-1)/(1+s))**2)-2/((1+s)*P(s)))

def first():
    # The value 16/9 follows by requiring 2 a q^2+b(1+q)(2-q)
    # to be a square up to a scalar. Fix a=9.
    a,b,u=sp.symbols("a b u")
    zero(sp.discriminant(2*a*u**2+b*(1+u)*(2-u),u)-b*(9*b-16*a))
    Q=18+7*q
    G=square(Q,9*q,16,288,q+4)
    H=51-10*(x+y)+x*y
    angular(H,Q)
    W=(9*(1+x)*(1+y)-11*(1-x)*(1-y))/2
    zero(50-W-H)
    N=(s-3*t)*(15*s+3*t+7*q*t)
    reconstruct(N,q*G,Q,[s**j*t**(i-j) for i in (2,3) for j in range(i+1)],[1,q,p])
    d0=-(18*q+7+21*p)
    d1=12+23*q+42*p
    check_div(sp.Integer(1),q,Q,d0)
    check_div(N,q*G,Q,d1)
    f0=flux(sp.Integer(1),q,Q)
    f1=flux(N,q*G,Q)
    A,B,c=sp.symbols("A B c")
    # <(C-D H)/H^(3/2)>, with C=50*B/2 and -D=A-B/2.
    target=25*B*(1+q+p)/4+(A-B/2)*Q
    # At scale c=1 solve for the ratio, then take primitive integers.
    sol=sp.solve(sp.Poly(target-(d1+c*d0)/2,s,t).coeffs(),(A,B,c),dict=True)[0]
    print("Unscaled (A,B,c):",sol[A],sol[B],sol[c])
    zero(sol[A]*5-11)
    zero(sol[B]*5-42)
    zero(sol[c]+3)
    zero(sp.simplify(5*sp.sqrt(50)*(f1-3*f0)-sp.Rational(75,2)))
    print("Super Catalan sum: all exact checks passed.")

def sun():
    Q=2+7*q
    G=square(Q,(5*q+2)**2,32*q,576,q*(5*q+2))
    H=15+2*(x+y)-3*x*y
    angular(H,Q)
    N=(q+2)*(7*t*(s+3*t)-(5*q+2))
    reconstruct(N,G,Q,[s**j*t**(i-j) for i in range(4) for j in range(i+1)],[1,q,p])
    d0=-(2*q+7+21*p)
    d1=q-4
    check_div(sp.Integer(1),q,Q,d0)
    check_div(N,G,Q,d1)
    f0=flux(sp.Integer(1),q,Q)
    f1=flux(N,G,Q)
    U=(2-3*x)*(2-3*y)/49
    zero(1-U-3*H/49)
    zero(sp.simplify((5+7*U)*(sp.Rational(49,3))**sp.Rational(3,2)-49/sp.sqrt(3)*(28-H)))
    zero(7*(1+q+p)-Q+(d0+2*d1)/3)
    zero(sp.simplify(49/sp.sqrt(3)*(-2*f0-4*f1)/3-49*(sp.sqrt(3)+sp.sqrt(6))/9))
    print("Sun VII2: all exact checks passed.")

def direct(N=215):
    from mpmath import mp
    mp.dps=105
    B=[comb(2*j,j) for j in range(N+1)]
    partial=0
    other=0
    last,T=0,1
    for n in range(N+1):
        S=0
        for k in range(n+1):
            cat,rem=divmod(B[k]*B[n-k],comb(n,k))
            if rem:raise AssertionError((n,k))
            S+=9**k*(-11)**(n-k)*B[k]*B[n-k]*cat
        partial=partial*1600+(42*n+11)*B[n]*S
        other=other*784+(24*n+5)*B[n]*T*T
        last,T=T,((2*n+1)*4*T+20*n*last)//(n+1)
    for w,D,c in [(partial,1600,mp.mpf(75)/2),(other,784,49*(mp.sqrt(3)+mp.sqrt(6))/9)]:
        print("Numerical residual at n =",N,mp.nstr(mp.mpf(w)/D**N-c/mp.pi,9))

if __name__=="__main__":
    first()
    sun()
    if "--sum" in sys.argv:
        direct()
