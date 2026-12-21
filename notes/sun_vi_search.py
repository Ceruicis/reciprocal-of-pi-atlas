"""Square certificates and a reproducible search for 16 cubic trinomial series.
Requires SymPy and mpmath. Run with python sun_vi_search.py (no -O).
The 16 parameter sets are isolated by integer polynomials and rational intervals.
All square and rank checks are exact. Intervals check signs and convergence.
"""
from itertools import combinations
import sympy as S
import mpmath as mp

u, a, b, d, y = S.symbols("u a b d y")
P = u*(1-u)
L = (1+a*u)*(1-b+b*u)
fac = S.factor
Q = S.Rational
rules = {}
columns = {}

def check(expr):
    if S.cancel(expr) != 0:
        raise ArithmeticError(fac(expr))

def register(label, rule, r, H, delta, k):
    """Compute the four entries C, [1,u,u^2]E of a square certificate."""
    ell = fac(L.subs(rule))
    check(r*(r+1)*(r+ell)+delta*P*H**2)
    beta = fac(P*H*S.diff(r,u)/(r*(r+1)))
    C = fac((P.diff(u)*k+2*P*S.diff(k,u)-beta)/2)
    E = fac(-P*k*ell.diff(u)+(P*H*ell.diff(u)+beta*ell*(ell-1))/(ell+r))
    assert not C.has(u) and S.Poly(E,u).degree() <= 2
    # After cancellation the beta denominator is constant in u or
    # supported on the denominator of r, which is nonzero on [0,1].
    den = beta.as_numer_denom()[1]
    assert S.degree(S.cancel(r.as_numer_denom()[1]/den).as_numer_denom()[1],u) == 0
    columns[label] = (C, *[fac(E.expand().coeff(u,j)) for j in range(3)], delta)
    rules[label] = rule

def certificates():
    register('U', {}, -1-a*u, 1+a*u, a*b, -Q(1,2))
    register('D', {b:(a-1)**2/(a+1)**2}, -u, (a-1)*u+2, a/(a+1)**2,(1-a)/2)
    register('N', {b:(a+1)/(2*a+1)}, -(a+1)*u,(a+1)*u-1, a*(a+1)/(2*a+1),-Q(1,2))
    register('M', {b:a-1}, -u*((a-1)*u-a+2),
             ((a-1)*u+1)*((a-1)*u-a+2), S.S(1), 1-a)
    register('T', {b:Q(1,4)}, (u-1)*(u+3)/4, (u+1)*(u+3), (a+1)/64, S.S(4))
    register('J', {a:3*b*(4-b)/(4*(1-b)**2)}, -(3*b*u-2*b+2)**2/(4*(1-b)**2),
             (3*b*u-4*b+4)*(3*b*u-2*b+2),3*b*b/(64*(1-b)**5),-4*(1-b)**2)
    register('K', {b:3*a*(a+4)/(4*(a+1)**2)}, -(3*a*u-a+2)**2/(4*(a+1)**2),
             (3*a*u-a+2)*(3*a*u+a+4),3*a*a/(64*(a+1)**5),-4*(a+1)**2)
    for label,aa,bb in [('W',(d+9)/(8*d),1/(d+1)**2),
                        ('V',(d+1)**2/(8*d*(d-1)),1/(d-1)**2)]:
        c = fac(1/bb-1)
        F, J = (u-1)*(u+c), (u+d)**2
        r = fac(4*F*J/(F-J)**2)
        if label=='W':
            D = (d-1)*u-2*d
            l = (d+3)*u+2*d
            k = (d+1)**2*(4*d**2+4*d+l)/(2*D)
            delta = 1/(2*d*(d+1)**5)
        else:
            D = (d**2-4*d-1)*u-2*d*(d-1)
            l = (d**3-3*d**2+11*d-1)*u+2*d*(d-1)*(d+5)
            k = (4*d**4-12*d**3-4*d**2+12*d+l)/(2*D)
            delta = 1/(2*d*(d-1)**3)
        H = (d+u)*(u+c)*l*(F+J)/D**3
        register(label,{a:aa,b:bb},r,H,delta,k)

# A W or V row uses d directly. For all other rows d denotes a.
# Intervals isolate real roots. The order is increasing convergence factor.
g = 11*d**2+102*d-9
p = 33*d**4+36*d**3-90*d**2+36*d+1
examples = [
    ('WK',g,-10,-9),
    ('WJ',d**3+14*d**2+30*d+18,-12,-11),
    ('VJ',d**2+4*d-9,-6,-5),
    ('V',d**2+5*d-4,-6,-5),
    ('VK',p,-3,-2),
    ('VJ',d**3-6*d**2+6*d-2,4,5),
    ('TK',2*d**2+10*d-1,0,1),
    ('DJ',9*d**2+2*d-3,0,1),
    ('D',2*d-1,0,1),
    ('DK',d**2-20*d+4,0,1),
    ('WD',7*d-18,2,3),
    ('VD',7*d**3-8*d**2+3*d+2,-1,0),
    ('N',2*d*d-1,0,1),
    ('VM',7*d**3-17*d**2+17*d+1,-1,0),
    ('VK',p,-1,0),
    ('WK',g,0,1),
]

def params(labels):
    first = rules[labels[0]]
    if labels[0] in 'WV':
        return first[a],first[b]
    return d,first[b].subs(a,d)

def special_columns(labels,aa,bb):
    return [[fac(t.subs({a:aa,b:bb})) for t in columns[name]] for name in 'U'+labels]

def determinant(cols):
    if len(cols)==2:
        (a0,a1),(b0,b1)=cols
        return a0*b1-b0*a1
    (a0,a1,a2),(b0,b1,b2),(c0,c1,c2)=cols
    return a0*(b1*c2-b2*c1)-a1*(b0*c2-b2*c0)+a2*(b0*c1-b1*c0)

def target(aa,bb,Y):
    z=(Y-1)/(Y+1)
    h=(bb-aa*Y*Y)/(bb+aa*Y*Y)
    w=z/((h*h-1)*(1+h*z))
    R2=(1+h*z)**2/(1-z*z)
    da=aa*(1-z+2*h*z)/(1+z)
    db=bb*(1+z+2*h*z)/(1-z)
    ell=z*(h+z)/(1-z*z)
    return h,w,R2,ell,[db,(aa-1)*db-(1-bb)*da,-aa*db-bb*da]

def solve(cols,targetvec,indices):
    mat=[[col[1+j] for j in indices] for col in cols]
    v=[targetvec[j] for j in indices]
    return [determinant(mat[:j]+[v]+mat[j+1:])/determinant(mat) for j in range(len(mat))]

def transverse(aa,bb,cols):
    # Clear y(b+ay^2) from the third column of the compatibility determinant.
    den,top=bb+aa*y**2,bb-aa*y**2
    da=aa*(den+(y-1)*top)
    db=bb*y*(y*den+(y-1)*top)
    E=[db,(aa-1)*db-(1-bb)*da,-aa*db-bb*da]
    return fac(determinant([v[1:4] for v in cols]+[E]))

def search_factors():
    """Substitute one curve into the next, or eliminate y for a single curve."""
    for labels in dict.fromkeys(item[0] for item in examples):
        aa,bb=params(labels)
        if len(labels)==2:
            atom,val=next(iter(rules[labels[1]].items()))
            narrow=(atom-val).subs({a:aa,b:bb})
        else:
            det=transverse(aa,bb,special_columns(labels,aa,bb))
            narrow=S.resultant(det.as_numer_denom()[0],aa*y*y+(aa*bb+bb-aa)*y-bb,y)
        print(labels,fac(narrow.as_numer_denom()[0]))

def exact_rank(labels,g,aa,bb,cols):
    field=S.Poly(g,d,domain=S.QQ)
    assert field.is_irreducible
    def vanishes(q):
        n,z=S.cancel(q).as_numer_denom()
        assert not S.Poly(z,d,domain=S.QQ).rem(field).is_zero
        return S.Poly(n,d,domain=S.QQ).rem(field).is_zero
    for name in labels:
        for var,value in rules[name].items():
            assert vanishes((var-value).subs({a:aa,b:bb}))
    if len(cols)==2:
        det=transverse(aa,bb,cols)
        if labels=='N':
            assert vanishes(det.subs(y,bb))
            assert vanishes(aa*bb**2+(aa*bb+bb-aa)*bb-bb)
        else:
            rem=S.rem(det.as_numer_denom()[0],aa*y*y+(aa*bb+bb-aa)*y-bb,y)
            assert all(vanishes(c) for c in S.Poly(rem,y).all_coeffs())
    for rows in combinations(range(3),len(cols)):
        if not vanishes(determinant([[v[j+1] for j in rows] for v in cols])):
            return rows
    raise ValueError('Rank deficiency')

def at(q,t):
    def horner(poly):
        val=t*0
        for coef in S.Poly(poly,d,domain=S.QQ).all_coeffs():
            val=val*t+int(coef.p)/((t*0+1)*int(coef.q))
        return val
    n,den=S.cancel(q).as_numer_denom()
    return horner(n)/horner(den)

def values(labels,rows,aa,bb,cols,t,ctx):
    A,B=at(aa,t),at(bb,t)
    z0=A*B+B-A
    Y=(ctx.sqrt(z0**2+4*A*B)-z0)/(2*A)
    h,w,R2,ell,E=target(A,B,Y)
    data=[[at(v,t) for v in col] for col in cols]
    assert A>0 and B>0 and B<1 and Y>0 and Y<1
    sol=solve(data,E,rows)
    cnst=sum(k*col[0] for k,col in zip(sol,data))-ell
    # The flux is (end minus start) minus jumps at internal double zeros.
    # For V with -1<d<0 the signed count is +1-2=-1.
    jump={'U':0,'N':1,'D':-1,'J':0,'K':-2 if A>2 else 0,
          'M':-1,'T':1,'W':1 if t<0 else -1,'V':-1}
    if 'K' in labels: assert A>2 or A<2
    if 'W' in labels: assert t < -9 or t > 0
    if 'V' in labels: assert t < -1 or (-1<t and t<0) or t>2
    assert all(col[4]>0 for col in data)
    rhs=ctx.sqrt(R2)*sum(k*jump[r]/ctx.sqrt(col[4]) for r,k,col in zip('U'+labels,sol,data))
    return h,w,cnst,rhs,w*(1+abs(h))**3

def run():
    certificates()
    mp.mp.dps=85
    mp.iv.dps=65
    previous=0
    for i,(labels,g,lo,hi) in enumerate(examples,1):
        poly=S.Poly(g,d)
        assert poly.count_roots(lo,hi)==1
        left,right=poly.refine_root(lo,hi,eps=Q(1,10**105))
        aa,bb=params(labels)
        cols=special_columns(labels,aa,bb)
        indices=exact_rank(labels,g,aa,bb,cols)
        def iv(q):
            return mp.iv.mpf(int(q.p))/int(q.q)
        t=mp.iv.mpf([iv(left).a,iv(right).b])
        hi0,wi,Bi,Ci,rhoi=values(labels,indices,aa,bb,cols,t,mp.iv)
        assert -1<hi0 and hi0<1 and wi>0 and Bi>0 and Ci>0
        assert previous<rhoi and rhoi<1
        previous=rhoi
        tm=mp.mpf(int(left.p))/int(left.q)
        h,w,B,C,rho=values(labels,indices,aa,bb,cols,tm,mp.mp)
        # Independent check from the original integer-index trinomial recurrence.
        old,cur,total=mp.mpf(0),mp.mpf(1),mp.mpf(0)
        for n in range(1+int(-90/mp.log10(rho))):
            total+=(n+B)*w**n*cur**3
            old,cur=cur,((2*n+1)*h*cur-n*(h*h-1)*old)/(n+1)
        err=abs(total*mp.pi-C)
        assert err<mp.mpf('1e-69'),(i,err)
        print('%2d'%i,labels,*[mp.nstr(x,12) for x in (h,w,B,C,rho)],'error',mp.nstr(err,3))
        if i in [1,9,11,13]: check_highlight(i,labels,indices,aa,bb,cols)

def check_highlight(i,labels,indices,aa,bb,cols):
    """Reduce the four expanded identities in their real quadratic fields."""
    j={1:3,9:3,11:37,13:2}[i]
    q=S.sqrt(j)
    if i==1:
        t,Y=(-51-30*q)/11,(13+4*q)/20
        scale,base,A,B=(330,1/(12288*(612630+350353*q)),21450,4885-1296*q)
        rhs2=32*(101085+81709*q)**2/165**2
        b0=54+64*q
    elif i==9:
        t,Y=Q(1,2),(1+q)/3
        scale,base,A,B=(-2*q,(19-11*q)/32,6,3-q)
        rhs2=3*(19+11*q)/8
        b0=2
    elif i==11:
        t,Y=Q(18,7),4*(22+5*q)/225
        scale,base,A,B=(-10*q,-1/(1557616+256360*q),150,75-7*q)
        rhs2=43**2*(194702+32045*q)/296**2
        b0=44
    else:
        t,Y=q/2,q/2
        scale,base,A,B=(6,(3*q-4)/256,6,3-q)
        rhs2=4*(4+3*q)
        b0=2
    g,lo,hi=examples[i-1][1:]
    assert lo<t and t<hi and Y>0
    check(g.subs(d,t))
    def simp(v):
        return S.expand(S.radsimp(S.cancel(v)))
    al,bt=[simp(z.subs(d,t)) for z in (aa,bb)]
    check(al*Y**2+(al*bt+bt-al)*Y-bt)
    h,w,R2,ell,E=target(al,bt,Y)
    data=[[simp(v.subs(d,t)) for v in col] for col in cols]
    co=[simp(t0) for t0 in solve(data,[simp(v) for v in E],indices)]
    check(simp(h)*scale-b0)
    check(simp(w)-base*scale**3)
    check((sum(v[0]*s for v,s in zip(data,co))-simp(ell))*A-B)
    flux=[(s,{'N':1,'D':-1,'W':1 if t<0 else -1}[name],v[4])
          for name,s,v in zip('U'+labels,co,data) if name in 'NDW']
    if len(flux)==1:
        val=flux[0][0]**2/flux[0][2]
    else:
        val=sum(s*m/S.sqrt(delta) for s,m,delta in flux)**2
    check(simp(simp(R2)*A*A*val-rhs2))

if __name__=='__main__':
    import sys
    if '--search' in sys.argv:
        certificates()
        search_factors()
    else:
        run()
