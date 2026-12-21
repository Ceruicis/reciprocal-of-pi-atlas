"""Exact checks for the two mixed trinomial identities (4) and (5).

Run with Python 3 and SymPy, without -O. No data files or search needed.
The final numerical sums are separate from the proof.
"""
from math import comb
import sympy as sp

if not __debug__:
    raise RuntimeError("Please run without -O. The certificate checks use assertions.")

Q = sp.Rational
u, x, z, h = sp.symbols("u x z h")
P = u*(1-u)
fac = sp.factor


def zero(expr):
    num = sp.together(expr).as_numer_denom()[0]
    if sp.expand(num) != 0:
        raise AssertionError(fac(num))


# a, b, c, M, A, B, t0, t1, h, R, L, C, E, pi times the desired answer
DATA = {
    4: (4, 1, -1, -50, 40, 13, 2, 6, Q(1, 2), 5*sp.sqrt(3)/12,
        (5*u**2-16*u+20)/36, Q(13, 6), -5*(5*u-8)*(11*u+16)/54,
        55*sp.sqrt(15)/9),
    5: (7, 10, 10, 3240, 1435, 113, 9, 5, -Q(2, 7), 18*sp.sqrt(5)/35,
        (21609+21952*u-1536*u**2)/60025, Q(2308, 7),
        656*(343-48*u)*(2401-1276*u)/420175, 1452*sp.sqrt(5)),
}
WEIGHTS = {4: (Q(10, 9), -2, Q(55, 18)),
           5: (-Q(28, 3), -Q(208, 7), Q(7744, 21))}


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


def check_parameters(i):
    a, b, c, M, A, B, t0, t1, _, pref, L, C, E, _ = DATA[i]
    D = b*b-4*c
    assert sorted((t0, t1)) == [a-2, a+2]
    z0 = Q(1, M)
    assert min(1-D*t*z0 for t in (t0, t1)) > 0
    s0 = z*t0/(1-D*z*t0)
    s1 = z*t1/(1-D*z*t1)
    s = (1-u)*s0+u*s1
    R2 = 1/((1-D*z*t0)*(1-D*z*t1))
    ell = 1-16*c*s*(1+D*s)
    zero(R2.subs(z, z0)-pref**2)
    zero(ell.subs(z, z0)-L)
    zero((B+A*z*sp.diff(R2,z)/(2*R2)).subs(z,z0)-C)
    zero((-A*z*sp.diff(ell,z)).subs(z,z0)-E)
    assert min(L.subs(u,j) for j in (0,1)) >= Q(1,4)
    assert sp.diff(L,u).subs(u,0)*sp.diff(L,u).subs(u,1) > 0
    rho = (a+2)*(D if c < 0 else (b+2*sp.sqrt(c))**2)/abs(M)
    assert 0 < rho < Q(3,4)


def common(t):
    V = 1-t*t*u
    W = 1+t*(t+2)*u
    Y = 1-2*t*t*u
    d = 1-t+2*t*u
    f = d-2*t*t*(1+t)*u
    L = 1-4*t*t*V*W/(1+t)**2
    # (r, H, K, delta)
    r1 = (-Y**2, 4*V*Y, sp.Integer(-2), -t**4/(1+t)**2)
    r2 = (-(f/d)**2, 4*W*(Y-t)*f/d**3, -2*(1+t)/d, -t**4*(1-t)/(1+t))
    return L, r1, r2


def check_common():
    L, r1, r2 = common(h)
    for row in (r1,r2):
        r,H,K,delta = row
        zero(r*(1+r)*(L+r)+delta*P*H**2)
        beta = P*H*sp.diff(r,u)/(r*(1+r))
        zero(sp.diff(P,u)*K+2*P*sp.diff(K,u)-beta-2)
    # Recover the two fractional linear functions by interpolation.
    for row, root in [(r1, 1/h**2), (r2, -1/(h*(h+2)))]:
        # Solve f(0)=1, f(1)=1-2h^2, f(root)=-1.
        v = (h*h-1/root)/(1-h*h)
        ratio = (1-(2/root+v)*u)/(1+v*u)
        zero(row[0]+ratio**2)
        zero(L.subs(u,root)-1)


def third(i, L):
    if i == 4:
        zero(L.subs(u,1)-Q(1,4))
        return -u/4, u-4, sp.Integer(-2), Q(5,576)
    # Choose a positive parameter by requiring the quartic to be a square.
    a = sp.Symbol("alpha")
    d = (u+a)**2+P
    G = sp.expand(L*d**2-4*P*(u+a)**2)
    q0, q1 = -Q(3,5)*a**2, Q(41,49)*(a+1)**2
    zero(G.subs(u,0)-q0**2)
    zero(G.subs(u,1)-q1**2)
    der = sp.diff(G,u)
    eq = der.subs(u,0)/(2*q0)+der.subs(u,1)/(2*q1)-2*(q1-q0)
    zero(eq+Q(64,30135)*(8*a-7)*(176*a+301))
    A, d = 7+8*u, 49+176*u
    F = 128*u**2+48*u+49
    J = 30592*u**2+22736*u-7203
    zero(G.subs(a,Q(7,8))-(J/15680)**2)
    r = -256*P*A**2/d**2
    zero(1+r-(F/d)**2)
    zero(L+r-(J/(245*d))**2)
    return r, A*F*J/(4*d**3), (1912*u-637)/(4*d), Q(64,245)**2


def check_row(i):
    *_, h0, R, L, C, E, W = DATA[i]
    check_parameters(i)
    L0, a, b = common(h0)
    zero(L0-L)
    rows = (a,b,third(i,L))
    Z2 = P*x*(x+1)*(x+L)
    cols = []
    flux = []
    for j,(r,H,K,delta) in enumerate(rows):
        zero(P*r*(r+1)*(r+L)+delta*(P*H)**2)
        assert (delta>0) == (j==2)
        # Check regularity. H may vanish inside the interval.
        beta = fac(P*H*sp.diff(r,u)/(r*(r+1)))
        for w in (r,H,K,beta):
            assert sp.Poly(sp.cancel(w).as_numer_denom()[1],u).count_roots(0,1) == 0
        num = sp.Poly(sp.cancel(r).as_numer_denom()[0],u)
        assert num.count_roots(0,1) == sum(int(num.eval(e)==0) for e in (0,1))
        assert r.subs(u,Q(1,2)) < 0
        Cr = fac((sp.diff(P,u)*K+2*P*sp.diff(K,u)-beta)/2)
        Er = fac(-P*K*sp.diff(L,u)
                 +(P*H*sp.diff(L,u)+beta*L*(L-1))/(L+r))
        zero(Cr-1)
        assert sp.Poly(Er,u).degree() <= 2
        # Verify the full divergence identity independently of the derivation.
        U = P*(K+H/(x-r))
        V = x*(x+1)*beta/(x-r)
        zero(2*sp.diff(U,u)+2*sp.diff(V,x)
             -(U*sp.diff(Z2,u)+V*sp.diff(Z2,x))/Z2-2*Cr-Er/(x+L))
        cols.append([Cr]+[sp.expand(Er).coeff(u,k) for k in range(3)])
        pair = []
        for e in (0,1):
            if r.subs(u,e) != 0:
                pair.append(sp.S.Zero)
            else:
                speed = sp.cancel(-r/P).subs(u,e)
                assert speed > 0 and delta > 0
                val = sp.simplify(H.subs(u,e)/sp.sqrt(speed*L.subs(u,e)))
                zero(val**2*delta-1)
                pair.append(val)
        flux.append(pair)
    # Recover the multipliers from all four scalar equations.
    matrix = sp.Matrix(cols).T
    target = sp.Matrix([C]+[sp.expand(E).coeff(u,k) for k in range(3)])
    weights, params = matrix.gauss_jordan_solve(target)
    assert len(params) == 0 and tuple(weights)==WEIGHTS[i]
    assert matrix*weights == target
    assert flux[0] == flux[1] == [0,0]
    expect = [-24*sp.sqrt(5)/5, 0] if i==4 else [-Q(245,64),Q(245,64)]
    assert flux[2] == expect
    result = sp.simplify(R*sum(w*(g[1]-g[0]) for w,g in zip(weights,flux)))
    zero(sp.simplify(result-W))
    print(f"({i}) All three square and divergence identities verified.")
    print("    Multipliers:",tuple(weights),"Boundary values:",flux[2],"pi*S:",result)


def terms(b,c):
    prev,cur = 0,1
    n=0
    while True:
        yield cur
        val=(2*n+1)*b*cur-n*(b*b-4*c)*prev
        assert val%(n+1)==0
        prev,cur=cur,val//(n+1)
        n+=1


def numerical_check(i, N=1200):
    a,b,c,M,A,B,*_,W=DATA[i]
    seq1,seq2 = terms(a,1),terms(b,c)
    total=0
    for n in range(N):
        p,t=next(seq1),next(seq2)
        if n < 15:
            # Compare the square with the coefficients of the transformed kernel.
            assert t*t == sum(comb(n+j,2*j)*comb(2*j,j)**2*c**j*(b*b-4*c)**(n-j)
                              for j in range(n+1))
        total=total*M+(A*n+B)*p*t**2
    err=abs((Q(total,M**(N-1))-W/sp.pi).evalf(16,maxn=420,strict=True))
    assert err < Q(1,10**138)
    print(f"    Original {N}-term sum, absolute residual {err:.5e}")


if __name__=="__main__":
    check_kernel()
    check_common()
    for i in (4,5):
        check_row(i)
        numerical_check(i)
    print("All checks passed.")
