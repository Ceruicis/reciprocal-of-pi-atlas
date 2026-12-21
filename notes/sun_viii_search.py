"""Recover the square-completion curves without entering the three h values.

Run: python sun_viii_search.py   (SymPy and sun_viii_five.py in this folder).
This is a small reproducible search, not a classification. Degenerate
reductions and singular lifts are skipped. Every reported result is
substituted back over the rational numbers.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import sympy as sp


# Polynomials are lists in ascending order. With m=0 the operations are exact.
def mul(*args):
    out = [1]
    for a in args:
        new = [0]*(len(out)+len(a)-1)
        for j,b in enumerate(out):
            for k,c in enumerate(a):
                new[j+k] += b*c
        out = new
    return out


def mod(value,m):
    return value.numerator*pow(value.denominator,-1,m)%m if m else value


def setup(t, split, m=0):
    # In the split case t=v, h=2/(3-v^2), Q is a normalized factor of L.
    t = Q(t)
    h = 2/(3-t*t) if split else t
    L = [(1-h)*(1+3*h)/(1+h)**2, -8*h**3/(1+h)**2,
         4*h**5*(h+2)/(1+h)**2]
    if split:
        q = [1,h*h*(h+2)/(t*(1+h)/2-1)]
        j = [1]
    else:
        q = [e/L[0] for e in L]
        j = [1,h*(h+2)]
    a = 1/(q[-1]*j[-1])
    # N = n F^2,   D = G^2,
    # N+D = b B^2, N+L D = lc(N+L D) a u Q J C^2.
    polys = (L, mul([-L[0],L[0]],q), mul([1-L[0]],j), mul([0,a],q,j))
    return h, [[mod(v,m) for v in pol] for pol in polys]


def pieces(x, d, split):
    r = d if split else d-1
    k = 1
    F = [1]+x[k:k+r]
    k += r
    G = [1]+x[k:k+d]
    k += d
    B = [1]+x[k:k+d+int(split)]
    k += d+int(split)
    C = x[k:]+[1]
    assert len(C)==r+1
    return F,G,B,C


def equations(x,d,split,m=0,output=False):
    h,(L,n,b,c) = setup(x[0],split,m)
    F,G,B,C = pieces(x,d,split)
    N,D = mul(n,F,F),mul(G,G)
    if output:
        return h,N,D
    lhs = [v-w for v,w in zip(N,mul(b,B,B))]
    for i,g in enumerate(D):
        lhs[i] += g
    lc = L[-1]*G[-1]**2+(N[-1] if split else 0)
    rhs = [v-lc*w for v,w in zip(mul(L,D),mul(c,C,C))]
    for i,f in enumerate(N):
        rhs[i] += f
    y = lhs+rhs
    return [v%m for v in y] if m else y


def roots(d,p,monic=False):
    for v in product(range(p),repeat=d):
        if monic:
            yield list(v)+[1]
        elif v[-1]:
            yield [1]+list(v)


def seeds(p,d,split):
    # Match N+D against the list of b B^2, then N+LD against c C^2.
    r = d if split else d-1
    reduce = lambda a: tuple(v%p for v in a)
    for t in range(1,p):
        try:
            h,(L,n,b,c) = setup(t,split,p)
            if not mod(h*(h-1)*(h+2)*(3*h-2)*(1+3*h)*(2*h*h-1)*(h*h+h-1),p):
                continue
        except (ZeroDivisionError,ValueError):
            continue
        AA = [(F[1:],reduce(mul(n,F,F))) for F in roots(r,p)]
        BB = {reduce(mul(b,B,B)):B[1:] for B in roots(d+int(split),p)}
        CC = {reduce(mul(c,C,C)):C[:-1] for C in roots(r,p,True)}
        for G in roots(d,p):
            if sum(G)%p==0:
                continue
            D = mul(G,G)
            Dpad = reduce(D)+((0,0) if split else (0,))
            LD = mul(L,D)
            for F,N in AA:
                B = BB.get(tuple((v+w)%p for v,w in zip(N,Dpad)))
                if B is None:
                    continue
                W = LD[:]
                for i,nv in enumerate(N):
                    W[i] += nv
                if W[-1]%p==0:
                    continue
                gi = pow(W[-1],-1,p)
                C = CC.get(tuple(gi*v%p for v in W))
                if C is not None:
                    yield [t]+F+G[1:]+B+C


def inverse(jac,p):
    # A left inverse of a full-column-rank rectangular matrix over F_p.
    rows,cols = len(jac),len(jac[0])
    M = [a[:]+[int(i==j) for j in range(rows)] for i,a in enumerate(jac)]
    for col in range(cols):
        pivot = next((k for k in range(col,rows) if M[k][col]%p),None)
        if pivot is None:
            return None
        M[col],M[pivot] = M[pivot],M[col]
        u = pow(M[col][col],-1,p)
        M[col] = [v*u%p for v in M[col]]
        for i in range(rows):
            if i!=col and M[i][col]:
                M[i] = [(v-M[i][col]*w)%p for v,w in zip(M[i],M[col])]
    return [a[cols:] for a in M[:cols]]


def rational(a,m):
    bound = isqrt(m//2)
    k,b,d,r = m,a,0,1
    while b>bound:
        t = k//b
        k,b,d,r = b,k-t*b,r,d-t*r
    if abs(r)>bound or not r:
        return None
    q = Q(b,r)
    if (a*q.denominator-q.numerator)%m==0:
        return q
    return None


def lift(x,p,d,split):
    # Evaluate the Jacobian by exact first differences modulo p^2.
    def value(y,m=0):
        return equations(y,d,split,m)
    assert not any(value(x,p))
    a = value(x,p*p)
    cols = []
    for j in range(len(x)):
        y = x[:]
        y[j] += p
        cols.append([(v-w)//p%p for v,w in zip(value(y,p*p),a)])
    J = list(map(list,zip(*cols)))
    inv = inverse(J,p)
    if inv is None:
        return None
    m = p
    for step in range(48):
        b = [v//m for v in value(x,m*p)]
        dx = [-sum(l*r for l,r in zip(row,b))%p for row in inv]
        if any((v+sum(l*r for l,r in zip(row,dx)))%p for v,row in zip(b,J)):
            return None
        x = [v+m*w for v,w in zip(x,dx)]
        m *= p
        if step%4==3:
            q = [rational(v,m) for v in x]
            if None not in q and not any(value(q)):
                return equations(q,d,split,output=True)
    return None


def search():
    u = sp.Symbol("u")
    def expr(coefs):
        return sum(a*u**i for i,a in enumerate(coefs))
    for p,d,split in [(11,3,False),(13,1,True),(13,2,True)]:
        count = 0
        for x in seeds(p,d,split):
            count += 1
            sol = lift(x,p,d,split)
            if sol is None:
                continue
            h,N,D = sol
            if not (-Q(1,3)<h and h and (h<0 or h*h+h<1)):
                continue
            r = sp.factor(expr(N)/expr(D))
            yield h,r
        print(f"p={p}, deg G={d}, split={split}: checked {count} modular solutions.")


def recover(h, r):
    # Import arithmetic functions only. The verification table is not used.
    from sun_viii_five import (u, common, complete, reflected, coefficients,
                               check_boundary, vector)
    h = sp.Rational(h)
    L,r1,r2 = common(h)
    # Normalize the last curve by H(1)=1, using its simple zero at u=1.
    delta = sp.factor(r.diff(u).subs(u,1)*L.subs(u,1))
    assert delta>0 and r.subs(u,1)==0
    d = sp.prod(g**(k//2) for g,k in sp.factor_list(r.as_numer_denom()[1],u)[1])
    r3 = complete(r,L,d,delta)
    assert r3[1].subs(u,1)==1
    v2 = 3-2/h
    for swap in [False,True]:
        if swap and not sp.sqrt(v2).is_Rational:
            continue
        ell = 1-L if swap else L
        rows = [r1,r2,r3]
        if swap:
            rows = [reflected(row) for row in rows]
        ratio = 16/v2 if swap else v2
        b = sp.prod(p**((k+1)//2) for p,k in sp.factorint(abs(ratio.p)).items())
        c2 = b**2/ratio
        D = b*b-4*c2
        y0,y1 = 1/(1+h),(1-h*h*(h+2))/(1+h)
        if swap:
            y0,y1 = 2*y0/sp.sqrt(v2),2*y1/sp.sqrt(v2)
        t0,t1 = [(y-1)/((y+1)*D) for y in (y0,y1)]
        # t_i here are the scaled endpoints (a +/- 2 sqrt(c1))/M.
        M = sp.sign(t0+t1)*sp.ilcm(((t0+t1)/2).q,((t1-t0)/4).q)
        a = (t0+t1)*M/2
        c1 = ((t1-t0)*M/4)**2
        rate = (a+2*sp.sqrt(c1))*(D if c2<0 else (b+2*sp.sqrt(c2))**2)/abs(M)
        assert 0<rate<1 and sp.Poly(ell,u).count_roots(0,1)==0
        logR = (y0+y1-2)/4
        R = sp.sqrt((1+y0)*(1+y1))/2
        E = ((1-u)*y0+u*y1)*((1-u)*(1-ell.subs(u,0))+u*(1-ell.subs(u,1)))
        cs,ee,betas = zip(*(coefficients(ell,row) for row in rows))
        basis = sp.Matrix.hstack(*(vector(e) for e in ee))
        m = basis.inv()*vector(E)
        offset = sp.cancel(sum(c*f for c,f in zip(cs,m))-logR)
        A,B = offset.q,offset.p
        flux = [check_boundary(ell,row,beta) for row,beta in zip(rows,betas)]
        W = sp.simplify(R*A*sum(f*g for f,g in zip(flux,m)))
        yield a,c1,b,c2,M,A,B,W,rate


if __name__ == "__main__":
    for h,r in search():
        print("h =",h,"   r =",r)
        for a,c1,b,c2,M,A,B,W,rho in recover(h,r):
            print(f"    ({A} n {B:+d}) T_n({a},{c1}) T_n({b},{c2})^2 / ({M})^n")
            print(f"    pi times the sum = {W}    rate = {rho}")
