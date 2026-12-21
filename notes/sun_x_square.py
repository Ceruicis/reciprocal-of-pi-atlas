"""Square certificates for X1, X2 and X3 of arXiv:2603.29973, Conj. 2.1.
Run python sun_x_square.py with SymPy (without -O). The proof is in
sun_x_square_zh.md. No modular-form data or numerical fitting is used.
"""
import sympy as S

t, y, z = S.symbols("t y z", real=True)
Q = S.Rational
I = S.I
p = S.sqrt(3)


def cancel(v):
    return S.cancel(S.together(v), extension=p)


def check(v):
    if cancel(v) != 0:
        raise ArithmeticError(cancel(v))


def check_divergence():
    """Universal rational identity after substituting the derivative of (2)."""
    x, b, k, c, h, e, r, K, Kp, tau, beta = S.symbols("x b k c h e r K Kp tau beta")
    P = lambda u: (u-k)**2+c
    H = lambda u: 2*e*(u-b)
    # Here b=s0, e=eta and h=t-ell.  Replace P(t)*tau*r' and
    # (t-k)*tau + P(t)*tau' by their values from (2).
    a = (t-k)*K+P(t)*Kp
    B = (e*P(r)*beta+h*P(t)*tau)/H(r)
    div = ((x-k)*beta/(x-r)-P(x)*beta/(x-r)**2
           + a+((r-k)*beta+B)/(x-r)+P(r)*beta/(x-r)**2
           - (e*P(x)*beta/(x-r)+h*P(t)*(K+tau/(x-r)))/H(x))
    E = -h*P(t)*K+(h*P(t)*tau+e*P(b)*beta)/(r-b)
    assert S.cancel(S.together(div-a+beta/2-E/H(x))) == 0


def check_construction():
    """Verify the two branch-point factorizations used to find the sections."""
    j = S.symbols("j")
    for case in (2, 3):
        k, c, *_, rows, _answer = data(case)
        r = rows[2][0]
        if case == 2:
            expr = t**2*(r-k-j)+2*(t-k+j)*(t-2+j)*(t-3-j)**2
        else:
            d = t*t-36*t+200
            expr = -2*d**2*(r-k-j)/5-(t-k+j)*(t-j)*(t*t-12*t+56-24*j/5)**2
        assert S.rem(S.cancel(expr),j*j+c,j) == 0


def plus_minus_row(j):
    u = t-Q(1, 2)
    F = t**2-2*t+Q(7, 4)
    r = (t*t+Q(15, 4))/2-j*F*(u+j)**2/(2*(2+j)*u**2)
    tau = (u+j)*F*(u**2+j*u+Q(3, 2))/u**3
    K = (2+j)*(u-1)/u
    delta = j/(2+j)**3
    a = -(5+3*j)/2
    b = (19+11*j)*t**2/2-(23+13*j)*t+(133+77*j)/8
    return r, tau, K, delta, a, b, (-105+61*j)/6


def data(case):
    if case == 1:
        rows = [(-t**2+3*t-Q(3,4), t*t-2*t+Q(7,4), -1, 3, Q(1,2),
                 -3*t*t/2+2*t+Q(7,8), -6), plus_minus_row(p), plus_minus_row(-p)]
        return (S.Integer(2), Q(3,4), 0, -1, Q(15,4), 5, 24, rows,
                S.sqrt(38*(120+73*p))/6)
    k = Q(9,2) if case == 2 else S.Integer(10)
    P = (t-k)**2+2*k
    if case == 2:
        A, B, answer = 136, 585, 85*S.sqrt(255)/6
        a, b = 4, Q(117,5)
        F = t*t-4*t+13
        r = t-t*t/2-3*(t-6)**2*F/(2*t*t)
        tau = (t-6)*(t*t-6*t+18)*F/t**3
        last = (r, tau, -Q(1,2)+2/t, -12, -Q(7,8), 5*t*(t+9)/8, 85)
    else:
        A, B, answer = 3, 16, 43*S.sqrt(101)/75
        a, b = Q(2,75), Q(1,16)
        D, G = t*t-36*t+200, t*t-12*t+8
        L = 5*t**4-120*t**3+1280*t**2-6720*t+17984
        r = t-t*t/2-2*(t*t+20)*G**2/D**2
        tau = (t*t+20)*G*L/D**3
        last = (r, tau, -2*(t*t-88)/D, -1, 10, -6*t*(t+20), -Q(43,150))
    rows = [
        (t, t, Q(1,2), 1, -k/2, ((2*k+1)*t*t-(k*k+8*k)*t+5*k*k+10*k)/2, a),
        (t+P/(k-2), t*t-4*t+2*k+4, k-2, k/(k-2)**3, -(k-2)**2/2,
         t*(k-2)**2*(3*t-2*k-4)/2, b),
        last
    ]
    return k, 2*k, 1, 1, -1, A, B, rows, answer


def real_imag(r, k):
    # Expressions in the real variable y, with coefficients in Q(sqrt(3)).
    a, b = S.fraction(S.together(r.subs(t,k+I*y)))
    u = S.expand(a*S.conjugate(b))
    d = S.expand(b*S.conjugate(b))
    return (cancel(S.re(u)/d), cancel(S.im(u)/d))


def geometry(case, row, r, k, c):
    X, Y = real_imag(r, k)
    if case == 1:
        if row == 0:
            check(X-k-y*y+c)
            return
        j = p if row == 1 else -p
        w = y*y
        B = w*w+(3+j/2)*w+Q(27,16)-9*j/8
        check(X-k-(c-w)*B/((2+j)*(w+Q(9,4))**2))
        check(Y-y*(1+j)*(w*w+(3+9*j)*w/4+Q(27,8)+45*j/16)/((2+j)*(w+Q(9,4))**2))
        if row == 1:
            # If Re r <= k in the interior, then w < 1/12.
            assert B.subs(y*y,Q(1,12)) > 0
            assert c*(9*p/8-Q(27,16))/((2+p)*Q(9,4)**2)<Q(1,64)
            bnd=Q(1,144)+(3+9*p)/48+Q(27,8)+45*p/16
            assert bnd < 9 and 9/(5*S.sqrt(12)) < Q(3,5)
            assert (c-Q(9,25))/8 > Q(1,64)
        return
    if row < 2:
        check(X-k-(0 if row == 0 else (c-y*y)/(k-2)))
        check(Y-y)
        return
    if case == 2:
        d = 2*(16*y**4+168*y**2+4617)/(4*y**2+81)**2
    else:
        d = (5*y**8-6320*y**6+274016*y**4+7743744*y**2+77241600)/(2*(y**4+376*y**2+3600)**2)
        assert 274016-6320*c > 0
    check(X-k-(y*y-c)*d)


def prove(case):
    k,c,l,eta,h0,A,B,rows,answer = data(case)
    a = S.sqrt(c)
    D = (k-l)**2+c
    P = lambda x: (x-k)**2+c
    root = -((t-l)**2+h0)/(2*eta)
    H = lambda x: (t-l)**2+h0+2*eta*x
    # The original paths have |L(s)| < |t-l|^2.
    assert (2*eta*k+h0)**2+4*c < (k-l)**4
    if case != 1:
        assert 0 < Q(1,12) < 1/(k-2)
    ac, bc, flux = 0, 0, 0
    for i, (r,tau,K,delta,C,E,coeff) in enumerate(rows):
        r, tau, K = map(cancel,(r,tau,K))
        check(P(r)*H(r)-delta*P(t)*tau**2)
        beta = cancel(P(t)*tau*r.diff(t)/P(r))
        for expr in (r,tau,K,beta):
            den = S.fraction(expr)[1]
            # A real polynomial all of whose roots are real has no complex
            # roots on the vertical segment. Check also the real midpoint.
            poly = S.Poly(den,t,extension=p)
            assert poly.eval(k) != 0
            if poly.degree():
                assert S.rem((t*(2*t-1)*(t*t-36*t+200))**4,den,t,extension=p) == 0
        # Direct verification of the coefficients of 1 and 1/H in the divergence.
        check((t-k)*K+P(t)*K.diff(t)-beta/2-C)
        check(-(t-l)*P(t)*K+((t-l)*P(t)*tau+eta*P(root)*beta)/(r-root)-E)
        ac += coeff*C
        bc += coeff*E
        geometry(case,i,r,k,c)
        def end(expr):
            return S.simplify(S.expand_complex(expr.subs(t,k+I*a)))
        slope, u, h = end(r.diff(t)), end(tau), end(H(r))
        eps = -1 if ((case == 1 and i == 0) or (case != 1 and i == 2)) else 1
        assert S.simplify(end(r)-k-eps*I*a)==0 and u != 0
        sigma = (-Q(1,8) if case==1 else Q(1,12)) if i==(1 if case==1 else 0) else 0
        lam = 1+2*I*eps*a*sigma
        arg = S.simplify(-eps*slope/lam)
        assert S.im(arg)!=0 or S.re(arg)>0
        assert S.re(h)>0
        if delta < 0:
            assert lam==1 and S.im(arg)*S.im(h)<0
            assert S.re(u)!=0
            # sqrt(h)*sqrt(arg) has positive real part.
            pair = 2*eps*S.sign(S.re(u))/S.sqrt(-delta)
            flux += coeff*pair
        else:
            pair = 0
        print("X%d, curve %d: square and divergence OK, paired flux/pi =" % (case, i), pair)
    check(ac-A+Q(B,2))
    check(bc-Q(B,2)*(t-l)**2)
    assert flux>0
    check(D*flux**2-answer**2)
    print("X%d: pi*sum =" % case, answer)



def cross_check(case):
    """Independent numerical check, directly from the original T_n."""
    import mpmath as mp
    from math import comb
    b, g, b2, g2, M, L = (
        (1, -12, 8, -3, 76**2, 7),
        (8, -9, 7, -9, -85**2, 10),
        (19, -20, 9, -5, -202**2, 21))[case-1]
    k,c,l,eta,h0,A,B,_,answer = data(case)
    D = (k-l)**2+c
    mu = -b/(2*eta*k+h0)
    nu = b2/(k-l)
    assert -g == c*mu**2 and -4*g2 == c*nu**2
    assert M == 4*mu*nu**2*D**2
    assert b*b-4*g == L**2

    def values(a, d, n):
        terms = [1,a]
        for j in range(1,n):
            top = (2*j+1)*a*terms[-1]-j*(a*a-4*d)*terms[-2]
            q, rem = divmod(top,j+1)
            assert rem == 0
            terms.append(q)
        return terms

    N = 360
    T, U = values(b,g,N), values(b2,g2,2*N)
    rho = Q(4*L*(b2*b2-4*g2),abs(M))
    tail = rho**N*((A+B*N)/(1-rho)+B*rho/(1-rho)**2)
    assert tail < Q(1,10**108)
    with mp.workdps(125):
        total = mp.fsum(mp.mpf((A+B*n)*comb(2*n,n)*T[n]*U[2*n])/M**n for n in range(N))
        err = abs(total-mp.mpf(str(S.N(answer/S.pi,123))))
        assert err < mp.mpf("1e-108")
        print("  Direct sum:",mp.nstr(total,21)," absolute error",mp.nstr(err,4)," rate bound",rho)


if __name__ == "__main__":
    check_divergence()
    check_construction()
    for case in (1,2,3):
        prove(case)
        cross_check(case)
