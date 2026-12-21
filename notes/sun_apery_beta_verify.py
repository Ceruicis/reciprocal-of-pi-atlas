"""Exact checks for Sun's Conjecture 8.1 (i) and (ii).

Run with Python 3.10+ and SymPy: python sun_apery_beta_verify.py
The symbolic tests are identities. Finite arithmetic tests are independent
cross-checks and are not used to infer the general equalities or congruences.
"""

from fractions import Fraction as Fr
from math import comb

import sympy as sp


def zero(expr):
    """Return only after checking the numerator in characteristic zero."""
    num, _ = sp.together(expr).as_numer_denom()
    if sp.expand(num) != 0:
        raise AssertionError(sp.factor(num))


x, u, v, z = sp.symbols("x u v z")
q = sp.Rational
a, b = q(1, 18), q(3, 50)
D = (u - a) * (u - b)
Q = ((1 + u)*x + u)**2 + 4*x**2*(x + u)
P = 3125*u**3 - 625*u**2 + 43*u - 1
r, s = -q(1, 16), -P/(18*u-1)
K_r = 15*D/16
K_s = (50*u-3)*(49375*u**4-13550*u**3+1374*u**2-61*u+1)/(30*(18*u-1))
H, L = (18*u-1)*x+P, 16*x+1
M = 1250*u**3-150*u**2+5*u+(23*u-1)*x
U = (50*u-3)*(604*u-23)/4+225*K_r/(x-r)-285*K_s/(x-s)
V = 30*((3*u+1)*x+3*u) + 19/(2*H)*(
    (28440*u**2-3324*u+98)*x**2
    + (4375*u**3+6055*u**2-759*u+23)*x + 5*u*(875*u**2-102*u+3))
J = -60*x/L + 19*M/(2*H)
J0p, J0m = -300*x/L, 5*M/(2*H)
J1p, J1m = J0p+19, J0m-1


def check_form(U0, V0, c0, c1):
    zero(2*(U0.diff(u) + V0.diff(x)) - D.diff(u)*U0/D
         - ((U0-c1*u)*Q.diff(u) + V0*Q.diff(x))/Q - 2*c0)


def section(y, K):
    """Solve the three-by-three system from the appendix."""
    f, g, h = sp.symbols("f g h")
    rem = sp.rem((f*(x-y)+1)*Q.diff(u)
                 + ((g*x+h)*(x-y)+y.diff(u))*Q.diff(x), Q, x)
    mat, rhs = sp.linear_eq_to_matrix(sp.Poly(rem, x).all_coeffs(), [f, g, h])
    A, B, C = [sp.factor(K*t) for t in mat.inv()*rhs]
    w = sp.factor(D*A.diff(u)-D.diff(u)*A/2-D*B/2)
    return A+K/(x-y), B*x+C+K*y.diff(u)/(x-y), w


def certificate():
    X = 1/z
    W = (1-u*(1+X)*(X+2)/X)**2-4*u**2*(1+X)**3/X**2
    zero(Q.subs(x, -u*(1+z)) - (u*z)**2*W)
    zero(sp.monic(sp.gcd(Q.subs(u, a), Q.subs(u, b)), x)-(x-r))
    zero(s-r+5*(50*u-3)*(200*u**2-28*u+1)/(16*(18*u-1)))
    zero(D*Q.subs(x, r)-K_r**2)
    zero(D*Q.subs(x, s)+K_s**2)
    zero(s.diff(u)+25*(15*u-1)**2*(20*u-1)/(18*u-1)**2)
    assert H.subs(u, a) == -q(25, 5832) and s.subs(u, b) == r
    zero(H.subs(u, b) - L/200)
    # Exact sign of the moving residue, reduced modulo P at the crossing.
    num = sp.together(K_s-(18*u-1)*(2-25*u)/150).as_numer_denom()[0]
    zero(sp.rem(num, P, u))
    ur, vr, wr = section(r, K_r)
    us, vs, ws = section(s, K_s)
    zero(wr+(264*u**2-67*u+3)/3375)
    zero(ws+(315*u**2+34*u-3)/3375)
    c, d = sp.symbols("c d")
    poly = sp.Poly(c*wr+d*ws - 9*D - 145*(u*D.diff(u)/2-D), u)
    sol = sp.solve(poly.all_coeffs(), [c, d])
    assert sol == {c: 225, d: -285}
    zero(U-145*u-sol[c]*ur-sol[d]*us)
    zero(V-sol[c]*vr-sol[d]*vs)
    check_form(U, V, 9, 145)
    check_form(900*D*J0p, 150*((3*u+1)*x+3*u), 900-17100*u, 1200-17100*u)
    zero(U-900*D*J)
    zero(5*J-J0p-19*J0m)
    zero(5*J-J1p-19*J1m)
    zero(J1m-(500*u**2+79*u*x-61*u-3*x+2)/(2*H))
    assert sp.Poly(M-(1+u)*x-u, x, u, modulus=2).is_zero
    assert sp.Poly(H-x-(1+u)**3, x, u, modulus=2).is_zero
    print("PASS  two sections, weights (225, -285), both differential identities, crossing sign")


def residues():
    A = (v-1)*x+v
    B = x-v-v**2
    t = x*B/A
    Y = 2*x*v+(1+t)*x+t
    zero(Y**2-Q.subs(u, t))
    zero(t.diff(v)+Y/A)
    Hhat = sp.cancel(A**3*H.subs(u, t))
    assert sp.gcd(Hhat, x*A*B*L) == 1 and sp.degree(Hhat, x) == 6
    assert sp.gcd(Hhat, Hhat.diff(x)) == 1
    f0p, f1p = sp.cancel(-J0p/(x*B)), sp.cancel(-J1p/A)
    f0m = sp.cancel(-J0m.subs(u, t)/(x*B))
    f1m = sp.cancel(-J1m.subs(u, t)/A)

    # Exact denominators up to factors in Q(v)^* and absence of polynomial parts.
    for form, den in [(f0p, L*B), (f1p, L*A),
                      (f0m, B*Hhat), (f1m, Hhat)]:
        num, real_den = form.as_numer_denom()
        assert sp.degree(num, x) < sp.degree(real_den, x)
        zero(sp.cancel(real_den/den).diff(x))

    def res(form, line):
        root = -line.subs(x, 0)/line.diff(x)
        return sp.cancel(form*line).subs(x, root)/line.diff(x)

    zero(res(f0p, B)-300/(16*v**2+16*v+1))
    zero(res(f0p, L)+300/(16*v**2+16*v+1))
    zero(res(f1p, L)+75/(4*(15*v+1)))
    zero(res(f1p, A)-(15*v-19)/((v-1)*(15*v+1)))
    zero(res(f0m, B)+5/(2*(v*v+v+1)))
    for jj in (J0m, J1m):
        zero(sp.cancel(jj*(x-s)).subs(x, s)+K_s/(12*D))

    # The two-variable example in the display after the residue table.
    c1, c2 = (-2+sp.sqrt(3))/4, (-2-sp.sqrt(3))/4
    zero(f0p-25*sp.sqrt(3)/2*(1/B-16/L)*(1/(v-c1)-1/(v-c2)))
    uz = (a*z**2+b)/(1+z**2)
    wz = (b-a)*z/(1+z**2)
    zero(wz**2+D.subs(u, uz))
    zero(uz.diff(z)/wz+2/(1+z**2))
    zero(uz.diff(z)/wz/uz+2/(a*z**2+b))
    print("PASS  rational parametrization, finite poles, residues and logarithmic forms")


def constant_terms(N):
    """Independent coefficient calculation from x/Y, J0+, J0-, without (6)."""
    # neg[n][j] is [u^n x^(-j)] x/Y.
    neg = [[0]*(N+1) for _ in range(N+1)]
    for m in range(N+1):
        for h in range(m+1):
            for b0 in range(N-h+1):
                n = h+b0
                if n < m:
                    continue
                f = ((-1)**(m+b0)*comb(2*m, m)*comb(m, h)*comb(2*m+b0, b0))
                for j in range(n-m+1):
                    neg[n][j] += f*comb(b0, m-h+j)

    # pos[n][j] is [u^n x^j] 2 J0-.  Divide 5M by H with H(0,0)=-1.
    pos = [[0]*(N+1) for _ in range(N+1)]
    coeff = sp.Poly(5*M, u, x).as_dict()
    rest = sp.Poly(H+1, u, x).as_dict()
    for n in range(N+1):
        for j in range(N+1):
            pos[n][j] = (-int(coeff.get((n, j), 0))
                         + sum(int(c)*pos[n-i][j-k] for (i, k), c in rest.items()
                               if i <= n and k <= j))

    entries = []
    for n in range(N+1):
        plus = sum(-300*(-16)**(j-1)*neg[n][j] for j in range(1, n+1))
        twice = sum(pos[n-h][j]*neg[h][j] for h in range(n+1) for j in range(h+1))
        assert twice % 2 == 0
        entries.append((neg[n][0], plus, twice//2))
    return entries


def binomial_definitions(n):
    """Use ratios only within each defining sum. No recurrence in n."""
    term = beta = 1
    for k in range(n):
        term = term*(n-k)**2*(n+k+1)//(k+1)**3
        beta += term
    term = T = 52**n
    for k in range(n//2):
        term = term*(n-2*k)*(n-2*k-1)//(52*(k+1))**2
        T += term
    return beta, T


def partial_sums(N):
    """Return 900^(n-1) times the three finite sums for n=1,...,N."""
    ct = constant_terms(18)
    sums = [(0, 0, 0)]
    s0 = cp = cm = prev_beta = prev_T = 0
    front = [0, 0, 0]
    back = [0, 0, 0]
    for k in range(N):
        beta, T = binomial_definitions(k)
        if k <= 18:
            assert beta == sum(comb(k, j)**2*comb(k+j, j) for j in range(k+1))
            assert T == sum(comb(k, 2*j)*comb(2*j, j)*52**(k-2*j)
                            for j in range(k//2+1))
            assert ct[k] == (beta, front[1], front[2])
        n = k+1
        s0 = 900*s0+(145*k+9)*beta*T
        cp = 900*cp+beta*(57*k*900*prev_T-(776*k+88)*T)
        cm = 900*cm+beta*((79*k+7)*T-3*k*900*prev_T)
        assert 5*s0 == cp+19*cm and s0 > 0
        weights = [(145*k+9)*beta, (900+1200*k)*beta-17100*k*prev_beta,
                   -(45+25*k)*beta+900*k*prev_beta]
        nxt = []
        for i, weight in enumerate(weights):
            val, rem = divmod(weight+52*(2*k+1)*front[i]-900*k*back[i], 3*n)
            assert rem == 0
            nxt.append(val)
        assert 5*nxt[0] == nxt[1]+19*nxt[2]
        state = (s0, cp, cm)
        next_T, rem = divmod(52*(2*k+1)*T-2700*k*prev_T, n)
        assert rem == 0
        for i, shift in enumerate((0, 19, -1)):
            assert state[i] == n*(3*nxt[i]*T-(front[i]+shift*beta)*next_T)
        sums.append(state)
        back, front = front, nxt
        prev_beta, prev_T = beta, T
    print("PASS  direct constant terms through n=18 and all three boundaries through n =", N)
    return sums


def modular_tests(sums):
    N = len(sums)-1
    count = 0
    for p in sp.primerange(7, N+1):
        p = int(p)
        eps = 1 if p % 4 == 1 else -1
        for n in range(1, N//p+1):
            ppart = p
            while n % ppart == 0:
                ppart *= p
            mod = ppart**2       # The p-part of (pn)^2

            def at(k):
                scale = pow(900, 1-k, mod)
                return [a*scale % mod for a in sums[k]]

            s, cp, cm = at(n)
            s1, cp1, cm1 = at(p*n)
            assert (cp1-p*cp) % mod == 0
            assert (cm1-eps*p*cm) % mod == 0
            assert (5*(s1-p*s)-19*p*(eps-1)*cm) % mod == 0
            if n == 1:
                assert (5*s1-p*(133*eps-88)) % mod == 0
            if eps == 1:
                assert (s1-p*s) % mod == 0
            count += 1
    print("PASS  original and strengthened congruences for all", count,
          "pairs (p,n) with p > 5 and pn <=", N)


def numeric_check(sums):
    """Use exact rational bounds on pi and on the tail of the series."""
    def atan_pair(m):
        partial = sum(Fr((-1)**j, (2*j+1)*m**(2*j+1)) for j in range(180))
        return partial, partial+Fr(1, 361*m**361)
    a0, a1 = atan_pair(5)
    b0, b1 = atan_pair(239)
    pi_lo, pi_hi = 16*a0-4*b1, 16*a1-4*b0
    n = 780
    partial = Fr(sums[n][0], 900**(n-1))
    t = Fr(12*54, 900)
    bound = t**n*((145*n+9)/(1-t)+145*t/(1-t)**2)
    assert partial < 285/pi_hi <= 285/pi_lo < partial+bound
    assert bound < Fr(1, 10**100)
    print("PASS  exact Machin intervals and 780 terms, tail less than 10^(-100)")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this script without -O; exact checks use assertions.")
    certificate()
    residues()
    parts = partial_sums(1800)
    modular_tests(parts)
    numeric_check(parts)
