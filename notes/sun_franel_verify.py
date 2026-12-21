"""Exact checks for Z.-W. Sun, Conjecture 6.1, (6.1)–(6.12).

Run: python sun_franel_verify.py    (Python >= 3.10, SymPy >= 1.12).
All scalar computations are over QQ, all functions over QQ(u). The analytic
integral and orientation arguments are in sun_franel_zh.md.
"""
from sympy import QQ as q
from sympy.polys.fields import field

F, u = field("u", q)
# m, c, M, A, B, W^2.  The sign of W is positive.
DATA = [
    (4, -2, -48, 3, 1, 2*q(4, 3)**2),
    (8, -2, -288, 99, 23, 2*39**2),
    (8, 1, 480, 105, 17, 5*q(92, 3)**2),
    (47, 1, 441, 45, -2, 5*q(483, 4)**2),
    (194, 1, -2352, 165, 46, 5*q(112, 3)**2),
    (482, 1, 11616, 42, 5, 2*q(374, 15)**2),
    (898, 1, 11200, 990, 31, 7*680**2),
    (1454, 1, -13552, 585, 172, 7*110**2),
    (2114, 1, 101568, 90, 11, 15*q(92, 7)**2),
    (2302, 1, -105984, 94185, 17014, 23*8520**2),
    (4354, 1, -61952, 5355, 1381, 7*968**2),
    (16898, 1, 475904, 210, 23, 231*q(2912, 297)**2),
]


def Q(x, v):
    return x**2 + (2-v-v**2/4)*x + 1-v


def lift2(s):
    def image(v):
        t = -8/v
        w = s(t)
        return v**2 * Q(w, t)/(16*w)
    return image


def lift3(s):
    def image(v):
        t = (v+8)/(v-1)
        w = s(t)
        return -(1-v)**2 * w * (w+1-t)**2/(27*(w+1)**2)
    return image


def lift6(s):
    return lift3(lift2(s))

# r_+ for rows 1 and 2 is a positive constant times the square of v.
def v1(t):
    return t*(t+2)/(5*t+4)


def v2(t):
    return (3*t+1)*(9*t**3+9*t**2-5*t-1)/(t*(23*t**2+18*t+3))

POS = [
    lambda t: 27*v1(t)**2/4,
    lambda t: v2(t)**2/4,
    lambda t: (1-10*t)/(27*t**2),
    lift3(lambda t: -(t+48)*(t+80)/3840),
    lift3(lambda t: -(9*t+40)*(16*t+65)**2/(80*(t+5)**2*(5*t+22))),
    lambda t: -8*(1081*t-352)**2/(27*(121*t-40)*(121*t-32)**2),
    lambda t: (16-25*t)/(8*(8*t-5)**2),
    lift6(lambda t: 4*(8*t-17)**2/(3*(25*t-52))),
    lift6(lambda t: -(49*t-40)*(81*t-65)**2/(240*(6*t-5)**2*(60*t-49))),
    lift6(lambda t: 3*(5*t-6)*(211*t-256)**2/(2*(686*t**2-1463*t+768)**2)),
    lift6(lambda t: 6*(1063*t-1792)**2/(7*(25*t-42)*(175*t-256)**2)),
    lift3(lambda t: -32*(121*t+1400)/(7*(7*t+80)**2)),
]
NEG = [
    F(-3)/2,
    F(-9)/8,
    F(-15)/16,
    -(49*u-40)/(9*(9*u-8)),
    -(49*u+32)/(12*(3*u+2)),
    -(121*u-40)/(48*(3*u-1)),
    -(25*u-16)*(25*u-9)**2/(144*(14*u-9)),
    -(121*u+48)**2*(121*u+104)/(39936*(7*u+6)),
    -(529*u-88)/(96*(6*u-1)),
    -4*(144*u+25)/(23*(23*u+4)),
    -4*(16*u+9)*(64*u+17)**2/(153*(121*u+68)),
    -(169*u-48)*(169*u-25)**2/(1200*(88*u-25)),
]
# p_+, -delta_-, orders at the left and right real endpoints.
# For the first two rows the contour is |u|=9/10.
CERT = [
    (8*(u**2-1)/9, 1, None),
    (13*(15*u**2-4*u-2)/9, q(1,1296), None),
    (23*(35*u**2+12*u-2)/45, q(1,1600), (1,0)),
    (230*(21*u**2+20*u-32)/441, q(1,3969), (1,1)),
    (80*(217*u**2-63*u-136)/441, q(1,5929), (-1,1)),
    (17*(2222*u**2+1311*u-680)/5445, q(25,23716), (-1,0)),
    (17*(1925*u**2+1609*u-1824)/175, q(1,1260000), (1,0)),
    (5*(24332*u**2-5651*u-22776)/847, q(4,297297), (1,-1)),
    (5*(56649*u**2+21749*u-5192)/22218, q(49,171396), (-1,-1)),
    (355*(582084*u**2-159673*u-45320)/13248, q(1,2721082896), (-1,1)),
    (7*(118052*u**2-36671*u-57936)/704, q(1,7405200), (1,-1)),
    (49*(118547*u**2+63771*u-27680)/184041, q(297,7809152), (1,0)),
]


def certificate(D, r, p, delta):
    h, L = 1-u/2-u**2/8, 1-u
    hp, Lp = h.diff(u), L.diff(u)
    qr = Q(r, u)
    w = r.diff(u)/r
    e = qr.diff(u)/qr - 2*w
    ell = (r+2*h)*e + 2*h*w - 2*hp
    j = (L*e - h*ell)/(2*L*hp-h*Lp)
    g = (j*Lp - ell)/(2*L)
    assert 2*hp*j - 2*h*g == e and Lp*j - 2*L*g == ell
    f = r*qr
    psi = j.diff(u) + (j*f.diff(u)/f-g)/2
    K = p/(D*psi)
    assert D*f == delta*K**2
    # Independent polynomial check of the divergence after clearing Q(x,u)
    # and (x-r)^2. The numerator has degree at most four in x.
    J, G, T = K*j, K*g, K*w
    Jp, Kp, rp = J.diff(u), K.diff(u), r.diff(u)
    for x in range(1, 6):
        y = x-r
        U, V = J+K/y, x*(G+T/y)
        Uu, Vx = Jp+Kp/y+K*rp/y**2, G-T*r/y**2
        Qx, Qu = 2*x+2*h, 2*hp*x+Lp
        lhs = 2*(Uu+Vx)-D.diff(u)*U/D-V/x-(Qu*U+Qx*V)/Q(x,u)
        assert lhs == 2*p/D
    return K, J, G, T


def value(z, t):
    return z.numer(t)/z.denom(t)


def side_term(z, e, side):
    """First nonzero Laurent term (order, coefficient) of z(e+side*t)."""
    def first(poly):
        y = poly.compose(u.numer, e+side*u.numer)
        k = min(j for j, in y)
        return k, y[(k,)]
    n, x = first(z.numer)
    d, y = first(z.denom)
    return n-d, x/y


def interior_sign(z, a, b):
    """Certificate for t>0 by substitution u=(a+bt)/(1+t)."""
    t = u.numer
    def poly_sign(poly):
        d = poly.degree()
        y = sum(c*(a+b*t)**j*(1+t)**(d-j) for (j,), c in poly.items())
        assert y and (all(c > 0 for c in y.values()) or all(c < 0 for c in y.values()))
        return 1 if next(iter(y.values())) > 0 else -1
    return poly_sign(z.numer)*poly_sign(z.denom)


def real_cut(a, b, rp, rm, K, orders):
    assert interior_sign(rp, a, b) == -1
    if rm.diff(u):
        assert interior_sign(rm, a, b) == 1
        assert interior_sign(rm.diff(u), a, b) in (1,-1)
    else:
        assert value(rm, a) < 0
    for e, side, nu in zip((a,b), (-1,1), orders):
        if rm.diff(u):
            m, d = side_term(rm, e, side)
            assert abs(m) == 1 and d < 0
        n, c = side_term(rp, e, side)
        assert n == nu
        if nu == 0:
            assert c < 0
        else:
            assert abs(nu) == 1 and c > 0
            assert side_term(K*rp.diff(u), e, side)[1] < 0


def complex_cut(i, rp, rm, K):
    # Each v has positive linear part and simple real poles of negative
    # residue. For v2 the two nonzero poles lie on opposite sides of
    # the interval [-1/2,-1/4], as certified by the signs below.
    if i == 1:
        assert v1(u) == u/5+F(6)/25-24/(25*(5*u+4))
    else:
        d = 23*u**2+18*u+3
        n = (3*u+1)*(9*u**3+9*u**2-5*u-1)
        assert v2(u) == n/(u*d) and value(n/d, q(0)) < 0
        rem = (80540*u+21412)/12167
        assert ((n-rem)/d).denom.degree() == 0
        assert value(d,q(-1,2)) < 0 and value(d,q(-1,4)) < 0
        assert value(d,q(0)) > 0
        assert value(rem,q(-1,2)) < 0 < value(rem,q(-1,4))
    assert not rm.diff(u) and value(rm, q(0)) < 0
    for t in [q(-9,10),q(9,10)]:
        assert value(rp,t) > 0 and value(rp.diff(u)*K,t) < 0


def check_lifts():
    """Both polynomial identities (17) hold over the two-variable field."""
    _, t, y = field("t,y", q)
    for d in (2,3):
        if d == 2:
            v, scale = -8/t, t**2/16
            R = Q(y,v)/y
        else:
            v, scale = (t+8)/(t-1), -(1-t)**2/27
            R = y*(y+1-v)**2/(y+1)**2
        x = scale*R
        assert x*Q(x,t) == scale**3*y*Q(y,v)*R.diff(y)**2


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: this script uses assertions.")
    check_lifts()
    for i, (m,c,M,A,B,W2) in enumerate(DATA, 1):
        D = (u-q(8*m,M))**2-q(256*c,M**2)
        total = (B-A)*D+A*u*D.diff(u)/2
        rp, rm = POS[i-1](u), NEG[i-1]
        pp, dminus, orders = CERT[i-1]
        k = sum(map(abs,orders)) if orders else 2
        assert k > 0 and dminus > 0
        K, J, G, T = certificate(D, rp, pp, F(k*k)/W2)
        Km, Jm, Gm, Tm = certificate(D, rm, total-pp, -dminus)
        if c == 1:
            a,b = sorted((q(8*(m-2),M),q(8*(m+2),M)))
            assert D == (u-a)*(u-b) and -1 < a < b < 1
            real_cut(a,b,rp,rm,K,orders)
        else:
            assert c < 0 and q(64*(m*m-4*c), M*M) < q(81,100)
            complex_cut(i,rp,rm,K)
        if i == 3:
            assert K/D == 460*(21*u**2-14*u+2)/(243*u**3)
            assert Km/D == F(-75)/4
            assert (A*u+J+Jm)/D == 20*(3*u+46)/(9*u)
            assert G+Gm == 2*(180*u**3-483*u**2+368*u-46)/(27*u**2)
            assert T == K*rp.diff(u)/rp and not Tm
            assert side_term(K/D, a, -1)[1] > 0
        print(f"(6.{i})  OK   crossings = {k}   deg r+ = "
              f"{rp.numer.degree()}/{rp.denom.degree()}")
    print("Both lifts and all 12 pairs, differential identities and crossing signs verified.")

if __name__ == "__main__":
    main()
