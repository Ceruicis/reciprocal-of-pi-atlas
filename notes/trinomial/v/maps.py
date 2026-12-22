"""Recover and check the type V maps by clearing denominators."""
from flint import fmpq_poly as FP
from common import E

def get_h(D, x, y, u):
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
    return E((S/D-s0) % m)*3/4

def curve(t):
    return (8*t-9)/27,(-54+72*t-16*t*t)/729,(4*t-3)/12

def mapdata(x,y,ell,h):
    U,V,p=curve(x)
    A,B,t=curve(y)
    return [u.f for u in (A,B,U,V,ell,-4*(ell*p-t-h)/3)]+[E.mod]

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
