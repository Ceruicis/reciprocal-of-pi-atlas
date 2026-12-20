"""Exact two-angle certificates for ten 1/pi series.

Python 3.10+, SymPy and mpmath. Run with --sum for a second, direct check.
No search output, local modules or internet access are needed.
"""

import argparse
from math import comb, factorial

import sympy as sp

x, y = sp.symbols("x y")
P = x * (1 - x)
rt = sp.sqrt
Q = sp.Rational
s2, s7, s14 = rt(2), rt(7), rt(14)

# u, v, m, alpha, beta, K, and the two splitting graphs.
# Sum_n binom(2n,n) A_n(u,v) (alpha+beta*n)/(64*m)^n = K/pi.
# A star means reflect both variables, interchanging u and v.
ROWS = [
    (300*s14-1129, 50-12*s14, 121, 20+13*s14, 168+84*s14,
     (322*s2+232*s7)/5, ("I", -(4+3*s14)/10), ("W*", 5+s14)),
    (-5, 9, 121, 295, 1932, 363*s7, ("U", Q(-3, 8)), ("D+", 0)),
    (360*s2-513, 108*s2-149, 49, 93*s2-5, 192+342*s2, 204+138*s2,
     ("I", -3*(1+s2)/2), ("V", -13-9*s2)),
    (121, 9, 841, 20017, 128310, 9251*rt(5)+Q(58029, 4)*rt(13),
     ("U", Q(-3, 26)), ("Z", 0)),
    (16, -25, 144, 31, 182, Q(189, 2), ("P*", Q(-5, 8)), ("W", 5)),
    (7, -3, 25, 59, 308, 250*s7/3, ("L", 0), ("D-", 0)),
    (-361, 289, 1089, 5749, 23345, 105633*s2/8,
     ("U", Q(-17, 16)), ("I", Q(19, 12))),
    (49, -75, 121, 179, 644, (2662-605*s2)/3, ("L", 0), ("Y", 0)),
    (49, 529, 725, 21227, 114114, 32000*rt(29), ("L", 0), ("B", 0)),
    (-2299, 2209, 2601, 18829, 61628, (514998+111843*s2)/5,
     ("U", Q(-47, 4)), ("N", 0)),
]


def graph(name, r):
    """Return J(x,0), J(x,1), and an optional interior contact polynomial."""
    a = None
    if name == "L":
        f, e = x, 1
    elif name == "U":
        f, e = 4*(1-2*r)*(1-x), (x+2*r-2)**2
    elif name == "V":
        f, e = x*(1-x), r**2+(1-2*r)*x
    elif name == "P":
        f, e = (r*x-1)**2, x*(1-2*r+r**2*x)
    elif name == "W":
        f, e = (2*x-1-r**2)**2, (r-1)**2*((r+1)**2-4*x)
    elif name == "I":
        f = (x+1)**2*((2*r**2-1)*x+(4*r-3)**2)
        e = 2*x*(r*x+5*r-4)**2
    elif name == "D+":
        f, e = (7*x-16)**2*(9*x+112), (2*x**2+75*x-176)**2
    elif name == "D-":
        f, e = (28-3*x)*(5*x+4)**2, (2*x**2-27*x-20)**2
    elif name == "Z":
        a = 23*x-8
        f = (5*x**3+419*x**2+237*x+64)**2
        e = 20*x*(x-11)**2*a**2
    elif name == "Y":
        f = (50*x**3-139*x**2-432*x+1225)**2
        e = 8*x*(5*x-13)**2*(11*x-35)**2
    elif name == "B":
        a = 4233*x**2+1142*x-175
        f = (529*x+196)*(289*x**2+86*x+25)**2
        e = 4*a**2
    elif name == "N":
        a = 793881*x**4-13619178*x**3-4335201*x**2-268038*x+14161
        f = (7241157*x**4+11448702*x**3+2880711*x**2+270894*x+14161)**2
        e = (1-x)*a**2
    else:
        raise ValueError(name)
    return sp.expand(f), sp.expand(e), a


def sign(t):
    t = sp.factor(t)
    if t == 0:
        return 0
    if t.is_positive:
        return 1
    if t.is_negative:
        return -1
    raise ValueError("Unresolved exact sign", t)


def clean(t):
    return sp.factor(sp.radsimp(sp.cancel(t)))


def is_zero(t):
    t = sp.simplify(sp.sqrtdenest(sp.radsimp(sp.sympify(t))))
    if t == 0:
        return True
    # Last resort for different presentations of an algebraic number.
    z = sp.Dummy("z")
    return sp.minpoly(t, z) == z


def unit_signs(h):
    """Signs of (1+x)^deg(h) h(x/(1+x)), in increasing order."""
    n = h.degree()
    return [sign(sum(h.nth(j)*comb(n-j, i-j) for j in range(i+1)))
            for i in range(n+1)]


def positive_interval(h):
    # The polynomial is strictly positive on [0,1]. Subdivide if needed.
    s = unit_signs(h)
    if s[0] == s[-1] == 1 and min(s) >= 0:
        return True
    if min(s[0], s[-1]) != 1:
        return False
    return h.count_roots(0, 1) == 0


def monic_square(poly):
    """Write poly = delta * b^2 and certify the identity exactly."""
    assert not poly.is_zero and poly.degree() % 2 == 0
    delta = poly.LC()
    target = poly.monic()
    n = target.degree() // 2
    c = [sp.Integer(1)]
    for i in range(1, n+1):
        c.append(sp.expand((target.nth(2*n-i) -
                            sum(c[k]*c[i-k] for k in range(1, i))) / 2))
    b = sp.Poly.from_list(c, x, domain=poly.domain)
    assert b*b == target
    return delta, b


def derive(u, v, spec):
    """Normalize H=1-u*x*y-v*(1-x)*(1-y). Construct the rational certificate."""
    tag, r = spec
    flip = tag.endswith("*")
    label = tag.rstrip("*")
    if flip:
        u, v = v, u
    f0, e0, contact = graph(label, r)
    domain = sp.QQ.algebraic_field(s14) if u.has(s14) else (
        sp.QQ.algebraic_field(s2) if u.has(s2) else sp.QQ)
    def poly(expr):
        return sp.Poly(expr, x, domain=domain)
    def poly2(expr):
        return sp.Poly(expr, x, y, domain=domain)

    f, e, p = poly(f0), poly(e0), poly(P)
    g = f-e
    assert f.gcd(g).degree() == 0
    h0, h1 = poly(1-v*(1-x)), poly(1-u*x)
    k = h0*g+(h1-h0)*f
    delta, b = monic_square((f*e*g*k).exquo(p))
    # g*n0 + f*n1 = b, with deg(n0),deg(n1)<d.
    d = max(f.degree(), g.degree())
    if f.degree() == d:
        n0 = (b*g.invert(f)).rem(f)
        n1 = (b-g*n0).exquo(f)
    else:
        n1 = (b*f.invert(g)).rem(g)
        n0 = (b-f*n1).exquo(g)
    m = (-p*b*(f.diff()*g-f*g.diff())).exquo(f*g*e)
    assert n0.degree() < d and n1.degree() < d and m.degree() <= d
    assert g*n0+f*n1 == b

    # Independent verification of the cleared divergence polynomial.
    h = poly2(1-u*x*y-v*(1-x)*(1-y))
    j = poly2(f0-y*g.as_expr())
    n = poly2(n0.as_expr()+y*n1.as_expr())
    value = poly2(0)
    for z, a in [(x, n), (y, poly2(m.as_expr()))]:
        w = poly2(z*(1-z))
        value += ((h*w.diff(z)-h.diff(z)*w)*a*j
                  +2*h*w*(a.diff(z)*j-a*j.diff(z)))
    R = value.exquo(j*j)
    assert R.degree(x) <= 1 and R.degree(y) <= 1
    r00, rx, ry, rxy = (R.coeff_monomial(t) for t in (1, x, y, x*y))
    mid = (rx+ry)/2
    vec = [r00+mid, rxy+mid, -mid]
    if flip:
        vec[1], vec[2] = vec[2], vec[1]

    # Check both horizontal edges and compute the flux at each zero.
    mult = 0
    fluxes = []
    for i, edge, other, hi in [(0, f, e, h0), (1, e, f, h1)]:
        part = edge
        for t in (0, 1):
            if edge.eval(t) != 0:
                continue
            sgn = (2*i-1)*sign(m.eval(t))
            alpha = (1-2*t)*edge.diff().eval(t)
            beta = other.eval(t)
            assert sign(alpha) == sign(beta) == sign(delta) == 1
            assert sp.expand(delta*m.eval(t)**2-alpha*beta*hi.eval(t)) == 0
            part = part.exquo(poly(x if t == 0 else 1-x))
            mult += sgn
            fluxes.append((t, i, sgn))
        if i == 1 and contact is not None:
            a = poly(contact)
            assert a.count_roots(0, 1) == 1
            assert a.gcd(a.diff()).degree() == 0
            part = part.exquo(a*a)
            # Prove the sign on the whole open interval, also for irrational t.
            signs = [z for z in unit_signs(m) if z]
            if len(set(signs)) == 1:
                sgn = signs[0]
            else:
                # Only used for an explicit rational root.
                assert a.degree() == 1
                sgn = sign(m.eval(-a.nth(0)/a.nth(1)))
            assert sign(delta) == 1 and sgn != 0
            # delta*m^2 = 4 P(x) H(x,1) F(x) E''(x)/2 at the contact.
            diff = m*m*delta-2*p*hi*other*edge.diff().diff()
            assert diff.rem(a).is_zero
            mult += 2*sgn
            fluxes.append(("interior", i, 2*sgn))
        assert positive_interval(part)
    K = 2*mult/sp.sqrt(delta) if mult else sp.S.Zero
    return [sp.expand(q) for q in vec], K, (b, delta, n, m, R, fluxes)


def check(index, row, verbose=False):
    U, V, m, alpha, beta, right, first, second = row
    u, v = sp.S(U)/m, sp.S(V)/m
    alpha, beta = sp.S(alpha), sp.S(beta)
    assert sign(1-u**2) == sign(1-v**2) == 1
    assert sign(u**2-v**2) != 0
    z, k, cert = derive(u, v, first)
    t, l, cert2 = derive(u, v, second)
    det = sp.expand(z[0]*t[1]-t[0]*z[1])
    assert sign(det) != 0
    target = [alpha, (beta/2-alpha)*u, (beta/2-alpha)*v]
    a = clean((target[0]*t[1]-target[1]*t[0])/det)
    b = clean((target[1]*z[0]-target[0]*z[1])/det)
    for i in range(3):
        assert is_zero(a*z[i]+b*t[i]-target[i])
    assert is_zero(a*k+b*l-right)
    print(f"{index:2}  {first[0]:3} {second[0]:3}  exact OK   "
          f"rho = {float(max(abs(u), abs(v))):.10f}")
    if verbose:
        for name, rr, kk, data in [(first, z, k, cert), (second, t, l, cert2)]:
            print("   graph", name, "R =", rr, "value =", sp.simplify(kk))
            for tag, item in zip(("B", "delta", "N", "M", "raw R"), data[:5]):
                print("     ", tag, "=", sp.factor(item.as_expr() if hasattr(item, "as_expr") else item))
            print("      contacts (before reflection)", data[5])
        print("    multipliers", a, b)


def direct(row, digits=55):
    """Independent numerical sum. Bound the tail by the absolute moments."""
    import mpmath as mp
    mp.mp.dps = digits+35
    def real(a):
        return mp.mpf(str(sp.N(a, mp.mp.dps)))
    u, v, m, a, b, k = map(real, row[:6])
    rho = max(abs(u), abs(v))/m
    n = 1
    while True:
        tail = rho**n*((abs(a)+n*abs(b))/(1-rho)+abs(b)*rho/(1-rho)**2)
        if tail < mp.mpf(10)**(-digits-5):
            break
        n += 1
    # A_n = sum_k (k! B_k^2 u^k)((n-k)! B_{n-k}^2 v^(n-k)) / n!.
    a0, b0 = [mp.mpf(1)], [mp.mpf(1)]
    for j in range(1, n):
        t = (2*j-1)**2/(4*m*j)
        a0.append(a0[-1]*u*t)
        b0.append(b0[-1]*v*t)
    total = mp.fsum((a+b*j)*comb(2*j, j) / (4**j * factorial(j)) *
                    mp.fsum(a0[i]*b0[j-i] for i in range(j+1)) for j in range(n))
    error = abs(total-k/mp.pi)
    assert error < mp.mpf(10)**(-digits)
    print(f"    {n} terms, residual {mp.nstr(error, 5)}, "
          f"analytic tail <= {mp.nstr(tail, 5)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sum", action="store_true", help="also evaluate the original sums")
    parser.add_argument("--show", action="store_true", help="print all certificate polynomials")
    parser.add_argument("--row", type=int, choices=range(1, 11), help="check a single row")
    args = parser.parse_args()
    for number, entry in enumerate(ROWS, 1):
        if args.row and number != args.row:
            continue
        check(number, entry, args.show)
        if args.sum:
            direct(entry)
