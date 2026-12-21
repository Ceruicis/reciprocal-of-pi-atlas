"""Two elementary telescopers for five cubic-trinomial families.

Requires Python 3.10+ and SymPy. No integration, numerical fitting or
import from the earlier geometric proof. If sun_vi_rational_weights.txt
is present, compare the normalized identities to that earlier table.
Run python sun_vi_telescoping.py --show to print the certificates.
"""
from pathlib import Path
import argparse
import re
import sympy as S
from sympy import QQ
from sympy.polys.fields import field
from sympy.polys.rings import ring

K, v = field("v", QQ)
R, n = ring("n", K)
V = v.as_expr()
zero, one = K.zero, K.one


def data(f):
    """h, w, R^2, A, B, C for sum R*w^n*((A+B*n)*x^3+C*n*x^2*y)."""
    if f == "N":
        D = v*v+3*v+1
        return ((1+v-v*v)/D, D**3/(8*(v+1)**3*(2*v+1)**2),
                v/(4*(v+1)**4*(2*v+1)**2),
                3*v*v+3*v+1, 2*(5*v*v+6*v+2), 4*(v+1)*(2*v+1)*(2*v*v-1)/D)
    if f == "M":
        D = v*v-v+1
        return ((v*v-v-1)/D, D**3/(8*v**3), 1/(4*v**3),
                v*(v*v-3*v+3), 2*((v-1)**3+2), -12*v*(v-1)/D)
    if f == "T":
        D = (3-2*v)*(2*v-1)
        return ((4*v*v-3)/D, D**3/(32*v*v*(4*v-3)), (3-2*v)**2*(4*v-3)/(16*v**2),
                3-2*v, 6*one, 48*v*(1-v)/D)
    if f == "K":
        return ((8-v)/(v+16), v*(v+16)**3/(128*(v+4)**3), 27*v*v/(16*(v+4)**3),
                one, 3*one, 4*(v-8)*(v+4)/(v*(v+16)))
    if f == "W":
        D = v*(1+3*v*v)
        return ((1-5*v*v)/D, (D/((v+1)**2*(3*v+1)))**3, 128*v*v/((v+1)**8*(3*v+1)**3),
                v*(5*v*v-4*v+3), 3*(5*v**3-v*v+3*v+1),
                3*(9*v*v-1)*(1-v)*(v+1)**2*(v*v+1)/D)
    raise ValueError(f)


def check_parameter(f):
    h, w, R2, A, B, C = data(f)
    hp, d = h.diff(v), 1-h*h
    r, s = w.diff(v)/w, R2.diff(v)/(2*R2)

    def dot(x):
        return x.diff(v)+s*x

    m = (dot(B)+r*A-3*dot(A))/(w*h*h)
    k = (4*dot(A)-dot(B)-r*A)/(w*h)
    H = h*(2*n+1)
    # Compare x^3, x^2*(n*y), x*(n*y)^2 after the three-term recurrence.
    assert dot(A)+n*dot(B)+n*r*(A+B*n)+C*hp*n**2/d == w*H*(m*H+k*(n+1))
    assert 3*hp*(A+B*n)+dot(C)+n*r*C-h*hp*(2*n-1)*C/d == w*d*(2*m*H+k*(n+1))-m*n
    assert 2*hp*C == w*d*d*m-k
    return m, k


def shift(a):
    return a.compose(n, n+1)


def cubic(f):
    """Solve the three scalar equations eliminating x^2*(n*y)."""
    h, w, R2, A, B, C = data(f)
    d, H = 1-h*h, h*(2*n+1)

    def residual(a, b, c):
        L = n*b+R.one*c
        J = w*d**2*(3*a*H+shift(L))
        return w*d*(3*a*H**2+2*H*shift(L)+(n+1)*shift(J))-n*L

    a0, b0, c0 = [residual(*e) for e in [(one, zero, zero), (zero, one, zero), (zero, zero, one)]]
    # Eliminate the quadratic and linear coefficients in n, then fix the constant.
    assert a0.degree() == b0.degree() == 2 and c0.degree() == 1
    b = -a0[2,]/b0[2,]
    c = -(a0+b*b0).get((1,), zero)/c0[1,]
    a = -C/(a0+b*b0+c*c0)[0,]
    b, c = a*b, a*c
    L = n*b+R.one*c
    J = w*d*d*(3*a*H+shift(L))
    e = w*d**3*a
    assert residual(a, b, c) == -C*R.one
    assert w*d**2*(3*a*H+shift(L)) == J and w*d**3*a == e
    P = A+B*n+w*(a*H**3+H**2*shift(L)+(n+1)*H*shift(J)+(n+1)**3*e)-a*n**3
    assert P.degree() == 3
    return P, (a, L, J, e)


def check_poles(f, m, k, P, a, L, J, e):
    # These roots all lie outside the open intervals in the note.
    expected = {"N": {0}, "M": {S.Rational(1,2)}, "T": {0, S.Rational(1,2), S.Rational(3,4), S.Rational(3,2)},
                "K": {-16, 0}, "W": {0, 1}}
    roots = set()
    for y in [m, k, a, e, *L.values(), *J.values(), *P.values()]:
        roots.update(S.Poly(y.denom.as_expr(), V).ground_roots())
    assert roots <= expected[f]
    if f in "NK":
        h, w, R2, A, B, C = data(f)
        quotient2 = R2*(B+C/(1+h))**2/(1-w*(1+h)**3)
        assert quotient2 == ((v*v+3*v+1)/(v+1) if f == 'N' else 3*(v+16)/64)
        if f == "K":
            assert B+C/(1+h) == (v-2)*(v+16)/(6*v)


def compare(f, P, table):
    h, w, R2, *_ = data(f)
    old = table[f]
    assert old[0] == h and old[1] == w
    ratio = P[3,]/old[5]
    assert all(P[i,] == ratio*old[i+2] for i in range(4))
    assert R2*ratio**2*old[6] == 1
    assert S.factor(ratio.as_expr()).subs(V, sample[f]) > 0
    # The rescalings taking the old positive-C normalization to this one.
    expected = {
        "N": 2*(v+1)*(v*v+3*v+1),
        "M": 2*(v*v-v+1),
        "T": (2*v-1)**2/(2*(4*v-3)),
        "K": (v+16)/(24*(v+1)**2),
        "W": (1-v)**3*(v+1)**4*(3*v*v+1)/(8*(v*v+7)**2)
    }
    assert expected[f] == ratio


def old_table():
    path = Path(__file__).with_name("sun_vi_rational_weights.txt")
    if not path.exists():
        return {}
    table = {}
    for family, block in re.findall(r"\[([A-Z])\]([^\[]+)", path.read_text(encoding="utf8")):
        expressions = [s.split(" = ")[1] for s in block.splitlines() if s]
        assert all(re.fullmatch(r"[\dv*()+ /-]+", e) for e in expressions)
        table[family] = [K.from_expr(S.sympify(e)) for e in expressions]
    return table


sample = {"N": 1, "M": S.Rational(3, 2), "T": S.Rational(9, 10), "K": 4, "W": S.Rational(1, 2)}


def check_examples():
    # Check the two displayed fixed-parameter certificates directly in x,y,n.
    N, x, y = S.symbols("n x y")
    for b, c, M, P, mixed, t, coeff in [
        (2, 25, 4608, 7600*N**3-2100*N**2+6078*N+1577,
         309*((26*N+7)*x**3+48*N*x*x*y), S.Rational(-576, 25),
         [361*N, 18*(38*N+75), 48*(209*N+175), 69312*N]),
        (1, 4, 1125, 1933312*N**3-53888*N**2+8548*N-1017,
         10011*((5*N+1)*x**3+15*N*x*x*y), S.Rational(-1125, 2),
         [3481*N, 649*N+798, 4307*N+2378, 10443*N])
    ]:
        G = t*N**2*sum(z*x**(3-i)*y**i for i, z in enumerate(coeff))
        xn = (b*(2*N+1)*x+(4*c-b*b)*N*y)/(N+1)
        Gn = G.subs({N: N+1, x: xn, y: x}, simultaneous=True)
        assert S.cancel(Gn/M-G-P*x**3+mixed) == 0

    h, w, R2, A, B, C = data("T")
    D = (3-2*v)*(2*v-1)
    assert check_parameter("T") == (-96*v/D**2, -768*v**2*(1-v)/D**3)
    for f, z, scale, M, mixed, value in [
        ("T", S.Rational(9,10), 4, 1125, (1, 5, 15), 5*S.sqrt(15)/6),
        ("N", 1, 10, 4608, (7, 26, 48), S.Integer(24))]:
        h, w, R2, A, B, C = (p.as_expr().subs(V, z) for p in data(f))
        assert w == S.Rational(scale**3, M) and h*scale == (1 if f == "T" else 2)
        assert all(S.simplify(S.sqrt(R2)*p*value-q) == 0 for p, q in zip((A, B, C*scale), mixed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    check_examples()
    old = old_table()
    for f in "NMTKW":
        m, k = check_parameter(f)
        P, (a, L, J, e) = cubic(f)
        check_poles(f, m, k, P, a, L, J, e)
        if old:
            compare(f, P, old)
        print(f, "OK: derivative and difference identities" + (", earlier weight table" if old else ""))
        if args.show:
            for key, expr in zip(("m", "k", "a", "L", "Q", "e", "P"), (m, k, a, L, J, e, P)):
                print(key, "=", S.factor(expr.as_expr()))


if __name__ == "__main__":
    main()
