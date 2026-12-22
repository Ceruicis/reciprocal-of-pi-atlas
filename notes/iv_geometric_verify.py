"""Exact square-completion certificates for the eighteen IVG series.

Run: python notes/iv_geometric_verify.py     (requires sympy and python-flint, assertions on).
Adapted from the two-map verification in sun_pairing_I_V_check_zh.md.
No external input files are needed.
"""
import math
from fractions import Fraction
from flint import fmpq_poly as FP, fmpq, arb, ctx
import sympy as sp
from sympy import sqrt, Rational as Q

ctx.prec = 768
# b, c, M, A, B, C, N_plus, N_minus, d.  The weight is A + B*n.
rows = [
    (8142, -59, -74486140640000, 2587, 54060, Q(24380,3), 3, 59, 1),
    (270, -3, -1772053248, 2239, 33852, 1260*sqrt(31), 3, 31, 1),
    (90, -3, -21934848, 253, 2964, 780, 3, 19, 1),
    (66, -11, -1760000, 7, 60, 20, 3, 11, 1),
    (18, -3, -37632, 13, 84, 12*sqrt(7), 3, 7, 1),
    (266266, -11, -6108553440000, 22403, 151340, 10260*sqrt(23), 11, 23, 1),
    (15, -5, -12005, 4, 21, Q(14,3)*sqrt(3), 3, 5, 1),
    (18, 6, 15000, 2, 15, 15, 3, 1, 1),
]

# IV number, b, c, M, A, B, C, N_plus, N_minus, d.
# These are inputs to the transformation, not entries in the new list.
sources = [
    (6, 198, 1, 39200**2, 899, 14280, 1155*sqrt(6), 3, 34, 2),
    (12, 102, 1, 10400**2, 14, 195, 85*sqrt(39)/12, 3, 26, 2),
    (17, 5778, 1, 439280**2, 3967, 57720, 2890*sqrt(19), 5, 38, 2),
    (13, 1298, 1, 46800**2, 263, 3230, 675*sqrt(26)/4, 5, 26, 2),
    (8, 30, 1, 896**2, 2, 21, 5*sqrt(7)/2, 3, 14, 2),
    (7, 18, 1, 320**2, 13, 120, 12*sqrt(15), 3, 10, 2),
    (4, 10, 1, 96**2, 1, 8, 10*sqrt(2)/3, 3, 6, 2),
    (10, 322, 1, 48**4, 5, 56, 72*sqrt(7)/5, 7, 10, 2),
    (5, 38, 1, 240**2, 1, 10, 15*sqrt(6)/4, 5, 6, 2),
    (9, 110, 1, 24**4, 3, 56, 30*sqrt(7), 7, 6, 2),
]


def transform(row):
    """Invert X in the two-period product and normalize the n coefficient."""
    b, c, M, A, B, C = row[:6]
    assert c == 1 and b > 2 and M > 16*(b+2)**2
    delta = b*b - 4*c
    k = math.prod(int(p) for p, e in sp.factorint(delta).items() if e % 2)
    b1 = math.isqrt(k*delta)
    assert b1*b1 == k*delta
    c1 = -k*c
    h = Q(16*delta, M)
    J = sqrt((1+h)**2 - Q(64*b*b, M))
    H = (1+h+J)/2
    M1 = sp.expand(k*M*H**2)
    ratio = sp.expand(Q(1, 4) + Q(4*A-B, 4*B)*J/(1-h))
    B1 = math.lcm(*(int(t.as_coeff_Mul()[0].q) for t in sp.Add.make_args(ratio)))
    A1 = sp.expand(B1*ratio)
    scale = Q(B1, B)*J/(1-h)
    C1 = sp.expand(sp.sqrtdenest(sqrt(sp.expand(C**2 * H * scale**2))))
    assert C1.is_positive and sp.expand(C1**2 - C**2*H*scale**2)==0
    assert sp.simplify(A1 - scale*(A-B*(H-1)/(2*J)))==0
    assert sp.expand(M1*(1+h-J) - 16*(b1*b1-4*c1)*(1+h+J))==0
    return b1, c1, M1, A1, B1, C1



def g(t):
    return t * (1-t)


def points(row, numeric):
    """Use the same real branch in exact and interval arithmetic."""
    b, c, M, A, B = row[:5]
    z = (arb(16) if numeric else sp.Integer(16)) / M
    h = z*(b*b-4*c)
    root = (lambda x: x.sqrt()) if numeric else sqrt
    J = root((1+h)**2 - 4*b*b*z)
    V = root((1+h+J)/2)
    if M > 0:
        base = [V, root(h), root((1+h-J)/2)]
    else:
        base = [V, -root(h*(1+h-J)/2)]
    if not numeric:
        E = sp.QQ.algebraic_field(*[x for x in base if not x.is_Rational])
        h = E.from_sympy(h)
        base = list(map(E.from_sympy, base))
    V = base[0]
    J = 2*V**2-1-h
    r2 = V**2-J
    one = V**0
    dv, dr = (h-r2)/(2*J), (V**2-h)/(2*J)
    if M > 0:
        U, R = base[1:]
        X, Y = (V+U)/(1+R), (V-U)/(1+R)
        dx = (V*dv+U/2)/(V+U) - R*dr/(1+R)
        dy = (V*dv-U/2)/(V-U) - R*dr/(1+R)
        y = 1-Y**2
        by = -2*B*dy/y
        if c > 0:
            x, W2 = 1-X**2, one/(1+R)**2
            bx, a = -2*B*dx/x, A-B*R*dr/(1+R)
        else:
            x, W2 = 1-one/X**2, one/(V+U)**2
            bx, a = 2*B*dx/x, A-B*(V*dv+U/2)/(V+U)
    else:
        def pull(w):
            t = (1-(V+w)/(1-r2))/2
            dt = -(V*dv+w*(one/2+dr)+(V+w)*2*r2*dr/(1-r2))/(2*(1-r2))
            return t, B*dt/g(t)
        x, bx = pull(-base[1])
        y, by = pull(base[1])
        W2, a = one/(1-r2), A+B*r2*dr/(1-r2)
    values = x, y, W2, a, bx, by
    if numeric:
        assert J > 0 and V > 0 and 0 < x < 1 and 0 < y < 1 and W2 > 0
        return values
    return E, *values


def curve(t):
    w = 1-2*t
    return -(t*t-t+1)/3, -(2-t)*(1+t)*w/27, -w/6


def fp(v):
    return FP([fmpq(str(q)) for q in reversed(v)])


def mapdata(x, y, ell, h):
    # Field elements are rational polynomials reduced modulo m.
    xx, yy, l, j, m = map(fp, (x.rep, y.rep, ell.rep, h.rep, x.mod))
    U, V, p = curve(xx)
    A, B, t = curve(yy)
    return [v % m for v in (A, B, U, V, l, -2*(l*p-t-j))] + [m]


def get_h(E, D, x, y, u):
    """Recover the first h from the expansion of f at infinity."""
    A, B, U, V, l, s0, m = mapdata(x, y, u, x*0)
    r = l*D
    c = [FP(), (A-r**2*U % m)/5, (B-r**3*V % m)/7]
    for j in range(3, 2*D):
        z = 6*sum((c[k]*c[j-1-k] for k in range(1, j-1)), FP())
        z -= 2*(j-2)*(2*j-3)*A*c[j-2] + 4*(j-3)*(j-2)*B*c[j-3]
        c.append(z % m / (2*(j-2)*(2*j+3)))
    mat = [[c[n-j] for j in range(1, D)] + [-c[n]] for n in range(D, 2*D-1)]
    for j in range(D-1):
        i = next((i for i in range(j, D-1) if mat[i][j]), None)
        if i is None:
            return None
        mat[i], mat[j] = mat[j], mat[i]
        a, b, _ = mat[j][j].xgcd(m)
        assert a == 1
        mat[j] = [v*b % m for v in mat[j]]
        for i in range(D-1):
            if i != j:
                f = mat[i][j]
                mat[i] = [(t-f*v) % m for t, v in zip(mat[i], mat[j])]
    S = -mat[0][-1]
    h = (S/D-s0) % m / 2
    return E([Q(int(h[j].p), int(h[j].q)) for j in range(h.degree(), -1, -1)])


def certify_map(D, pkg):
    """Construct P,T and verify both identities by clearing denominators."""
    A, B, U, V, l, s, m = pkg
    r, S = l*D, s*D
    G, H = r**2*U % m, r**3*V % m
    one = FP([1])
    c = [FP(), (A-G)/5, (B-H)/7]
    t = [one*(D-1), S]
    e = [one, -S]
    for j in range(2, D+1):
        if j >= 3:
            u = sum((c[k]*c[j-1-k] for k in range(1, j-1)), FP())
            z = 6*u - 2*(j-2)*(2*j-3)*A*c[j-2] - 4*(j-3)*(j-2)*B*c[j-3]
            c.append(z % m / (2*(j-2)*(2*j+3)))
        z = c[j-1]+(3-2*j)*A*t[j-2]
        if j >= 3:
            z -= 2*(j-2)*B*t[j-3]
        t.append(z % m / (2*j-1))
        e.append(-sum((t[k]*e[j-k] for k in range(1, j+1)), FP()) % m / j)
    if e[D]:
        return False

    def mul(p, q):
        out = [FP() for i in range(len(p)+len(q)-1)]
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i+j] += a*b
        return [a % m for a in out]

    def diff(p):
        return [p[i]*i for i in range(1, len(p))] or [FP()]

    def add(*polys):
        out = [FP() for i in range(max(map(len, polys)))]
        for p in polys:
            for i, a in enumerate(p):
                out[i] += a
        return out

    def times(p, k):
        return [a*k % m for a in p]

    # X-polynomials below have their coefficients in ascending order.
    T = e[D-1::-1]
    P = mul(e, [one]+c)[:D+1][::-1]
    assert len(T)==D and len(P)==D+1 and T[-1]==P[-1]==one
    C = [B, A, FP(), one]
    Tp = diff(T)
    W = add(mul(diff(P), T), times(mul(P, Tp), -1))
    T2 = mul(T, T)
    R = add(mul(mul(P, P), P), mul(T2, add(times(P, G), times(T, H))))
    if any(add(mul(C, mul(W, W)), times(mul(T, R), -1))):
        return False
    L = add(mul(diff(Tp), T), times(mul(Tp, Tp), -1))
    residual = add(times(mul(C, L), 2), mul(diff(C), mul(T, Tp)),
                   mul([S, -one*D], T2), mul(P, T))
    return not any(residual)


def exact(row):
    E, x, y, W2, a, bx, by = points(row, False)
    C, plus, minus, d = row[5:]
    C2 = E.from_sympy(sp.expand(C**2))
    Z = E.poly_ring('z').gens[0]
    eq = W2*d*d*(bx+Z*by)**2 - Z*(4*minus*C2)
    for P, _ in eq.factor_list()[1]:
        if P.degree()!=1 or (0,) not in P:
            continue
        u = -P[0,]/P[1,]
        if not u or not (bx+by*u):
            continue
        assert W2*d*d*(bx+u*by)**2 == 4*minus*C2*u
        hp = get_h(E, plus, x, y, u)
        if hp is None or not certify_map(plus, mapdata(x, y, u, hp)):
            continue
        hm = hp + 2*u*(a-by*hp)/(bx+by*u)
        assert (by-bx/u)*hp+(by+bx/u)*hm == 2*a
        if certify_map(minus, mapdata(x, y, -u, hm)):
            return
    raise ArithmeticError('Missing square certificate')


def as_arb(a):
    t = sp.sympify(a)
    if t.is_Rational:
        return arb(int(t.p))/int(t.q)
    if t.is_Add:
        return sum(map(as_arb, t.args), arb(0))
    if t.is_Mul:
        return math.prod(map(as_arb, t.args), start=arb(1))
    assert t.is_Pow and t.exp == Q(1, 2)
    return as_arb(t.base).sqrt()


def periodic_value(row):
    """Enclose pi*S/C using the real period product at the evaluation point."""
    x, y, W2, a, bx, by = points(row, True)

    def pair(t):
        f = t.hypgeom_2f1(arb(1)/2, arb(1)/2, 1)
        df = t.hypgeom_2f1(arb(3)/2, arb(3)/2, 2)/4
        return f, g(t)*df

    X, J = pair(x)
    Y, K = pair(y)
    return arb.pi()*W2.sqrt()*(a*X*Y+bx*J*Y+by*X*K)/as_arb(row[5]**2).sqrt()


def sum_check(row):
    """Independent direct sum with a geometric majorant for the open disk."""
    b, c, M, A, B, C = row[:6]
    R = (b+2*arb(c).sqrt())**2 if c > 0 else arb(b*b-4*c)
    M, A, B, C = map(as_arb, (M, A, B, C))
    assert A > 0 and B > 0 and C > 0
    rho = 16*R/abs(M)
    assert 0 < rho < 1
    Tprev, T = 0, 1
    w, total = arb(1), arb(0)
    scale = arb.pi()/C
    for n in range(5000):
        total += (A+B*n)*T*w
        k = n+1
        tail = rho**k*((A+B*k)/(1-rho)+B*rho/(1-rho)**2)
        if tail*scale < arb('1e-105'):
            assert abs(total*scale-1)+tail*scale < arb('1e-100')
            return f'{k} terms'
        w *= arb((4*n+2)**2)/(k*k*M)
        for j in (2*n, 2*n+1):
            val = (2*j+1)*b*T - j*(b*b-4*c)*Tprev
            assert val % (j+1) == 0
            Tprev, T = T, val//(j+1)
    raise ArithmeticError('Tail bound')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    assert len(rows) == 8 and len(sources) == 10
    kernels = set()
    for i, src in enumerate(rows + [s[1:] for s in sources], 1):
        exact(src)
        z = periodic_value(src)
        assert abs(z-1) < arb('1e-100') and 2*src[-1]*abs(z-1) < 1
        row = transform(src) if i > len(rows) else src[:6]
        b, c = row[:2]
        kernels.add(Fraction(b*b, c))
        result = sum_check(row)
        print(f'IVG{i:02}  maps {src[6]},{src[7]}  period OK  {result}', flush=True)
    assert len(kernels) == 18
