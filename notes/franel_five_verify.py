"""Five further Franel series. Exact verification over Q and Q(sqrt(d)).
Run with Python 3.10+ and SymPy 1.14. No files or network access needed.
The analytic argument is in franel_five_zh.md.
"""
import sympy as S
from sympy.polys.fields import field

q, root = S.Rational, S.sqrt
z = S.Symbol("u")
# d, m, M, A, B, W, p_r, -delta_s, in the order of the note.
DATA = [
    (1, 9602, 94080, 2277, -412, 2156*root(15),
     11*(16905*z**2 + 15689*z - 24080)/420, q(1, 19448100)),
    (1, 39202, 453600, 12870, -439, 6930*root(14),
     11*(85302*z**2 + 73775*z - 91784)/405, q(1, 322382025)),
    (3, 2 + 2*root(3), 72 + 40*root(3), 33, 13 - 4*root(3),
     root(576 + 344*root(3)),
     (5 + root(3))*z**2 + (-12 + 28*root(3)/3)*z - 20 + 32*root(3)/3,
     (13 + 4*root(3))/3267),
    (6, 38 + 16*root(6), 432 + 176*root(6), 30, 11 - 4*root(6),
     root(3096 + 1264*root(6)),
     (4 + root(6))*z**2 + (-18 + 29*root(6)/3)*z - 40 + 40*root(6)/3,
     (5 - 2*root(6))/108),
    (10, 102 + 32*root(10), 1680 + 528*root(10), 18, 5 - root(10),
     (26*root(6) + 12*root(15))/5,
     (q(14,5) + 4*root(10)/25)*z**2 + (-q(16,5) + 133*root(10)/75)*z
     + q(24,5) - 32*root(10)/15, (275 - 50*root(10))/26244),
]


def check_template():
    # The two double-pole terms cancel because r'=r*w. After using
    # 2*H'/H-D'/D = w+q'/q and clearing (x-r)*Q, the remaining
    # divergence identity is this polynomial identity.
    x,r,h,L,hp,Lp,w = S.symbols("x r h L hp Lp w")
    q = r*r+2*h*r+L
    qp = 2*(r+h)*r*w + 2*hp*r + Lp
    e = qp/q-2*w
    t = (r+2*h)*e+2*h*w-2*hp
    j = (L*e-h*t)/(2*L*hp-h*Lp)
    g = (2*hp*j-e)/(2*h)
    residual = ((2*g*(x-r)+qp/q)*(x*x+2*h*x+L)
                -(j*(x-r)+1)*(2*hp*x+Lp)
                -(g*(x-r)+w)*x*(2*x+2*h))
    assert S.cancel(residual) == 0


def curves(i, u, a, b):
    if i == 1:
        return (-(49*u-40)/(16*(16*u-13)**2),
                -(49*u-40)*(81*u-65)**2/(240*(6*u-5)**2*(60*u-49)))
    if i == 2:
        return (25*(u-1)*(81*u-56)*(2025*u-1376)**2/(8*(6067*u-4192)**2),
                -(81*u-56)*(256*u-175)**2/(448*(10*u-7)**2*(175*u-121)))
    if i == 5:
        r = -243*(u-a)*(a-1)**2/((a+8)*((a+8)*u-10*a+1)**2)
    else:
        r = 27*(u-a)*(u-1)/((a-1)**2*(a+8))
    if i == 3:
        s = -4/(4+a+b)
    else:
        s = -(b-4)**2*(u-a)/(16*(u-b))
    return r, s


def verify(i, row):
    d, m, M, A, B, W, pr, ds = row
    coefficient_field = S.QQ if d == 1 else S.QQ.algebraic_field(root(d))
    K, u = field("u", coefficient_field)

    def cast(y):
        return K.from_expr(S.expand(y))

    def derivative(y):
        N, E = y.numer, y.denom
        return K.new(N.diff(u.numer)*E - E.diff(u.numer)*N, E**2)

    def sign(c):
        # The sign of A+B sqrt(d) by rational comparisons only.
        if d == 1:
            return int(c > 0) - int(c < 0)
        coeffs = list(map(S.Rational, c.to_list()))
        aa, bb = (coeffs[-1] if coeffs else S.S.Zero,
                  coeffs[-2] if len(coeffs)>1 else S.S.Zero)
        if aa*bb >= 0:
            return int(S.sign(aa+bb))
        return int(S.sign(aa)*S.sign(aa**2-d*bb**2))

    def const(y):
        assert y.numer.degree() <= 0 and y.denom.degree() == 0
        return y.numer.get((0,),coefficient_field.zero)/y.denom[(0,)]

    m, M, A, B, W2, pr, ds = map(cast, (m, M, A, B, S.expand(W**2), pr, ds))
    a, b = 8*(m-2)/M, 8*(m+2)/M
    assert all(sign(const(v)) > 0 for v in (a,b-a,1-b,W2,ds))
    D = (u-a)*(u-b)
    h, L = 1-u/2-u**2/8, 1-u
    hp, Lp, Dp = map(derivative,(h,L,D))
    assert not (-4*hp*L+2*h*Lp+3*u**2/4)

    def Q(y):
        return y**2+2*h*y+L

    def coeff(poly, n):
        assert poly.denom.degree() == 0
        return K(poly.numer.get((n,), coefficient_field.zero))/K(poly.denom[(0,)])

    def part(r, p, delta):
        qr, rp = Q(r), derivative(r)
        w = rp/r
        e = derivative(qr)/qr - 2*w
        t = (r+2*h)*e + 2*h*w - 2*hp
        j = (L*e-h*t)/(2*L*hp-h*Lp)
        g = (2*hp*j-e)/(2*h)
        f = r*qr
        psi = derivative(j) + (j*derivative(f)/f-g)/2
        # Recover the monic quadratic that determines this curve's weight
        # from D^3*f*psi^2 alone, independently of the tabulated weight.
        Xi = D**3*f*psi**2
        assert Xi.numer.degree() == 4
        lead = coeff(Xi, 4)
        z1 = coeff(Xi, 3)/(2*lead)
        z0 = (coeff(Xi, 2)/lead - z1**2)/2
        monic = u**2 + z1*u + z0
        assert not (Xi-lead*monic**2)
        assert not (p-coeff(p,2)*monic)
        H = p/(D*psi)
        assert not (D*f - delta*H**2)
        J, G = H*j, H*g
        # The two coefficient equations and the constant part of (9).
        assert not (2*hp*j - 2*h*g - e)
        assert not (Lp*j - 2*L*g - t)
        assert not (D*(derivative(J)-G/2) - Dp*J/2 - p)
        return H, J, monic, lead

    r,s = curves(i,u,a,b)
    ps = (B-A)*D + A*u*Dp/2 - pr
    R, Jr, Pr, Dr = part(r,pr,1/W2)
    T, Js, Ps, Ds = part(s,ps,-ds)
    # Evaluate lambda_r Pr + lambda_s Ps = A (u D'/2 - D) + B D
    # at the two distinct roots of D. The determinant also proves rank 3.
    def ev2(P, c):
        return coeff(P,0) + coeff(P,1)*c + coeff(P,2)*c**2

    pa, pb = ev2(Pr, a), ev2(Pr, b)
    sa, sb = ev2(Ps, a), ev2(Ps, b)
    det = pa*sb-pb*sa
    assert det
    va, vb = A*a*(a-b)/2, A*b*(b-a)/2
    lr, ls = (va*sb-vb*sa)/det, (pa*vb-pb*va)/det
    assert not (B-lr-ls) and not (pr-lr*Pr) and not (ps-ls*Ps)
    assert not (W2-lr**2/Dr) and not (ds+Ds/ls**2)
    C = A*u+Jr+Js
    C0 = C if i == 3 else C-T/(1+s)
    # Sign of a rational function on [a,b]. Homogenize each univariate
    # polynomial at u=(a+b*t)/(1+t). All nonzero coefficients must have
    # the same sign, including nonvanishing constant and leading terms.
    def sign_on_interval(Y):
        def polynomial_sign(poly):
            t = u.numer
            n = poly.degree()
            A0, B0 = const(a), const(b)
            coeff = sum((t*B0+A0)**j*(1+t)**(n-j)*c
                        for (j,),c in poly.items())
            assert coeff.degree() == n and (0,) in coeff
            signs = {sign(x) for x in coeff.values()}
            assert signs in ({-1},{1})
            return signs.pop()
        return polynomial_sign(Y.numer)*polynomial_sign(Y.denom)

    def at(Y, point):
        xx = const(point)
        den = Y.denom(xx)
        assert den
        return Y.numer(xx)/den

    # Check the way in which the two curves are chosen. These identities
    # do not use the printed values of A, B or W.
    if i <= 2:
        m0, M0 = ((2114,101568), (16898,475904))[i-1]
        def image(v):
            return 8*(1-v)/(v+8)
        assert not (a - image(K(8*(m0+2))/M0))
        assert not (b - image(K(8*(m0-2))/M0))
    else:
        if i == 3:
            assert not ((a+b)**2-(4+a+b)*a*b)
            assert not (a**2+10*a-2)
            t = cast(root(3))
            assert not (s+t/2)
            assert not (r-(u-1)*(u-a)/a)
            assert not (R/D-(192+111*t)*(u-1)*(u+4-8*t/3))
            assert not (T/D-9*(1-2*t)/4)
            assert not (C0/D-42-41*t/2)
            assert not (W2-(63+39*t)**2*(b-a)*a/(1-a)**2)
        else:
            assert not (a*(4-b)**2-8*b*(2-b))
            assert not ((3*b**2-24*b+16) if i == 4 else (15*b**2-40*b+16))
        if i == 5:
            assert not (b*(a+8)*(4*a+5)-(7*a+2)**2)
        else:
            assert not (3*b*(4-a)-(a+2)**2)

    assert sign_on_interval(r/(u-a)) == -1
    if i == 3:
        assert not derivative(s) and sign(const(s)) == -1
    else:
        assert sign_on_interval(s*(b-u)/(u-a)) == 1
    assert sign(at(R/D,a)) == 1
    at(R/D,b)
    # Continuity of the two coefficients used in the regularized integral.
    for point in (a,b):
        at(C0/D,point)
        at(T/D if i == 3 else T/(D*(1+s)**2), point)
    print(f"{i}  OK   m={row[1]}, M={row[2]}, A={row[3]}, B={row[4]}, W={row[5]}",flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the exact assertions are enabled.")
    check_template()
    for i, row in enumerate(DATA,1):
        verify(i,row)
    print("All five pairs of certificates and all real boundary signs verified.")
