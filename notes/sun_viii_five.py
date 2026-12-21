"""Five mixed trinomial series for 1/pi.  Run: python sun_viii_five.py

Requires Python 3, SymPy and its dependency mpmath. No external data.
All certificate computations are exact. At the end of each case we also
run an independent, floating-point check of the original series.
"""
from math import comb, gcd
import sympy as sp
import mpmath as mp

if not __debug__:
    raise RuntimeError("Please run without -O. Assertions check the certificates.")

Q, fac, sqrt = sp.Rational, sp.factor, sp.sqrt
u, x, z, h = sp.symbols("u x z h")
P = u*(1-u)


def zero(expr):
    num = sp.together(expr).as_numer_denom()[0]
    if sp.expand(num) != 0:
        raise AssertionError(fac(num))


# a,c1,b,c2,M | A,B,pi*S | h, complementary branch, rho, number of terms
DATA = [
    (48,1,15,-5,-552230, 158424,18611,199969*sqrt(23)/20,
     Q(1,24),False,Q(25,1127),70),
    (46,1,7,1,97200, 31999440,2789843,2950290*sqrt(15),
     -Q(1,23),False,Q(1,25),85),
    (22,1,5,1,10584, 44880,4189,15705*sqrt(2),
     -Q(1,11),False,Q(1,9),120),
    (1166,25,4,25,249696, 6600,-917,(25806*sqrt(15)+75123*sqrt(2))/5,
     -Q(1,11),True,Q(2401,2601),3250),
    (11546,49,4,49,3844000, 5313,-4852,(335110*sqrt(55)+728035*sqrt(15))/56,
     -Q(1,23),True,Q(23409,24025),10000),
]
MULT = [
    (Q(46,25),-Q(12949,240),Q(8162,15625)),
    (-460,-Q(284856,23),Q(655620,121)),
    (-Q(44,7),-Q(6024,77),Q(4188,35)),
    (-253,-Q(2946,11),Q(312,5)),
    (-Q(1081,8),-Q(14091,92),Q(2625,242)),
]


def check_kernel():
    # e^2=c, and v is the square of the tangent of a half angle.
    b, e, y, v = sp.symbols("b e y v")
    ap, am = b+2*e, b-2*e
    D = ap*am
    U, V, W = 1-y*ap**2, 1-y*D, 1-y*am**2
    for a, expected in [(ap, U+V*v), (am, V+W*v)]:
        zero(1+v-y*a*(ap+am*v)-expected)
    zero(U*W-V**2+16*e**2*y)
    lam = 1-16*e**2*y/V**2
    zero(((U+V*v)*(V+W*v)).subs(v, U/(V*x))
         - U*V*(1+x)*(x+lam)/x**2)
    # Check the change of arcsine measure in the outer variable.
    t, t0, t1, d = sp.symbols("t t0 t1 d")
    v = (t-t0)*(1-d*z*t1)/((t1-t0)*(1-d*z*t))
    s = lambda w: z*w/(1-d*z*w)
    zero(s(t)-((1-v)*s(t0)+v*s(t1)))
    zero(sp.diff(v,t)**2*(t-t0)*(t1-t)*(1-d*z*t)**2
         - v*(1-v)*(1-d*z*t0)*(1-d*z*t1))



def check_divergence():
    # Verify the identity before specialization. Differentiate the square
    # relation to eliminate H'. Other lowercase variables are independent.
    p, r, l, H, k, dp, dr, dl, dk = sp.symbols("p r l H k dp dr dl dk")
    dH = H*(dr/r + dr/(r+1) + (dr+dl)/(r+l) - dp/p)/2
    beta = p*H*dr/(r*(r+1))
    U = p*(k+H/(x-r))
    V = beta*x*(x+1)/(x-r)
    Uu = sum(sp.diff(U,v)*dv for v,dv in ((p,dp),(H,dH),(r,dr),(k,dk)))
    C2 = dp*k+2*p*dk-beta
    E = -p*k*dl+(p*H*dl+beta*l*(l-1))/(r+l)
    zero(2*Uu+2*sp.diff(V,x)-U*(dp/p+dl/(x+l))
         - V*(1/x+1/(x+1)+1/(x+l))-C2-E/(x+l))


def common(t):
    v = 1-t*t*u
    w = 1+t*(t+2)*u
    y = 1-2*t*t*u
    d = 1-t+2*t*u
    f = d-2*t*t*(1+t)*u
    L = 1-4*t*t*v*w/(1+t)**2
    # Rows are (r,H,K,delta).
    r1 = (-y**2, 4*v*y, sp.Integer(-2), -t**4/(1+t)**2)
    r2 = (-(f/d)**2, 4*w*(y-t)*f/d**3, -2*(1+t)/d, -t**4*(1-t)/(1+t))
    return L, r1, r2


def third(q, L):
    # Only r and the positive endpoint flux s are input. Recover H and K.
    w = u/q**2
    if q == 24:
        N = (196*w**2-192*w+621)*(21609*w**2-1618*w+9)**2
        d = 9-4112*w+204197*w**2-500094*w**3
        scale, s = 25, sp.Integer(93750)
        target_K = 625*(1166886*w**3+11849327*w**2-2743312*w+27099)/(32*d)
        target_C = Q(1881875,64)
    elif q == 23:
        N = 20*(5*w+6)*(5-27*w)**2*(5-621*w)**2
        d = 25-9510*w+272781*w**2
        scale, s = 11, 2783*sqrt(55)/10
        target_K = 121*(457731*w**2-768150*w+12275)/(46*d)
        target_C = Q(59411,92)
    else:
        assert q == 11
        N = 12*(3*w+2)*(1-11*w)**2
        d = 1-61*w
        scale, s = 5, 275*sqrt(15)/6
        target_K = 25*(93-173*w)/(22*d)
        target_C = Q(2325,44)
    r = fac((u-1)*N/(scale*d)**2)
    delta = sp.cancel(1/s**2)
    row = complete(r,L,d,delta)
    zero(row[2]-target_K)
    zero(coefficients(L,row)[0]-target_C)
    return row


def complete(r,L,d,delta):
    # Factor the rational function over Q, checking every multiplicity.
    sq = fac(-r*(1+r)*(L+r)/(delta*P))
    def root(poly):
        c, factors = sp.factor_list(poly,u)
        assert c > 0 and all(e % 2 == 0 for _,e in factors)
        return sqrt(c)*sp.prod(v**(e//2) for v,e in factors)
    num, den = sq.as_numer_denom()
    H = fac(root(num)/root(den))
    if H.subs(u,1) < 0:
        H = -H
    assert H.subs(u,1) > 0
    zero(sq-H**2)
    beta = fac(P*H*r.diff(u)/(r*(1+r)))
    C = sp.Symbol("C")
    ks = sp.symbols(f"k0:{sp.degree(d,u)+1}")
    k = sum(a*u**j for j,a in enumerate(ks))/d
    eq = sp.together(P.diff(u)*k+2*P*k.diff(u)-beta-2*C).as_numer_denom()[0]
    sol = sp.solve(sp.Poly(eq,u).all_coeffs(), [C,*ks], dict=True)
    assert len(sol)==1 and C in sol[0]
    K = fac(k.subs(sol[0]))
    return r, H, K, delta


def reflected(row):
    r,H,K,delta = row
    return -1-r,H,-K,-delta


def coefficients(L, row):
    r,H,K,delta = row
    zero(r*(1+r)*(L+r)+delta*P*H**2)
    beta = fac(P*H*r.diff(u)/(r*(1+r)))
    C = fac((P.diff(u)*K+2*P*K.diff(u)-beta)/2)
    E = fac(-P*K*L.diff(u)+(P*H*L.diff(u)+beta*L*(L-1))/(L+r))
    assert C.is_Rational and sp.Poly(E,u,domain=sp.QQ).degree() <= 2
    return C,E,beta


def check_boundary(L, row, beta):
    r,H,K,delta = row
    for f in (r,H,K,beta):
        den = sp.Poly(sp.cancel(f).as_numer_denom()[1],u)
        assert den.count_roots(0,1)==0
    num = sp.Poly(sp.cancel(r).as_numer_denom()[0],u)
    assert num.count_roots(0,1)==sum(int(num.eval(e)==0) for e in (0,1))
    assert r.subs(u,Q(1,2)) < 0
    flux = sp.S.Zero
    for e in (0,1):
        if r.subs(u,e)==0:
            speed = sp.cancel(-r/P).subs(u,e)
            assert speed > 0 and delta > 0
            psi = sp.simplify(H.subs(u,e)/sqrt(speed*L.subs(u,e)))
            zero(psi**2*delta-1)
            flux += (2*e-1)*psi
    return flux


def parameters(data, ell):
    a,c1,b,c2,M,_,_,_,t,swap,rho,_ = data
    D = b*b-4*c2
    end = [a-2*sqrt(c1), a+2*sqrt(c1)]
    if t < 0 and not swap:
        end.reverse()
    z0 = Q(1,M)
    assert min(1-D*z0*v for v in end)>0
    radius = D if c2<0 else (b+2*sqrt(c2))**2
    assert 0 < rho == (a+2*sqrt(c1))*radius/abs(M) < 1
    s0,s1 = [z*v/(1-D*z*v) for v in end]
    s = (1-u)*s0+u*s1
    R2 = 1/((1-D*z*end[0])*(1-D*z*end[1]))
    lam = 1-16*c2*s*(1+D*s)
    zero(lam.subs(z,z0)-ell)
    assert sp.Poly(ell,u).count_roots(0,1)==0 and ell.subs(u,0)>0
    R = sqrt(R2.subs(z,z0))
    logR = fac((z*R2.diff(z)/(2*R2)).subs(z,z0))
    E = fac((-z*lam.diff(z)).subs(z,z0))
    # Recover the end parameters by inverting the change of variables.
    v2 = 3-2/t
    y0,y1 = 1/(1+t), (1-t*t*(t+2))/(1+t)
    if swap:
        y0,y1 = 2*y0/sqrt(v2),2*y1/sqrt(v2)
    assert Q(b*b,c2) == (16/v2 if swap else v2)
    for y,te in zip((y0,y1),end):
        zero((y-1)/(y+1)-D*z0*te)
    zero(R**2-(1+y0)*(1+y1)/4)
    zero(logR-(y0+y1-2)/4)
    zero(E-((1-u)*y0+u*y1)*((1-u)*(1-ell.subs(u,0))+u*(1-ell.subs(u,1))))
    return R,logR,E


def vector(E):
    return sp.Matrix([sp.expand(E).coeff(u,k) for k in range(3)])


def verify(i, data):
    a,c1,b,c2,M,A,B,W,t,swap,rho,_ = data
    L,r1,r2 = common(t)
    rows = [r1,r2,third(int(t.q),L)]
    ell = 1-L if swap else L
    R,logR,E = parameters(data,ell)
    cs,ee,flux = [],[],[]
    for j,row in enumerate(rows):
        c,e,beta = coefficients(L,row)
        if j<2:
            assert c==1
        if swap:
            row = reflected(row)
            C2,E2,be2 = coefficients(ell,row)
            zero(C2+c)
            zero(E2-e)
            zero(be2+beta)
            c,e,beta = C2,E2,be2
        flux.append(check_boundary(ell,row,beta))
        cs.append(c)
        ee.append(e)
    assert [sp.sign(f) for f in flux] == ([-1,-1,0] if swap else [0,0,1])
    # Recover the primitive linear weight from three columns.
    mat = sp.Matrix.hstack(*(vector(e) for e in ee))
    assert mat.det() != 0
    normalized = mat.inv()*vector(E)
    ratio = fac(sum(v*c for v,c in zip(normalized,cs))-logR)
    assert (ratio.q,ratio.p)==(A,B) and gcd(A,B)==1
    m = A*normalized
    assert tuple(m)==MULT[i]
    zero(sum(j*k for j,k in zip(m,cs))-(B+A*logR))
    zero(sum(j*k for j,k in zip(m,ee))-A*E)
    answer = sp.simplify(R*sum(j*k for j,k in zip(m,flux)))
    zero(answer-W)
    print(f"({i+1})  weight {A}n{B:+d},  M={M},  rho={rho}")
    print("     R =", R, "  m =",tuple(m))
    print("     flux =",flux, "  pi*S =",answer)


def direct_test(data):
    # Numerical check only. The geometric tail bound is independent of
    # cancellation. Check the recurrence against integer coefficient sums.
    a,c1,b,c2,M,A,B,W,_,_,rho,N = data
    mp.mp.dps = 127
    def T(b,c):
        prev,cur = mp.mpf(0),mp.mpf(1)
        for k in range(N):
            if k < 16:
                expected = sum(comb(k,2*j)*comb(2*j,j)*b**(k-2*j)*c**j
                               for j in range(1+k//2))
                assert cur == expected
            yield cur
            prev,cur = cur,((2*k+1)*b*cur-k*(b*b-4*c)*prev)/(k+1)
    total = mp.mpf(0)
    power = mp.mpf(1)
    for n,f,g in zip(range(N),T(a,c1),T(b,c2)):
        total += (A*n+B)*power*f*g*g
        power /= M
    tail = rho**N*(A*N+abs(B)+A*rho/(1-rho))/(1-rho)
    assert tail < Q(1,10**100)
    err = abs(total-mp.mpf(str(sp.N(W,128)))/mp.pi)
    assert err < mp.mpf('1e-100')
    print("     original series:",N,"terms, residual",mp.nstr(err,6),
          "tail bound",tail.evalf(4))


if __name__ == "__main__":
    check_kernel()
    check_divergence()
    assert len({Q(row[3],row[2]**2) for row in DATA})==len(DATA)
    for i,row in enumerate(DATA):
        verify(i,row)
        direct_test(row)
    print("All five cases passed.")
