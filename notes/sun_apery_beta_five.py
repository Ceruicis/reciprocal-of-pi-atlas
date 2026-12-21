"""Five Apéry beta_n series. Exact certificates in quadratic fields.

Use Python 3.10+ and SymPy. Run python sun_apery_beta_five.py.
An optional --numeric flag also performs a high-precision numerical check.
"""
from math import comb, isqrt
import sys
import sympy as sp
from sympy.polys.fields import field
from sympy import sqrt as R

u = sp.Symbol('u')
# v^2, m, q, A, B, W for sum beta_n * T_n(m,1) * q^n * (A*n+B).
ROWS = [
    (10, 2*R(10), (19-6*R(10))/6, 28, 14-3*R(10), 9*R(6)*(3+R(10))/5),
    (15, 27*R(6)-20*R(10), (R(10)-R(6))/60, 35, 26-5*R(15),
     21*(15+R(15))/8),
    (15, 27*R(6)+20*R(10), (55*R(10)-71*R(6))/18, 35, 9-5*R(15),
     63*(10*R(5)+13*R(3))/8),
    (10, 74*R(10), (77-24*R(10))/3042, 28, 14-9*R(10),
     63*(4*R(14)+3*R(35))/5),
    (6, 340+138*R(6), (158*R(6)-387)/150, 20, -6-7*R(6),
     3*R(5)*(5+2*R(6))*R(39+16*R(6))),
]


def curves(i, v):
    if i == 1:
        return (-(3+v)*u/6,
                (-(64+20*v)*u**3+(10*v-16)*u**2+(155*v-491)*u+1060*v-3352)
                / (3*u+79-25*v))
    if i == 2:
        r = ((18-6*v)*u+244-63*v)/5
        p = (-10+2*v)/3
    elif i == 3:
        r = ((244+63*v)*u-23-6*v)*u/5
        p = -24+6*v
    elif i == 4:
        r = u*((1061-289*v)-(748+298*v)*u)/(1521*u+8803-2825*v)
        p = (-29+7*v)/9
    else:
        r = ((1233-513*v)*u+236*v-576)/(225*u+2295-945*v)
        p = -(9+v)/15
    s = -((3*p+2)**5+p**3*(31*p**2+50*p+20)*u+p**5*u**2)
    return r, s/(2*(2*p+1)*(p**2+6*p+4)**2)


def diff(a):
    n, d = a.numer, a.denom
    return a.field.new(n.diff(0)*d-n*d.diff(0), d*d)


def numerators(U, y, w):
    """Common numerators for the three rational coefficients."""
    f = 2*w*U*(U**2+11*U-1)+(U**2-2*U+5)*y+U**2+3*U+20*y**2
    g = 2*(2*w*U**2+16*w*U+10*w*y+U*y+U-5*y)
    k = (5*w*U**2*y+9*w*U**2+30*w*U*y+7*w*U
         +20*w*y**2+5*w*y+2*U*y+2*U)
    return f, g, k


def universal():
    """Verify the substitution in the elliptic integral and the remainder mod Q."""
    X, x, y, w = sp.symbols("X x y w")
    Q = ((1+u)*x+u)**2+4*x**2*(x+u)
    t = u*(1+X)/X
    W = (1-t*(X+2))**2-4*t**2*(1+X)
    assert not sp.cancel(Q.subs(x,-u*(1+1/X))-u**2*W/X**2)
    f, g, k = numerators(u, y, w)
    den = 5*Q.subs(x,y)
    expr = ((f*(x-y)+den)*Q.diff(u)+((g*x+k)*(x-y)+den*w)*Q.diff(x))
    assert not sp.rem(expr,Q,x)
    print("PASS  elliptic integral change of variables and the general remainder identity")


def section(F, U, D, y):
    """Construct the normalized square h_y^2 from the rational expression L_y."""
    w = diff(y)
    Qy = ((1+U)*y+U)**2 + 4*y**2*(y+U)
    f, g, _ = numerators(U, y, w)
    alpha, gamma = f/(5*Qy), g/(5*Qy)
    rho = D*(diff(alpha)+diff(Qy)*alpha/(2*Qy)-gamma/2)
    form = D*Qy*rho**2
    assert form.denom.degree() == 0 and form.numer.degree() == 4
    lc = form.numer.LC / form.denom.LC
    coeff = lambda n: form.numer.get((n,), F.domain.zero)/form.numer.LC
    b = coeff(3)/2
    c = (coeff(2)-b*b)/2
    h = U**2 + U*b + F(c)
    assert not (form - h*h*lc)
    K = h/rho
    assert not (K*K*lc - D*Qy)
    assert not (D*diff(K*alpha)-diff(D)*K*alpha/2-D*K*gamma/2-h)
    return h, b, c, lc


def sign(expr):
    """Enclose linear combinations of square roots in rational intervals."""
    scale = 10**50
    low = high = sp.S.Zero
    for term in sp.Add.make_args(sp.expand(expr)):
        c, r = term.as_coeff_Mul()
        if r == 1:
            low += c
            high += c
        else:
            n = r**2
            assert n.is_Integer and n > 0 and r.is_positive and c.is_Rational, (c,r,n)
            t = isqrt(int(n)*scale**2)
            low += c*sp.Rational(t+(1 if c < 0 else 0),scale)
            high += c*sp.Rational(t+(1 if c > 0 else 0),scale)
    if low > 0:
        return "+"
    if high < 0:
        return "-"
    raise AssertionError((expr,low,high))


def geometry(i, row):
    v2, m, q, A, B, W = row
    phi = (1+R(5))/2
    d = sp.expand(m*q)
    a = sp.expand((m-2)*q)
    b = sp.expand((m+2)*q)
    r, s = curves(i, R(v2))
    assert all(sign(f) == "+" for f in [a,b-a,1-phi**5*b, 2*A+B])
    assert W.is_positive
    for y, endpoint in [(r,b), (s,a)]:
        den = sp.fraction(y)[1]
        if den.has(u):
            assert sp.degree(den,u) == 1 and sp.expand(den.subs(u,endpoint)) == 0
    # Real intersections after u=(a+b*z)/(1+z); ascending powers of z.
    z = sp.Symbol("z")
    signs = []
    factor = sp.fraction(s)[1] if i == 1 else sp.S.One
    for k in [2-phi,phi]:
        p = sp.Poly(sp.radsimp(sp.cancel(factor*s, extension=R(v2)))+factor*k*u, u)
        n = p.degree()
        g = sum(c*(a+b*z)**j*(1+z)**(n-j)
                for j,c in enumerate(reversed(p.all_coeffs())))
        signs.append("".join(sign(c) for c in reversed(sp.Poly(g,z).all_coeffs())))
    assert signs == (["++--","++++"] if i==1 else ["---","--+"])

    # R_n >= d^n, with equality for n=0,1. All A*n+B are positive for n>=2.
    lower = 0
    for n in range(9):
        beta = sum(comb(n,j)**2 * comb(n+j,j) for j in range(n+1))
        lower += beta*(A*n+B)*d**n
    assert sign(lower-4) == "+"
    return signs,sp.N(b*phi**5,12),sp.N(lower,12)


def verify(i, row):
    v2,m,q,A,B,W = row
    v = R(v2)
    F,U = field("u",sp.QQ.algebraic_field(v))
    E = F.domain
    def scalar(f):
        return E.from_sympy(sp.expand(f))
    d,e,B0,W2 = [scalar(f) for f in (m*q,(m*m-4)*q**2,B,W**2)]
    D = U**2-2*U*d+F(e)
    r,s = [F.from_expr(y) for y in curves(i,v)]
    hr,pr,kr,lr = section(F,U,D,r)
    hs,ps,ks,ls = section(F,U,D,s)
    # Recover B/A by imposing e*h1 + d*h0 + de*h2 = 0 on the span.
    Tr, Ts = e*pr+d*kr+d*e, e*ps+d*ks+d*e
    X2, X1 = Ts-Tr, Ts*pr-Tr*ps
    assert X2 and not (X2*d*A-(X1+2*d*X2)*B0)
    cs = (d*(A-2*B0)-B0*pr)/(ps-pr)
    cr = B0-cs
    H = D*B0+(U*d-F(e))*A
    assert not (H-hr*cr-hs*cs)
    assert not (cs**2+ls*W2)
    # Compare against both columns of the printed certificate table.
    recorded = [
        ((54-9*v)/5,(252*v-797)/3),
        ((525-63*v)/40,(4*v-17)/75),
        ((56-7*v)/4,(2992*v-11588)/81),
        ((686-98*v)/65,(69832*v-221284)/2313441),
        (6*(1+v)/5,(32196-13144*v)/1875),
    ][i-1]
    assert cs == scalar(recorded[0]) and ls == scalar(recorded[1])
    if i == 1:
        assert pr == scalar((476-153*v)/26) and kr == scalar((797-252*v)/13)
        assert ps == scalar((594-187*v)/39) and ks == scalar((918*v-2903)/13)
    if i == 3:
        assert sp.expand(q*9*(55*R(10)+71*R(6))) == 2
    if i == 5:
        assert sp.expand(q*10*(158*R(6)+387)) == 1
    assert sign(E.to_sympy(lr))=="+" and sign(E.to_sympy(ls))=="-"
    signs,rate,lower = geometry(i,row)
    print("PASS ",i, " c_s =",E.to_sympy(cs)," ell_s =",E.to_sympy(ls))
    print("        crossings =",signs, " root rate =",rate," partial lower estimate =", lower)


def numeric(i,row):
    """Independent high-precision comparison; not needed by the proof."""
    import mpmath as mp
    mp.mp.dps = 85
    m,q,A,B,W = (mp.mpf(str(sp.N(f,95))) for f in row[1:])
    # Use the standard three-term recurrences only for the numerical check.
    a0, beta, b0, T, qn = 0, 1, mp.mpf(0), mp.mpf(1), mp.mpf(1)
    total = mp.mpf(0)
    for n in range(6700):
        total += (A*n+B)*beta*T*qn
        a0,beta = beta, ((11*n*n+11*n+3)*beta+n*n*a0)//(n+1)**2
        b0,T = T, ((2*n+1)*m*T-n*(m*m-4)*b0)/(n+1)
        qn *= q
    error = abs(mp.pi*total/W-1)
    assert error < mp.mpf("1e-65")
    print("Numeric check", i, "relative error", mp.nstr(error,6))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are active.")
    universal()
    for i,row in enumerate(ROWS,1):
        verify(i,row)
    if "--numeric" in sys.argv:
        for i,row in enumerate(ROWS,1):
            numeric(i,row)
