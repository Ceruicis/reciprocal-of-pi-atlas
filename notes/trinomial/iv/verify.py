"""Finite algebraic and Arb checks for the IV series faster than IVG01.

Use Python 3.10+, sympy and python-flint. No external input files.
python verify.py          # all series
python verify.py 83 119   # selected N
The two-map routines follow the earlier IVG verifier, with packed products.
"""
import math
import sys
import sympy as sp
from sympy import Rational as Q, sqrt
from flint import fmpq_poly as FP, fmpq, arb, ctx

ctx.prec = 900

# d, b, A, B, C^2 as coefficient pairs (a,b) denoting a+b sqrt(d).
positive = {
    83: (249,(59364,3762),(64709,-2984),(476088,8976),(1527284700,97445700)),
    77: (33,(38610,6720),(-4504,1787),(43008,26376),(486284400,-27619200)),
    73: (73,(28710,3360),(8167,-885),(38106,-2130),(Q(-7610675,24),Q(11056975,24))),
    55: (22,(6762,1440),(10021,-1239),(120120,0),(Q(2713735640,9),Q(-242981200,9))),
    47: (6,(3294,1344),(-1466,787),(1128,4512),(975600,460800)),
    43: (129,(2244,198),(1930,-146),(10707,-339),(Q(-5448025,2),Q(608025,2))),
    35: (105,(990,96),(7,22),(1848,336),(533232,0)),
}
# d, H, A, B, C^2. The kernel uses b^2 = 16H - 4 and c = -1.
negative = {
    119: (3,(12243175,7068600),(19307,-8704),(125580,0),(102012400,43120000)),
    115: (15,(8754649,2260440),(9243383,-1688304),(78910332,0),(54245750647824,4634538959232)),
    91: (7,(1021525,386100),(651623,-190392),(3838380,0),(115467483600,37948680000)),
    71: (3,(135619,78300),(139249,-57200),(921012,0),(3324986800,7277329600)),
}
extra = {101:(505,(677762,30160),(108876889,-3760944),(573229540,0),
              (Q(26594171603982400,9),Q(1161855568480000,9)))}
table = positive | negative | extra


def field(generators):
    g, weights, reps = sp.polys.numberfields.primitive_element(generators, ex=True, polys=True)
    E = sp.QQ.algebraic_field(sum(w*a for w,a in zip(weights,generators)))
    assert E.mod.to_list() == g.rep.to_list()
    return E, list(map(E,reps))


def parameters(n, numeric=False):
    d, b0, A0, B0, C0 = table[n]
    root = arb(d).sqrt() if numeric else sqrt(d)

    def cv(pair):
        a,b = map(Q,pair)
        if numeric:
            return arb(int(a.p))/int(a.q) + root*int(b.p)/int(b.q)
        return a+b*root

    b,A,B,C2 = map(cv,(b0,A0,B0,C0))
    if n in negative:
        return 16*b-4, -1, -256*b*b, A,B,C2
    M = (b*b-4)**2 if n in positive else -1245347959226598400-55417256838860800*root
    return b*b, 1, M, A,B,C2


def points(n):
    b2,c,M,A,B,C2 = map(sp.expand,parameters(n))
    d,_,a0,b0,c0 = table[n]
    h = sp.expand(sp.radsimp(16*(b2-4*c)/M))
    J = sp.sqrtdenest(sqrt(sp.expand(sp.radsimp((1+h)**2 - 64*b2/M))))
    V = sqrt(sp.expand((1+h+J)/2))
    if n in positive:
        aux = sqrt(h)
    else:
        aux = -sqrt(sp.expand(h*(1+h-J)/2))
    E,(V,aux,D) = field([V,aux,sqrt(d)])
    one = D**0

    def cv(pair):
        return E.from_sympy(Q(pair[0])) + E.from_sympy(Q(pair[1]))*D

    h = cv((h.coeff(sqrt(d),0), h.coeff(sqrt(d))))
    A,B,C2 = map(cv,(a0,b0,c0))
    J = 2*V**2-1-h
    r2 = V**2-J
    assert D**2 == d*one
    dv, dr = (h-r2)/(2*J), (V**2-h)/(2*J)
    if n in positive:
        U = aux
        R = cv(table[n][1])*h/(4*V)
        assert U**2 == h and R**2 == r2
        X, Y = (V+U)/(1+R), (V-U)/(1+R)
        x,y = 1-X**2,1-Y**2
        bx = -2*B*((V*dv+U/2)/(V+U)-R*dr/(1+R))/x
        by = -2*B*((V*dv-U/2)/(V-U)-R*dr/(1+R))/y
        a, W2 = A-B*R*dr/(1+R), one/(1+R)**2
        T = X*Y
        p = (x*y - T**2 - 2*T + 3)/(4*(1+T))
        # One descending Landen step on y reduces degree 2N to N.
        z, v, shift = ((1-Y)/(1+Y))**2, (1+Y)**2/2, Y*(1-Y)/2
    else:
        assert aux**2 == h*r2
        def point(w):
            t = (1-(V+w)/(1-r2))/2
            dt = -(V*dv+w*(one/2+dr)+(V+w)*2*r2*dr/(1-r2))/(2*(1-r2))
            return t, B*dt/(t*(1-t))
        x,bx=point(-aux)
        y,by=point(aux)
        W2, a = one/(1-r2), A+B*r2*dr/(1-r2)
        z,v,shift = y,one,0*one
        p = (1-2*V/(1+J))/2
    if n in extra:
        Z=E.poly_ring('z').gens[0]
        eq=W2*(bx+Z*by)**2-Z*(4*n*C2)
        choices=[-P[0,]/P[1,] for P,_ in eq.factor_list()[1] if P.degree()==1]
    else:
        assert p**4 == x*y and (1-p)**4 == (1-x)*(1-y)
        choices=[(y-p)/(p-x)]
    return E,x,y,a,bx,by,W2,C2,choices,z,v,shift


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
        # Pack polynomial coefficients in local variable blocks.
        if len(p)*len(q)>700:
            d=m.degree()
            w=2*d-1
            def pack(a):
                return FP([u[j] for u in a for j in range(w)])
            product=pack(p)*pack(q)
            return [FP([product[i*w+j] for j in range(w)])%m for i in range(len(p)+len(q)-1)]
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


def exact(n):
    E,x,y,a,bx,by,W2,C2,choices,z,v,shift = points(n)
    m = 5 if n in extra else 3
    k = 2 if n in positive else 1
    for u in choices:
        if not u or not (bx+by*u):
            continue
        assert k*W2*(bx+u*by)**2 == 4*n*C2*u
        hp = get_h(E,m,x,y,u)
        if hp is None or not certify_map(m,mapdata(x,y,u,hp)):
            continue
        hm = hp + 2*u*(a-by*hp)/(bx+by*u)
        assert (by-bx/u)*hp+(by+bx/u)*hm == 2*a
        if certify_map(n,mapdata(x,z,-u/v,(hm+shift)/v)):
            return m,n
    raise ArithmeticError('Missing map for N='+str(n))


def interval_sum(b2,c,M,A,B,C2):
    b,C = b2.sqrt(), C2.sqrt()
    assert b>2 and C>0 and A>0 and B>0
    rho = 16*(b2-4*c if c<0 else (b+2)**2)/abs(M)
    assert 0 < rho < arb(1)/70225
    prev,T,w,total=arb(0),arb(1),arb(1),arb(0)
    scale=arb.pi()/C
    for n in range(150):
        total += (A+B*n)*T*w
        k = n+1
        tail = rho**k*((A+B*k)/(1-rho)+B*rho/(1-rho)**2)
        if tail*scale < arb('1e-158'):
            assert abs(total*scale-1)+tail*scale < arb('1e-150')
            return rho,k
        w *= arb((4*n+2)**2)/(k*k*M)
        for j in (2*n, 2*n+1):
            prev,T = T, ((2*j+1)*b*T-j*(b2-4*c)*prev)/(j+1)
    raise ArithmeticError('Tail bound')


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ids = list(map(int,sys.argv[1:])) or list(table)
    for n in ids:
        rho,k = interval_sum(*parameters(n,True))
        print(f'N={n}: rho={float(rho):.14g}, digits={-math.log10(float(rho)):.7f}, '
              f'{k} terms, relative error < 1e-150',flush=True)
    for n in ids:
        print('exact maps verified:', *exact(n),flush=True)


if __name__=='__main__':
    main()
