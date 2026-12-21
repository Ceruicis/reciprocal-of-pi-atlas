"""Reconstruct the 12 Franel identities from (m,c,M) only.

Python 3.10+, SymPy and python-flint (tested with 1.14, 0.9). To reproduce
the whole search: python sun_franel_search.py
For the first worked example: python sun_franel_search.py 3
Optional --check compares the final answers with sun_franel_verify.py.
The finite search is heuristic. Every returned solution is checked over Q.
"""
import argparse
from fractions import Fraction as Rat
from itertools import product
from math import gcd, isqrt, lcm

import sympy as S
from flint.utils.flint_exceptions import DomainError
from flint import fmpz_poly as ZPoly, nmod_poly as Mod
from sympy.polys.fields import field

PARAMS = [
    (4, -2, -48), (8, -2, -288), (8, 1, 480), (47, 1, 441),
    (194, 1, -2352), (482, 1, 11616), (898, 1, 11200),
    (1454, 1, -13552), (2114, 1, 101568), (2302, 1, -105984),
    (4354, 1, -61952), (16898, 1, 475904),
]
u = S.Symbol("u")
V, U = field("u", S.QQ)


def reconstruct(v, modulus):
    """Rational reconstruction, with numerator and denominator below sqrt(m/2)."""
    a, b, r, s = modulus, v, 0, 1
    bound = isqrt(modulus//2)
    while b > bound:
        k = a // b
        a, b, r, s = b, a-k*b, s, r-k*s
    if not s or abs(s) > bound:
        return None
    t = Rat(b, s)
    if not (v*t.denominator-t.numerator) % modulus:
        return t
    return None


def left_inverse(J, p):
    """Left inverse over F_p. Discard singular reductions."""
    m, n = len(J), len(J[0])
    rows = [w + [int(i == k) for k in range(m)] for i, w in enumerate(J)]
    for i in range(n):
        h = next((k for k in range(i, m) if rows[k][i] % p), None)
        if h is None:
            return None
        rows[i], rows[h] = rows[h], rows[i]
        inv = pow(rows[i][i], -1, p)
        rows[i] = [a*inv % p for a in rows[i]]
        for j in range(m):
            if j != i and rows[j][i]:
                rows[j] = [(a-rows[j][i]*b) % p for a,b in zip(rows[j],rows[i])]
    return [r[n:] for r in rows[:n]]


def coeffs(expr):
    return [Rat(c) for c in reversed(S.Poly(expr, u).all_coeffs())]


def lift_solution(factors, n, d, k, alpha, beta, p):
    """Solve N^2+2h NE+L E^2=beta*C*k^2 with N=alpha*A*n^2, E=B*d^2.
    All three polynomials n,d,k are monic. Lists start with the constant term.
    """
    r, s, t = len(n)-1, len(d)-1, len(k)-1
    seed = n[:-1]+[alpha]+d[:-1]+k[:-1]+[beta]
    polys = [coeffs(y) for y in (*factors, 2-u-u**2/4, 1-u)]
    scale = lcm(*(c.denominator for y in polys for c in y))
    A,B,C,H,L = [ZPoly([int(c*scale) for c in y]) for y in polys]
    a, b = A.degree()+2*r, B.degree()+2*s
    deg = max(2*a, a+b+2, 2*b+1, C.degree()+2*t)

    def system(v):
        N = v[r]*A*ZPoly(v[:r]+[1])**2
        E = B*ZPoly(v[r+1:r+s+1]+[1])**2
        rhs = v[-1]*C*ZPoly(v[r+s+1:-1]+[1])**2
        z = scale*N*N + H*N*E + L*E*E - scale**2*rhs
        return [int(z[i]) for i in range(deg+1)]

    y0 = system(seed)
    assert all(y % p == 0 for y in y0)
    jac = []
    for j in range(len(seed)):
        v = seed[:]
        v[j] += p
        jac.append([(b-a)//p % p for a,b in zip(y0,system(v))])
    J = [list(row) for row in zip(*jac)]
    G = left_inverse(J,p)
    if not G:
        return None
    power, vals = p, seed
    for i in range(32):
        res = [(h//power) % p for h in system(vals)]
        step = [-sum(a*b for a,b in zip(row,res)) % p for row in G]
        if any((sum(a*b for a,b in zip(row,step))+h) % p for row,h in zip(J,res)):
            return None
        vals = [a+power*b for a,b in zip(vals,step)]
        power *= p
        if i % 4 != 3:
            continue
        v = [reconstruct(z,power) for z in vals]
        if None in v:
            continue

        def poly(data):
            return sum(S.Rational(c)*u**j for j,c in enumerate(data+[1]))
        A0,B0,C0 = factors
        N = S.Rational(v[r])*A0*poly(v[:r])**2
        E = B0*poly(v[r+1:r+s+1])**2
        rhs = S.Rational(v[-1])*C0*poly(v[r+s+1:-1])**2
        if S.expand(N**2 + (2-u-u**2/4)*N*E + (1-u)*E**2 - rhs) == 0:
            return S.factor(N/E), S.Rational(v[r])*S.Rational(v[-1])
    return None

def reduce_poly(h, p):
    return Mod([x.numerator*pow(x.denominator,-1,p) % p for x in coeffs(h)],p)


def factors_for(D):
    """Split the two endpoint factors between N,E and the residual square."""
    roots = S.roots(D,u)
    if all(t.is_Rational for t in roots):
        pieces = [u-t for t in roots]
    else:
        pieces = [D]
    for assign in product(range(3), repeat=len(pieces)):
        # A rational root t of C needs s(t) a root of Q(x,t).
        if len(pieces) == 2 and any(j == 2 and not S.sqrt(t*(t+8)).is_Rational
                                    for t,j in zip(roots,assign)):
            continue
        yield tuple(S.prod(z for z,j in zip(pieces,assign) if j == i)
                    for i in range(3))


def shapes(D):
    # n and d of degree at most 1, and an extra quartic denominator
    # when one endpoint belongs to the residual factor C.
    for fac in factors_for(D):
        a,b,c = (int(S.degree(z,u)) for z in fac)
        sizes = [(0,0), (1,0), (0,1), (1,1)]
        if (a,b,c) == (1,0,1):
            sizes.append((1,2))
        for r,s in sizes:
            m,n = a+2*r, b+2*s
            if (m-n) % 2 == 0 and m < n:
                continue
            if (m-n) % 2 == 1 and m > n+2:
                continue
            yield max(m,n),r+s,r,s,fac


def small_curves(D, p):
    """Modular sieve, then p-adic lifting and exact reconstruction."""
    def monics(n):
        for c in product(range(p),repeat=n):
            x = list(c)+[1]
            yield Mod(x,p)**2, x
    table = [list(monics(i)) for i in range(3)]
    H, L = reduce_poly(2-u-u**2/4,p), reduce_poly(1-u,p)
    for _,_,r,s,fac in sorted(shapes(D), key=lambda v:v[:4]):
        A,B,C = (reduce_poly(x,p) for x in fac)
        x0 = None
        if C.degree() == 1:
            x0 = -int(C[0]) % p
            at = [x for x in range(p) if not (x*x+int(H(x0))*x+int(L(x0))) % p]
        for nn, n in table[r]:
            N0 = A*nn
            if x0 is not None and not N0(x0):
                continue
            for dd, d in table[s]:
                E = B*dd
                if not N0.gcd(E).is_one():
                    continue
                if x0 is None:
                    scales = range(1,p)
                else:
                    b0 = int(E(x0))*pow(int(N0(x0)),-1,p) % p
                    scales = [x*b0 % p for x in at if x*b0 % p]
                h, l = H*E, L*E*E
                for alpha in scales:
                    N = N0*alpha
                    rem, bad = divmod((N+h)*N+l,C)
                    if bad or not rem or rem.degree() % 2:
                        continue
                    b = rem.leading_coefficient()
                    try:
                        k = (rem/b).sqrt()
                    except (ValueError, ArithmeticError, DomainError):
                        continue
                    k = k/k.leading_coefficient()
                    root = lift_solution(fac,n,d,list(map(int,k.coeffs())),alpha,int(b),p)
                    if root:
                        yield root


def mobius(D, d):
    """Monic equation of the transformed endpoints, for an involution."""
    v = {1:u, 3:(u+8)/(u-1), 6:8*(1-u)/(u+8)}[d]
    return S.Poly(S.cancel(D.subs(u,v)).as_numer_denom()[0],u).monic().as_expr()


def find(D):
    # These three models have the same set of four cusps. All endpoints
    # inside the real unit interval, or conjugate, give a sign reversal
    # for lift3 and lift6, as follows from the square identities (17).
    for p in S.primerange(5,44):
        try:
            C = reduce_poly(D,p)
        except ValueError:
            continue
        if any(not C(x) for x in [0,1,-8]) or not C.gcd(C.derivative()).is_one():
            continue
        found = {}
        for mode in (1,3,6):
            for s,delta in small_curves(mobius(D,mode),p):
                sign = int(S.sign(delta))*(1 if mode == 1 else -1)
                if sign not in found:
                    found[sign] = (mode,s)
                if len(found) == 2:
                    return found[1],found[-1]
    raise ValueError("No pair found within these search bounds")

def pull(pair):
    """Lift the seed using (13)."""
    mode, s = pair
    if mode == 6:
        v = -8/u
        w = s.subs(u,v)
        s = S.factor(u**2*(w**2+(2-v-v**2/4)*w+1-v)/(16*w))
    if mode in (3,6):
        v = (u+8)/(u-1)
        w = s.subs(u,v)
        s = S.factor(-(1-u)**2*w*(w+1-v)**2/(27*(w+1)**2))
    return V.from_expr(s)


def column(D, r):
    """Derive a primitive p and its constant from D^3*r*Q(r)*Psi^2."""
    h, L = 1-U/2-U**2/8, 1-U
    a, b = h.diff(U), L.diff(U)
    q = r*r+2*h*r+L
    w = r.diff(U)/r
    e = q.diff(U)/q-2*w
    j = (L*e-h*((r+2*h)*e+2*h*w-2*a))/(2*L*a-h*b)
    g = (a*j-e/2)/h
    f = r*q
    psi = j.diff(U)+(j*f.diff(U)/f-g)/2
    square = D**3*f*psi**2
    assert square.denom.degree() == 0
    c, factors = square.numer.factor_list()
    delta, p = c/square.denom(0), V(1)
    for factor, power in factors:
        assert power % 2 == 0
        p *= V(factor)**(power//2)
    assert p.numer.degree() <= 2
    K = p/(D*psi)
    assert D*f == delta*K**2
    return p, S.Rational(delta), K


def term(z, e, side):
    def first(poly):
        w = poly.compose(U.numer,e+side*U.numer)
        j = min(t for t, in w)
        return j, w[(j,)]
    i,x = first(z.numer)
    j,y = first(z.denom)
    return i-j, x/y


def crossings(m,c,M, r, K):
    # Count signed intersections using the two contours of the proof.
    count = 0
    if c > 0:
        a,b = sorted((S.QQ(8*(m-2),M), S.QQ(8*(m+2),M)))
        for e, side in ((a,-1),(b,1)):
            n, w = term(r, e, side)
            if n:
                assert abs(n) == 1 and w > 0
                count += 1 if term(K*r.diff(U), e, side)[1] < 0 else -1
            else:
                assert w < 0
    else:
        for e in (S.QQ(-9,10),S.QQ(9,10)):
            assert term(r,e,1)[1] > 0
            count += 1 if term(K*r.diff(U), e, 1)[1] < 0 else -1
    return count


def recover(i, check=False):
    m,c,M = PARAMS[i-1]
    D0 = S.expand((u-S.Rational(8*m,M))**2-S.Rational(256*c,M**2))
    D = V.from_expr(D0)
    plus, minus = find(D0)
    rp, rm = pull(plus), pull(minus)
    p, delta, K = column(D,rp)
    t, delta2, _ = column(D,rm)
    assert delta > 0 > delta2
    basis = [U*D.diff(U)/2-D, D, -p, -t]
    matrix = S.Matrix([[S.expand(y.as_expr()).coeff(u,j) for y in basis]
                       for j in range(3)])
    kernel = matrix.nullspace()
    assert len(kernel) == 1
    A, B, x, y = kernel[0]
    scale = S.sign(A)*S.ilcm(A.q,B.q)
    scale = scale/gcd(int(A*scale),int(B*scale))
    A, B, x, y = (h*scale for h in (A,B,x,y))
    pplus = V.from_expr(x)*p
    Kplus = V.from_expr(x)*K
    count = crossings(m,c,M,rp,Kplus)
    W = S.simplify(count*S.Abs(x)/S.sqrt(delta))
    print(f"(6.{i})  m={m}, c={c}, M={M}  ->  ({A}*n {int(B):+d}), W={W}")
    print(f"  r+ = T{plus[0]}[{plus[1]}], r- = T{minus[0]}[{minus[1]}]")
    print(f"  p+ = {S.factor(pplus.as_expr())}; crossings = {count}",flush=True)
    if check:
        # This is the only point at which the tables in the proof are read.
        import sun_franel_verify as ref
        assert (m,c,M,A,B,W**2) == ref.DATA[i-1]
        assert rp == ref.POS[i-1](ref.u) and rm == ref.NEG[i-1]
        assert pplus == ref.CERT[i-1][0] and -delta2/y**2 == ref.CERT[i-1][1]
        assert delta/x**2 == count**2/W**2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O: this script uses assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", nargs="*", type=int, help="row numbers (1 to 12)")
    parser.add_argument("--check", action="store_true", help="compare with the verification file")
    args = parser.parse_args()
    for i in args.rows or range(1,13):
        if not 1 <= i <= 12:
            parser.error("row number must be between 1 and 12")
        recover(i,args.check)
