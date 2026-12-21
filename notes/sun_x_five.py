"""Five linear Type X series. Python 3 with sympy and mpmath.

The finite proof uses Q(sqrt(33))(t) and integer comparisons only.
The last check independently sums the displayed series with integer T_n.
"""
from math import comb, gcd
import sympy as sp
from sympy.polys.fields import field
import mpmath as mp

if not __debug__:
    raise RuntimeError("Run without -O so the certificate assertions are checked.")

root = sp.sqrt(33)
base = sp.QQ.algebraic_field(root)
F, t = field('t', base)
v = F.from_expr(root)


def q(n, d=1):
    return F.from_expr(sp.Rational(n, d))


def derivative(x):
    a, b = x.numer, x.denom
    return F.new(a.diff(0) * b - a * b.diff(0), b**2)


def scalar(x):
    assert x.numer.degree() <= 0 and x.denom.degree() == 0
    return base.to_sympy(x.numer.LC / x.denom.LC)


def positive(x):
    """Sign of a+b*sqrt(33), by rational comparisons."""
    y = scalar(x)
    b = y.coeff(root)
    a = y - b * root
    assert a.is_Rational and b.is_Rational
    if b == 0:
        return a > 0
    if b > 0:
        return a >= 0 or 33*b*b > a*a
    return a > 0 and a*a > 33*b*b


def rows():
    # b1, c1, b2, c2, M, A, B, W^2, rho
    return [
        (31, -57600, 112, -225, q(13444**2), 77, q(468),
         q(232**2 * 16805, 125**2), q(481, 3361)),
        (22, -11, 6, -3, -768*(11+2*v), 4, 15+v,
         (95+17*v)/4, 6-v),
        (37, 36, 19, 9, q(650**2), 77, q(720),
         q(395**2 * 195, 12**2), q(49, 169)),
        (442, 441, 110, 441, q(10336**2), 89, q(1176),
         q(200**2 * 1938, 9**2), q(121, 289)),
        (182306, 55**4, 31682, 55**4, q(40297776**2), -36858737,
         q(501787000), q(32750874**2 * 2518611, 55**2), q(217**2, 267**2)),
    ]


def vertical(i):
    if i == 1:
        k, lam, mu = q(7, 2), q(256), q(32)
        mult = [-q(468, 25), -q(856, 225), -q(16704, 625)]
    else:
        k, lam, mu = 6+v, 11-2*v, 12-2*v
        mult = [(23*v-135)/64, (59-11*v)/64]
    c = (k-1)**2*(k+1)/32
    D = k*k+c
    assert positive(k-1) and positive(c) and positive(k*k-1-c)
    scaled = (lam*(1-c), -lam**2*c, mu*k, -mu**2*c/4,
              4*D**2*lam*mu**2, (1+c)/D)

    def P(s):
        return (s-k)**2+c

    s0 = (t**2+2*k+c-1)/2
    J = (t-1)**2+c
    curves = [(k-((t-k)*(t-1)+c)/(k-1), J, 1-k, (k+1)/(k-1)**3)]
    if i == 1:
        G = (t+1)**2+c
        g, d = 16*t-11, 16*t+19
        curves.append((s0-5*G*g**2/(6*d**2),
                       g*G*(256*t**2+128*t+241)/d**3,
                       -3*(16*t+13)/d, q(5, 27)))

    w = (k-1)*(k+3)/4
    h = w*(k-1)/4
    d = (t-(k+1)/2)**2-(k-1)**2*(k+5)/32
    g = d+w*((3*k+1)/4-t)
    curves.append((s0+J*g**2/((k-1)*d**2),
                   J*g*((d+h)**2+2*h**2/(k+1))/d**3,
                   2*(k-1)*(g-2*h)/((k+1)*d),
                   -(k+1)**2/(2*(k-1)**3)))
    return P, P(t), s0, q(-1), D, scaled, curves, mult


def horizontal(i):
    if i == 3:
        u, a, b = q(25, 49), q(13, 7), q(25, 7)
        lam, mu = q(49), q(7)
        mult = [q(63, 10), q(-1), -q(5530, 9)]
    elif i == 4:
        u, a, b = q(100, 121), q(17, 11), q(38, 11)
        lam, mu = q(484), q(44)
        mult = [q(1045, 196), q(18920, 1323), -q(30800, 27)]
    else:
        u, a, b = q(44064, 217**2), q(267, 217), q(9433, 5208)
        lam, mu = q(4*217**2), q(4*5208)
        mult = [q(1117688695345152, 9150625), q(-35860492800),
                -q(3752464139424, 625)]
    D = a*b
    assert all(positive(z) for z in (u, 1-u, a-1, b-a))
    scaled = (lam*(1+u)/2, lam**2*(1-u)**2/16, mu*(a+b)/2,
              mu**2*(b-a)**2/16, 4*D**2*lam*mu**2, 1/a**2)

    def P(s):
        return (s-u)*(s-1)

    curves = []
    if i == 3:
        p, L = q(5, 7), q(1, 10)
        curves.append((u+L*(t-a)*(t-p), (t+1)*(t-p), 1/L, L**2*(1-L)))
        d = (1-u)/(2*(b-a))
        curves.append((2*d*t-d*d, t-d, 1/(4*d), 4*d*d))
    else:
        L = -4*(1-u)/(b-a)**2
        g = (a+b)/2
        curves.append((1+L*(t-g)**2, (t-g)*(t+L*g/(1-L)), 1/L, L**2*(1-L)))
        if i == 4:
            p, L = q(10, 11), q(1, 28)
            curves.insert(0, (u+L*(t-a)*(t-p), (t+1)*(t-p), 1/L, L**2*(1-L)))
        else:
            L, d, h = q(217, 72600), t+q(17883, 217), t-q(2631, 31)
            N = (t*t-u)*(t-a)
            assert not (N-(t-b)*(t+q(9, 31))**2-(1-u)*L*d**2)
            assert not (L*d**2-(t-a)-L*h**2)
            curves.append((u+N/(L*d**2), (t+q(9, 31))*(t*t-u)*h/d**3,
                           L/2-q(27, 55)/d, 1/L**2))

    L = 4*(1-u)/(a-1)**2
    curves.append((u+L*(t-(a+1)/2)**2, (t-1)*(t-(a+1)/2), 1/L, L**2*(1-L)))
    return P, (t-a)*(t-b), t*t, q(-1, 2), D, scaled, curves, mult

def check_divergence():
    """Verify the two-variable identity before specializing to any section."""
    s, t, r, u, eta, d, e, Q, Qp, K, Kp, T, rp = sp.symbols(
        's t r u eta d e Q Qp K Kp T rp')
    def P(x):
        return x**2+d*x+e

    H = 2*eta*(s-u)
    Tprime = T*((2*r+d)*rp/P(r)+(t+eta*rp)/(eta*(r-u))-Qp/Q)/2
    beta = Q*T*rp/P(r)
    U = P(s)*beta/(s-r)
    V = Q*(K+T/(s-r))
    Us = sp.diff(U, s) - U*(sp.diff(P(s), s)/(2*P(s))+eta/H)
    Vt = (Qp*(K+T/(s-r))+Q*(Kp+Tprime/(s-r)+T*rp/(s-r)**2)
          - V*(Qp/(2*Q)+t/H))
    C = Q*Kp+Qp*K/2-beta/2
    E = -t*Q*K+(t*Q*T+eta*beta*P(u))/(r-u)
    assert not sp.expand(sp.together(Us+Vt-C-E/H).as_numer_denom()[0])
    print("General divergence identity checked.")


def vertical_search():
    """Construct the two less immediate vertical squares using quadratic norms."""
    k, t, z = sp.symbols('k t z')
    c = (k-1)**2*(k+1)/32
    w = (k-1)*(k+3)/4
    h = w*(k-1)/4
    d = (t-(k+1)/2)**2-(k-1)**2*(k+5)/32
    g = d+w*((3*k+1)/4-t)
    r = d+h
    s = -2*w/(k+1)
    X, Y = (t-k)*(t-1)+c, k-1
    U = X*(r*r-c*s*s)-2*c*Y*r*s
    V = Y*(r*r-c*s*s)+2*X*r*s
    assert not sp.cancel(V+2*(k-1)*d**2/(k+1))
    assert not sp.cancel((t*t+c-1)*V+2*U-4*((t-1)**2+c)*g**2/(k+1))
    k0, c0 = 1/z-2*z, (1-z*z)**2
    r, s = t+z, -1
    X, Y = (t-k0)*(t+1)-c0, 2*t+1-k0
    U = X*(r*r-c0*s*s)-2*c0*Y*r*s
    V = Y*(r*r-c0*s*s)+2*X*r*s
    d, g = t-z*z+z+1, t+z*z+z-1
    assert not sp.cancel(V-(1-z)*d**2/z)
    assert not sp.cancel((t*t+c0-1)*V+2*U-(1+z)*((t+1)**2+c0)*g**2/z)
    assert not sp.cancel(c.subs(k, k0)-c0+(z-1)*(z+1)**2*(4*z-1)
                         *(8*z**3-4*z**2-2*z-1)/(32*z**3))


def search_checks():
    """Recover the parameters chosen in the note by exact elimination."""
    a, x, z, k, y = sp.symbols('a x z k y')
    # Two vertical sections have dependent constant/linear E parts at k=6+sqrt(33).
    c = (k-1)**2*(k+1)/32
    e1 = (k-1)**2*(1+c+2*k*y-3*y**2)/2
    e2 = -(k-1)**2*(k**4-4*k**3+2*k**2+36*k-99
                     +32*(k*k+6*k-3)*y+32*(k-3)*y**2)/(64*(k+1))
    det = (e1*e2.diff(y)-e2*e1.diff(y)).subs(y, 0)
    assert not sp.cancel(det-(k-1)**4*(k+3)*(k**2-12*k+3)*(k**2-4*k+11)/(128*(k+1)))
    assert not sp.expand((k**2-12*k+3).subs(k, 6+root))
    assert not (c.subs(k, sp.Rational(7, 2)) - sp.Rational(225, 256))

    # The simple horizontal sections meet at z=-1/5 and z=-1/2.
    p = (1-3*z)/(z*z-z+2)
    aa = (4-z*z-z)/(z*z-z+2)
    bb = (7-5*z)/(z*z-z+2)
    L = 4*(1-p*p)/(aa-1)**2
    assert not sp.cancel(bb-aa-1-p)
    assert not sp.cancel(bb-(L*aa+1)/(L-1))
    d = (1-p*p)/(2*(bb-aa))
    assert not (2*aa*d-d*d-p*p).subs(z, -sp.Rational(1, 5))
    assert not ((1-p*p)*((aa+bb)**2-4)-(bb-aa)**2).subs(z, -sp.Rational(1, 2))

    # Last row. The two discriminants must vanish simultaneously.
    u = (9-a*a)/8
    b = (a*a+3*a-2)/(3-a)
    W = sp.cancel(((y*y-u)*(y-a)-(y-b)*(y+x)**2)/(1-u))
    disc = [sp.cancel(sp.discriminant(g, y)).as_numer_denom()[0]
            for g in (W, W-(y-a))]
    res = sp.resultant(*disc, x)
    fac = (a-3)**4*(a*a-1)**8*(7*a+43)*(217*a-267)*(1449*a*a+714*a+1201)
    assert sp.cancel(res/fac).is_Rational and res != 0
    common = sp.gcd(*(g.subs(a, sp.Rational(267, 217)) for g in disc))
    assert sp.Poly(common, x).monic().as_expr() == x-sp.Rational(9, 31)
    print("Search parameters and resultant checked.")


def check_curves(i, row):
    P, Q, s0, eta, D, scaled, curves, mult = vertical(i) if i <= 2 else horizontal(i)
    b1, c1, b2, c2, M, A, B, W2, rho = row
    for left, right in zip(scaled, (b1, c1, b2, c2, M, rho)):
        assert not (left-right), (i, scalar(left), right)
    assert len(mult) == len(curves)
    total_c, total_e = q(0), q(0)
    for j, (coef, (r, tau, K, delta)) in enumerate(zip(mult, curves)):
        assert positive(-delta if j == len(curves)-1 else delta)
        assert not (P(r)*2*eta*(r-s0) - delta*Q*tau**2), (i, j, "square")
        beta = Q*tau*derivative(r)/P(r)
        C = Q*derivative(K)+derivative(Q)*K/2-beta/2
        E = -t*Q*K+(t*Q*tau+eta*beta*P(s0))/(r-s0)
        scalar(C)
        assert E.denom.degree() == 0 and E.numer.degree() <= 2
        total_c += coef*C
        total_e += coef*E
    assert not (total_c-A+B/2), (i, scalar(total_c))
    assert not (total_e-B*t**2/2), i
    step = 4 if i <= 2 else 2
    assert not (W2*(-delta)*4-step**2*D*mult[-1]**2)
    print(f"({i}) {len(curves)} squares and the linear weight verified; pi*S/W in (1/{step})Z.")


def tri(n, b, c):
    return sum(comb(n, 2*j)*comb(2*j, j)*b**(n-2*j)*c**j
               for j in range(n//2+1))


def bound(row):
    b1, c1, b2, c2, M, A, B, W2, rho = row
    assert all(positive(z) for z in (rho, 1-rho, B, W2))
    N = 20
    total = sum((A+n*B)*comb(2*n, n)*tri(n, b1, c1)*tri(2*n, b2, c2)/M**n
                for n in range(N))
    tail = rho**N*((abs(A)+N*B)/(1-rho)+B*rho/(1-rho)**2)
    assert positive(total)
    assert positive(1000**2*total**2 - 318**2*W2)
    assert positive(319**2*W2 - 1000**2*total**2)
    assert positive(W2 - 100**2*tail**2)


def direct(row, N=720):
    b1, c1, b2, c2, M, A, B, W2, _ = row
    def terms(b, c):
        x, y = 0, 1
        n = 0
        while True:
            yield y
            num = (2*n+1)*b*y-n*(b*b-4*c)*x
            assert num % (n+1) == 0
            x, y = y, num//(n+1)
            n += 1

    mp.mp.dps = 150
    M, B, W2 = [mp.mpf(str(scalar(z).evalf(150))) for z in (M, B, W2)]
    f, g = terms(b1, c1), terms(b2, c2)
    vals = []
    for n in range(N):
        vals.append((A+n*B)*(comb(2*n, n)*next(f)*next(g))/M**n)
        next(g)
    err = abs(mp.pi*mp.fsum(vals)/mp.sqrt(W2)-1)
    assert err < mp.mpf('1e-118')
    print(f"    Exact 20-term enclosure passed. Relative error at {N} terms < 1e-118.")


if __name__ == "__main__":
    check_divergence()
    vertical_search()
    search_checks()
    assert gcd(36858737, 501787000) == 1
    assert len({scalar(row[-1]) for row in rows()}) == 5
    for i, row in enumerate(rows(), 1):
        check_curves(i, row)
        bound(row)
        direct(row)
    print("All five identities passed.")
