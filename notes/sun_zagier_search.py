"""Recover the 24 weights from (b,c,M) only, by rational square completion.

Usage: python sun_zagier_search.py [--show] [--check]
Requires Python 3.10+ and SymPy. No network or other packages.
Without --check the file is independent of the verifier and the result table.
With --check the verifier is imported only after the search, to compare outputs.
This finite search is sufficient for the listed inputs; no completeness claim
is made for all rational points or all possible intervals.
"""
import sympy as S
from collections import Counter, defaultdict
import sys
Q,sq,f=S.Rational,S.sqrt,S.factor
u,t=S.symbols('u t')

if not __debug__:
    raise RuntimeError("Run without -O.")

PARAMS=[
    (1,1,32),(1,16,-252),(1,-2,36),(14,1,192),(14,1,-192),
    (22,1,480),(26,1,-672),(34,1,1152),(62,1,640),(98,1,-9600),
    (106,1,11232),(142,1,-1440),(194,1,1792),(194,1,-37632),
    (202,1,40800),(254,1,4608),(502,1,5600),(1154,1,-36992),
    (1442,1,57760),(2498,1,20800),(5474,1,-394272),(6082,1,486720),
    (9602,1,78400),(10402,1,93600)
]

def classify():
    # Prefer the interval occurring most often under the three transformations.
    choices={}
    for i,(b,c,M) in enumerate(PARAMS,1):
        pair=(b-2*sq(c),b+2*sq(c))
        w=[S.simplify(S.expand_complex(4*v/(M-4*v))) for v in pair]
        if c<0:
            assert w[0]+w[1]==0 and w[0]**2<0
            choices[i]=[((S.S.Zero,-w[0]**2),False)]
            continue
        opts=[(tuple(sorted(w)),False)]
        if pair[0]>0:
            opts.append((tuple(sorted((1-8*v/M)**(1 if M>0 else -1) for v in pair)),True))
        choices[i]=opts
    cnt=Counter(h for opts in choices.values() for h in {q for q,dual in opts})
    by_interval=defaultdict(list)
    for i,opts in choices.items():
        interval,dual=max(opts,key=lambda z:cnt[z[0]])
        by_interval[interval].append((i,dual))
    return by_interval

def sq4roots(poly):
    """Rational t making a quartic in u a scalar multiple of a square."""
    zz=S.Poly(poly,u,domain='QQ[t]')
    assert zz.degree()<=4
    a,b,c,d,e=[S.Poly(zz.nth(i),t,domain="QQ") for i in range(4,-1,-1)]
    # Use polynomials in t, avoiding expression swell.
    def roots(x):
        if x==0: return set()
        return set(x.ground_roots())
    if a==0:
        return roots(b) if b!=0 else roots(d*d-4*c*e)
    m=4*a*c-b*b
    v=8*a*a*d-b*m
    w=64*a**3*e-m*m
    return roots(a)|roots(v.gcd(w))

def short(a,d):
    """One zero at h. At g require r(g)=g^2-1, then test 1+r."""
    for h,g in [(a,d),(d,a)]:
        for e in (1,-1):
            G=1+t*(u-g)
            N=(g+e)/(g-h)*(u-e)*(u-h)
            for v in sq4roots(N+G**2):
                yield f(N/G.subs(t,v)**2)
def square(a,d):
    """r=-(F/G)^2, with 1+r equal to u(u-h) times a scalar square."""
    for h,g in [(a,d),(d,a)]:
        b=sq(1-g*g)
        if not b.is_Rational:continue
        V=1+t*(u-g)
        for b0 in (b,-b):
            eta=(1-b0)/(1+b0)/(g*(g-h))
            F=V**2-eta*u*(u-h)
            G=V**2+eta*u*(u-h)
            W=S.cancel((4*eta*(u-h)*V**2-u*G**2)/(u-g))
            for v in sq4roots(W):
                yield f(-(F/G).subs(t,v)**2)
def twisted(a,d):
    """Use G^2+yF^2=(1+y)(p^2+y)^2 to square 1+r up to a factor."""
    for h,g in [(a,d),(d,a)]:
        for e in ((1,) if h<g else (-1,)):
            y=(u-e)/(e-h)
            b=sq((e-h)*(g+e))
            if not b.is_Rational:continue
            if b==1:yield y
            for b0 in (b,-b):
                y0=y.subs(u,g)
                eq=(1-b0)*(t*t-y0)+2*(1+b0*y0)*t
                for p0 in S.Poly(eq,t).ground_roots():
                    p=p0+t*(u-g)
                    G=p*p-y-2*y*p
                    F=p*p-y+2*p
                    W=S.cancel((F**2-(e-h)*(u+e)*G**2)/(u-g))
                    for v in sq4roots(W)|{0}:
                        if not S.expand(G.subs(t,v)):continue
                        yield f(y*(F/G).subs(t,v)**2)
def special(a,d):
    """The two symmetric intervals. Require 1+r to vanish at g."""
    h,g,e=(d,a,1) if a<0 else (a,d,-1)
    G=1+t*(u-g)
    N=-(u-e)*(u-h)/((g-e)*(g-h))
    M=N+G**2
    equation=M.subs(u,0) if a<0 else M.expand().coeff(u,2)
    for v in S.Poly(equation,t).ground_roots():
        yield f(N/G.subs(t,v)**2)


def make_col(a,d,L,r):
    """Extract H by factorization, then solve linearly for K and C."""
    P=(u-a)*(d-u)
    y=f(-r*(r+1)*(r+L)/P)
    if y==0 or not r.has(u):return
    n,m=y.as_numer_denom()
    c,fac1=S.factor_list(n,u)
    e,fac2=S.factor_list(m,u)
    if any(k%2 for g,k in fac1+fac2):return
    H=S.prod((g**(k//2) for g,k in fac1),start=S.S.One)/S.prod(g**(k//2) for g,k in fac2)
    delta=c/e
    beta=f(P*H*r.diff(u)/(r*(1+r)))
    den=beta.as_numer_denom()[1]
    D=S.prod(h**(j//2) for h,j in S.factor_list(den,u)[1])
    co=S.symbols('k:'+str(S.degree(D,u)+2))
    K=sum(c*u**j for j,c in enumerate(co[1:]))/D
    num=S.together(P.diff(u)*K+2*P*K.diff(u)-beta-2*co[0]).as_numer_denom()[0]
    sol=S.solve(S.Poly(num,u).all_coeffs(),co,dict=True)
    if len(sol)!=1 or len(sol[0])!=len(co):return
    K=f(K.subs(sol[0]))
    C=sol[0][co[0]]
    E=f(-P*K*L.diff(u)+(P*H*L.diff(u)+beta*L*(L-1))/(r+L))
    if not E.is_polynomial(u) or S.degree(E,u)>2 or E.subs(u,0)!=0:return
    # For a readable normalization take primitive (C, [u]E, [u^2]E).
    v=S.sign(C)/S.gcd_list([C,S.expand(E).coeff(u,1),S.expand(E).coeff(u,2)])
    if a==Q(1,3) and d==Q(1,2):v=S.S.One  # Keep the short H in the worked example.
    return r,f(v*K),v*C,f(v*E),f(v*H),f(v*beta),delta/v**2

def safe(v,a,d,allow=False):
    y=S.Poly(v,u)
    # Bernstein sign criterion on (a,d).
    vals=S.Poly(sum(c*(a+d*t)**i*(1+t)**(y.degree()-i)
                      for (i,),c in y.terms()),t).all_coeffs()
    return ((allow or (vals[0]!=0 and vals[-1]!=0)) and
            (all(k>=0 for k in vals) or all(k<=0 for k in vals)))

def valid(r,a,d):
    if not r.has(u):return False
    n,m=r.as_numer_denom()
    return r.subs(u,(a+d)/2)<0 and safe(n,a,d,True) and safe(m,a,d) and all(
        r.subs(u,e)!=0 or r.diff(u).subs(u,e)!=0 for e in [a,d])

def curves(a,d,dual):
    L=1-u*u if a!=0 else 1+u
    cand=set()
    for finder in ([special] if a==0 or a==-d else [short, square, twisted]):
        for r in finder(a,d):
            r=f(r)
            if r in cand:continue
            cand.add(r)
            if not valid(r,a,d) or (dual and not valid(f(-1-r),a,d)):continue
            y=make_col(a,d,L,r)
            if not y:continue
            if not all(safe(f(j).as_numer_denom()[1],a,d) for j in (y[1],y[4],y[5])):continue
            yield y

def basis(a,d,dual):
    # Discard duplicate columns. Keep the smallest total degree for each.
    def score(y):
        r=y[0]
        num,den=r.as_numer_denom()
        return (sum(S.degree(s,u) for s in (num,den)),S.count_ops(y[1]),S.count_ops(r),str(r))
    out=[]
    for col in sorted(curves(a,d,dual),key=score):
        if all(S.expand(y[3]/y[2]-col[3]/col[2])!=0 for y in out):
            out.append(col)
    def order(y):
        # Zero at a or d goes second when the other curve supplies dual flux.
        return any(y[0].subs(u,e)==0 for e in [a,d])
    out.sort(key=order)
    assert len(out)==(1 if (a==0 or a==-d) else 2), (a,d,len(out))
    return out

def flux(y,a,d,dual):
    r,K,C,E,H,beta,delta=y
    if dual:
        r,delta=f(-1-r),-delta
    def psi(e):
        if r.subs(u,e)!=0:return S.S.Zero
        assert delta>0 and H.subs(u,e)!=0 and r.diff(u).subs(u,e)!=0
        return S.sign(H.subs(u,e))/sq(delta)
    return psi(d)-psi(a)

def solve(a,d,cols,dual,M):
    # d0 = theta log R, E0 = E/A. Neither uses a weight or a value of pi.
    if dual and M>0:
        R,d0,E0=1,0,2*u*(1-u)
    elif dual:
        R,d0,E0=sq(a*d),(a+d-2)/2,-2*u*((a+d-1)*u-a*d)
    elif a==0:
        R,d0,E0=sq(1+d),0,-2*u
    elif a==-d:
        R,d0,E0=sq(1-d**2),0,2*u*u
    else:
        R,d0,E0=sq((1+a)*(1+d)),(a+d)/2,2*u*((1+a+d)*u-a*d)
    def vec(e):
        return S.Matrix([S.expand(e).coeff(u,j) for j in [1,2]])
    m,free=S.Matrix.hstack(*(vec(y[3]) for y in cols)).gauss_jordan_solve(vec(E0))
    assert len(free)==0
    BoverA=(-1 if dual else 1)*sum(v*y[2] for v,y in zip(m,cols))-d0
    A,B=BoverA.q,BoverA.p
    m=tuple(A*v for v in m)
    W=S.simplify(R*sum(v*flux(y,a,d,dual) for v,y in zip(m,cols)))
    assert W>0
    return A,B,W,m

def search(show=False):
    result,found={},{}
    for (a,d),items in classify().items():
        dual=any(v for _,v in items)
        cols=basis(a,d,dual)
        print("interval", (a,d))
        for col in cols:
            r,K,C,E,H,beta,delta=col
            print("  r =",r)
            if show:
                print("    K =",K," C =",C," E =",E)
                print("    H =",H," beta =",beta," delta =",delta)
        found[a,d]=cols
        for i,v in items:
            A,B,W,m=solve(a,d,cols,v,PARAMS[i-1][2])
            result[i]=(A,B,W,m)
            print("  (5.%d)%s"%(i,'*' if v else ' '),"A =",A," B =",B," pi*S =",W," m =",m)
        if all(v for _,v in items):
            # The unused ordinary branch, normalized to c=1.
            M=16*(1+a)*(1+d)/(d-a)
            b=2*(a+d+2*a*d)/(d-a)
            assert b>2 and M>8*(b+2)
            A,B,W,m=solve(a,d,cols,False,M)
            print("  Companion: b =",b," c = 1, M =",M," A =",A," B =",B," pi*S =",W," m =",m)
            result['extra']=(b,1,M,A,B,W,m)
    return result,found

def compare(result,found):
    from sun_zagier_verify import DATA,MULT,groups,EXTRA,EXTRA_M
    assert result['extra']==EXTRA+(EXTRA_M,)
    assert len(PARAMS)==len(DATA)==24 and len(found)==len(groups())
    for i,row in enumerate(DATA,1):
        A,B,W,m=result[i]
        assert PARAMS[i-1]==row[:3] and (A,B)==row[3:5] and S.simplify(W-row[5])==0
        assert m==MULT[i-1],(i,m,MULT[i-1])
    for _,(_,_,a,d,rows) in groups().items():
        actual=found[a,d]
        assert len(actual)==len(rows)
        for y,(r,K,C,e,_) in zip(actual,rows):
            assert all(S.cancel(x1-x2)==0 for x1,x2 in zip(y,(r,K,C,e*u))), (a,d,y,r)
    print("All 24 weights, right sides, multipliers 20 columns and the companion agree.")

if __name__=='__main__':
    results,found=search('--show' in sys.argv)
    if '--check' in sys.argv:
        compare(results,found)
