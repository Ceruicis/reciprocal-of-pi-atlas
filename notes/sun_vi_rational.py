"""Generate cubic weights for five rational families of trinomial series.

Python >= 3.10, SymPy, mpmath. Run without -O.
  python sun_vi_rational.py                 # prove the five identities, check examples
  python sun_vi_rational.py W 97/216        # specialize at one rational parameter
  python sun_vi_rational.py --weights       # print the rational functions
  python sun_vi_rational.py N 1 --certificate
"""
import argparse
from functools import lru_cache
from math import gcd, lcm
import sympy as S
from sympy import QQ, Rational
from sympy.polys.fields import field
import mpmath as mp

# All coefficient comparisons are in Q(v)[u,t]. A list stores coefficients of t.
K, v = field("v", QQ)
F, x = field("u", K)  # temporary rational functions of u for the square sections
U = F.ring
u = U.gens[0]
one, zero = U.one, U.zero
P = u*(1-u)
half = QQ(1, 2)
V = v.numer.ring.symbols[0]
families = "NMTKW"


def spec(f, z):
    if f == "N":
        return (1+z-z**2)/(1+3*z+z**2), (1+3*z+z**2)**3/(8*(1+z)**3*(1+2*z)**2)
    if f == "M":
        return (z**2-z-1)/(z**2-z+1), (z**2-z+1)**3/(8*z**3)
    if f == "T":
        return (3-4*z**2)/((2*z-3)*(2*z-1)), -(2*z-3)**3*(2*z-1)**3/(32*z**2*(4*z-3))
    if f == "K":
        return (8-z)/(z+16), z*(z+16)**3/(128*(z+4)**3)
    if f == "W":
        return (1-5*z*z)/(z*(1+3*z*z)), (z*(1+3*z*z)/((z+1)**2*(3*z+1)))**3
    raise ValueError(f)


def allowed(f, z):
    if f == "N":
        return z > 0 and z**3 < (2*z+1)**2
    if f == "M":
        return 1 < z < 2
    if f == "T":
        return Rational(3, 4) < z < 1 and 16*z*(1-z)**3 < 4*z-3
    if f == "K":
        return 2 < z < 16 and z != 8
    if f == "W":
        return Rational(1, 3) < z < 1
    return False


def section(f, a, b, L):
    """Check r(r+1)(r+L) = -delta P H^2 and reduce the divergence."""
    if f == "U":
        r, H, k, delta, nu = -1-a*x, 1+a*x, -half, a*b, 0
    elif f == "N":
        r, H, k = -(a+1)*x, (a+1)*x-1, -half
        delta, nu = a*(a+1)/(2*a+1), 1
    elif f == "M":
        r, H, k = -x*(1+b*(x-1)), (1+b*x)*(1+b*(x-1)), -b
        delta, nu = K.one, -1
    elif f == "T":
        r, H, k = (x-1)*(x+3)/4, (x+1)*(x+3), 4
        delta, nu = (a+1)/64, 1
    elif f == "K":
        j = 3*a*x-a+2
        r, H, k = -j**2/(4*(a+1)**2), j*(j+2*a+2), -4*(a+1)**2
        delta, nu = 3*a*a/(64*(a+1)**5), -2
    elif f == "W":
        d = 8/(v*v-1)
        p = 1/b-1
        A, B = (x-1)*(x+p), (x+d)**2
        D, ell = (d-1)*x-2*d, (d+3)*x+2*d
        r = 4*A*B/(A-B)**2
        H = (x+d)*(x+p)*ell*(A+B)/D**3
        k = (d+1)**2*(4*d**2+4*d+ell)/(2*D)
        delta, nu = 1/(2*d*(d+1)**5), 1
    else:
        raise ValueError(f)
    p, ell, k = F(P), F(L), F.one*k
    assert not (r*(r+1)*(r+ell) + delta*p*H**2)
    beta = p*H*r.diff(x)/(r*(r+1))
    # Poles of beta in u can only come from the denominator of r.
    assert not (r.denom % beta.denom)
    C = (p.diff(x)*k+2*p*k.diff(x)-beta)/2
    E = -p*k*ell.diff(x)+(p*H*ell.diff(x)+beta*ell*(ell-1))/(ell+r)
    assert C.denom.degree() == E.denom.degree() == 0
    assert C.numer.degree() <= 0 and E.numer.degree() <= 2
    return [C.numer/C.denom, (E.numer/E.denom)/2], delta, nu


def periods(h, w):
    """Taylor expansion at w*(1+epsilon) with h fixed, through order three."""
    s = w*(h*h-1)
    A, B = 1+(1-h)*s, 1-(1+h)*s
    g = A*B
    a, b = -4*s/((1+h)*A**2), -4*s/((1-h)*B**2)
    L = (1+a*u)*(1-b+b*u)

    def shifts(c, m):
        # Coefficients of c*(1+epsilon)/(1+m*epsilon)^2
        return [c] + [c*(-m)**(j-1)*(j-(j+1)*m) for j in range(1, 4)]

    aa, bb = shifts(a, (1-h)*s/A), shifts(b, -(1+h)*s/B)
    ll = [L] + [u*aa[j]-(1-u)*bb[j]-P*sum(aa[i]*bb[j-i] for i in range(j+1))
                for j in range(1, 4)]
    gg = [K.one, (-2*h*s+2*(h*h-1)*s*s)/g, (h*h-1)*s*s/g, K.zero]
    # 1 + sum_j (c_j + t*d_j)*epsilon^j is the squared inverse integrand ratio.
    c, e, m = [gg[j]*one for j in range(1, 4)]
    d, f, k = [sum(gg[j-i]*ll[i] for i in range(1, j+1)) for j in range(1, 4)]
    Taylor = [[one], [-c/2, -d/2],
              [-e/2+3*c*c/8, -f/2+3*c*d/4, 3*d*d/8],
              [-m/2+3*c*e/4-5*c**3/16, -k/2+3*(c*f+d*e)/4-15*c*c*d/16,
               3*d*f/4-15*c*d*d/16, -5*d**3/16]]
    return a, b, L, g, Taylor


def exact_derivatives(L):
    for j in range(3):
        for i in range(2*j+1):
            A = u**i
            yield [zero]*j + [P*A.diff(u)+P.diff(u)*A/2, -(j+half)*P*L.diff(u)*A]
        for i in range({0: 0, 1: 2, 2: 3}[j]):
            B = u**i
            yield [zero]*(j-1) + [(half-j)*B, j*(2*L-1)*B, -(j+half)*L*(L-1)*B]


def vector(polynomial):
    assert len(polynomial) <= 4
    assert all(c.degree() <= 2*j+1 for j, c in enumerate(polynomial))
    return [c.get((i,), K.zero) for j, c in enumerate(polynomial+[zero]*(4-len(polynomial)))
            for i in range(2*j+2)]


def eliminate(columns, target):
    """Eliminate derivatives first. Recheck all 20 coefficients after solving."""
    rows = [list(row) for row in zip(*map(vector, columns), vector(target))]
    assert len(rows) == 20 and len(columns) == 19
    pending, pivots = rows[:], {}
    for col in [*range(4, 19), 0, 1, 2, 3]:
        idx = min((i for i, r in enumerate(pending) if r[col]),
                  key=lambda i: sum(bool(a) for a in pending[i]))
        row = pending.pop(idx)
        row = [a/row[col] for a in row]
        for i, r in enumerate(pending):
            if r[col]:
                pending[i] = [a-r[col]*b for a, b in zip(r, row)]
        pivots[col] = row
    X = [K.zero]*19
    for i, row in reversed(pivots.items()):
        X[i] = row[-1]-sum((a*b for a, b in zip(X, row)), K.zero)
    for row in rows:
        assert sum((a*b for a, b in zip(X, row)), K.zero) == row[-1]
    return X


def rational_roots(poly):
    return set(S.Poly(poly.as_expr(), V, domain=QQ).ground_roots())


@lru_cache(None)
def prove(f):
    h, w = spec(f, v)
    a, b, L, g, columns = periods(h, w)
    columns.extend(exact_derivatives(L))
    columns.append(section("U", a, b, L)[0])
    target, delta, nu = section(f, a, b, L)
    X = eliminate(columns, target)
    # Convert from binomial(n,j) to n^j. Choose positive RHS.
    sign = 1 if nu > 0 else -1
    weights = [sign*y for y in (X[0], X[1]-X[2]/2+X[3]/3, X[2]/2-X[3]/2, X[3]/6)]
    rhs2 = nu**2/(g*delta)
    roots = set()
    for y in X+[h, w, g, a, b, delta, rhs2]:
        roots |= rational_roots(y.denom)
    assert weights[3]
    roots |= rational_roots(weights[3].numer) | rational_roots(h.numer)
    assert not any(allowed(f, z) for z in roots), (f, roots)
    return h, w, weights, rhs2, X


def specialize(f, z):
    if not allowed(f, z):
        raise ValueError("Parameter outside the stated open interval or degenerate")
    h, w, weights, rhs2, X = prove(f)

    def at(expr):
        return expr.as_expr().subs(V, z)

    h, w = at(h), at(w)
    # Scaling keeps the first trinomial parameter positive and the second a square.
    mu = (1 if h > 0 else -1)*lcm(2, int(h.q))
    b, c, M = int(h*mu), mu**2//4, mu**3/w
    assert b > 0 and S.Integer(b) == h*mu
    rho = w*(1+abs(h))**3
    assert 0 < rho < 1 and rho == S.Rational((b+abs(mu))**3)/abs(M)
    p = [at(y) for y in weights]
    den = lcm(*(int(y.q) for y in p))
    scale = Rational(den, gcd(*(int(y*den) for y in p)))
    A = [int(y*scale) for y in p]
    C = scale*S.sqrt(at(rhs2))
    assert p[3] and all(a == scale*y for a, y in zip(A, p))
    return b, c, M, A, C, rho, [at(y) for y in X]


def check_sum(b, c, M, A, C, rho):
    """Independent numerical check with integer trinomial recurrence and tail bound."""
    with mp.workdps(110):
        def real(z):
            return mp.mpf(str(z.evalf(108)))
        r, inv_M = real(rho), real(1/M)
        value, prev, cur, power = mp.mpf(0), 0, 1, mp.mpf(1)
        size = sum(map(abs, A))
        for n in range(100000):
            value += power*cur**3*sum(a*n**i for i, a in enumerate(A))
            # |T_k| <= (b+2*sqrt(c))^k. Majorize by size*(k+1)^3*r^k.
            ratio = r*((n+3)/mp.mpf(n+2))**3
            if ratio < 1 and size*(n+2)**3*r**(n+1) < (1-ratio)*mp.mpf("1e-90"):
                error = abs(value-real(C)/mp.pi)/max(1, abs(value))
                assert error < mp.mpf("1e-80"), (n, error)
                return n+1, mp.nstr(error, 3)
            q, rem = divmod((2*n+1)*b*cur-n*(b*b-4*c)*prev, n+1)
            assert rem == 0
            prev, cur, power = cur, q, power*inv_M
        raise ArithmeticError("Slow convergence. Use --exact to skip the numerical check.")


examples = {
    "N": ["1", "4"],
    "M": ["3/2", "25/16"],
    "T": ["5/6", "7/8", "9/10", "31/36"],
    "K": ["4", "11/4"],
    "W": ["1/2", "3/7", "4/9", "97/216", "7153/15987"]
}


def export_weights(f):
    h, w, A, rhs2, _ = prove(f)
    print("\n["+f+"]")
    for name, y in zip(["h", "w", "A0", "A1", "A2", "A3", "C^2"], [h, w, *A, rhs2]):
        print(name, "=", S.factor(y.as_expr()))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("family", choices=families, nargs="?")
    cli.add_argument("v", nargs="?", help="rational number, e.g. 4/9")
    cli.add_argument("--weights", action="store_true")
    cli.add_argument("--certificate", action="store_true")
    cli.add_argument("--exact", action="store_true", help="skip the numerical cross-check")
    args = cli.parse_args()
    if args.weights:
        print("sum_n (A0 + A1*n + A2*n**2 + A3*n**3)*T_n(h,1/4)**3*w**n = C/pi, C > 0")
        print("The specialization command rescales T and clears the weight denominators.")
    for f in args.family or families:
        if args.weights:
            export_weights(f)
            continue
        prove(f)
        print(f, "symbolic certificate and rational root checks passed")
        for item in ([args.v] if args.v else examples[f]):
            z = Rational(item)
            b, c, M, A, C, rho, X = specialize(f, z)
            print(f"v={z}  T_n({b},{c})^3/M^n  M={M}  [A0,A1,A2,A3]={A}  C={C}  rho={rho}")
            if args.certificate:
                print("Unscaled X (binomial basis, U0, U1, V1, U2, V2, section U):", X)
            if not args.exact:
                count, err = check_sum(b, c, M, A, C, rho)
                print(f"    {count} terms, scaled error {err}")


if __name__ == "__main__":
    main()
