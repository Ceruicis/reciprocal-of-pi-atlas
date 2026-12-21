"""Exact certificates for Sun, Conjecture 5.1, its K companion, and the Wan-Zudilin example.

Run with Python 3.10+ and SymPy (do not use -O).
python sun_zagier_verify.py             # symbolic proof + independent sums
python sun_zagier_verify.py --exact     # skip the numerical check
python sun_zagier_verify.py --show      # print H, beta and delta as well

Numbers 1..24 refer to (5.1)..(5.24) of Sun, Electronic Research Archive
28 (2020), pp. 1315-1317. For (5.1) use lower index zero. Starting at one
subtracts exactly 1. No modular equations, external data or network required.
"""
from math import comb
import sys
import sympy as S

if not __debug__:
    raise RuntimeError("Run without -O: assertions check the identities.")

Q,rt,f=S.Rational,S.sqrt,S.factor
u,x,z=S.symbols('u x z')
# Input (b,c,M,A,B,W): sum (An+B) Z_n T_n(b,c) / M^n = W/pi.
DATA=[
 (1,1,32,5,1,8*(2+rt(5))/3),
 (1,16,-252,21,5,6*rt(7)),
 (1,-2,36,3,1,S.Integer(3)),
 (14,1,192,1,0,Q(8,3)),
 (14,1,-192,30,11,S.Integer(12)),
 (22,1,480,15,1,6*rt(10)),
 (26,1,-672,7,2,2*rt(21)/3),
 (34,1,1152,21,2,S.Integer(18)),
 (62,1,640,30,-7,S.Integer(160)),
 (98,1,-9600,195,34,S.Integer(80)),
 (106,1,11232,195,22,27*rt(13)),
 (142,1,-1440,42,17,33/rt(5)),
 (194,1,1792,2,-1,Q(56,3)),
 (194,1,-37632,1785,254,S.Integer(672)),
 (202,1,40800,210,23,15*rt(34)),
 (254,1,4608,210,-1,S.Integer(288)),
 (502,1,5600,21,-5,105/rt(2)),
 (1154,1,-36992,7410,1849,S.Integer(2992)),
 (1442,1,57760,1326,101,2014/rt(5)),
 (2498,1,20800,78,-131,S.Integer(2600)),
 (5474,1,-394272,62985,11363,7659*rt(10)),
 (6082,1,486720,358530,33883,S.Integer(176280)),
 (9602,1,78400,510,-1523,S.Integer(33320)),
 (10402,1,93600,570,-457,1590*rt(13))
]

# The ordinary branch of K gives one additional identity outside Sun's table.
EXTRA=(104042,1,878560,3705,-5918,36499*rt(5))
EXTRA_M=(-Q(51,52),Q(4294,39))

# Each curve is (r, K, C, E/u, J).  In E..K curve 1 supplies the
# reflected flux only; curve 2 supplies the ordinary flux only.
def groups():
    return {
        'A': ((1,),(),-Q(1,9),Q(3,5),[
            (5*(u+1)*(5*u-3)/16,Q(45,8),2,13*u-3,Q(15,2)),
            (-16*(u-1)*(5*u-3)/(9*u-7)**2,-45/(2*(9*u-7)),1,7*u+3,9*rt(5)/4)]),
        'B': ((2,),(),-Q(1,8),Q(1,8),[
            (-(u-1)*(8*u-1)/(4*u-1)**2,-64/(4*u-1),5,42*u,16)]),
        'C': ((3,),(),Q(0),Q(1,8),[
            (-16*u*(u+1)/(4*u+1)**2,-16/(4*u+1),1,-6,2*rt(2))]),
        'D': ((4,),(),Q(1,3),Q(1,2),[
            (3*(u-1)/2,Q(1,3),-Q(1,36),-(7*u-5)/9,0),
            (3*(u-1)*(3*u-1),Q(1,3),-Q(1,36),-(5*u-1)/18,-rt(2)/12)]),
        'E': ((9,),(5,6),Q(3,5),Q(2,3),[
            (-(3*u-1)**2,30,1,2*(11*u-9),-3*rt(10)),
            (5*(u-1)*(5*u-3),-30,1,2*(7*u-3),5*rt(6)/2)]),
        'F': ((13,),(7,8),Q(3,4),Q(7,9),[
            (4*(u-1)**3/(3*u-2)**2,72*(3*u-10)/(3*u-2),23,28*(17*u-15),-144),
            (16*(u-1)*(4*u-3),-72,1,4*(5*u-3),24*rt(7)/7)]),
        'G': ((17,),(12,16),Q(5,9),Q(9,16),[
            ((u-1)*(3*u-2)**2/(4*(2*u-1)**2),288*(2*u-7)/(2*u-1),47,
             140*(13*u-9),-576),
            (-7*(u+1)*(9*u-5)/(32*u-17)**2,-2016/(32*u-17),7,
             20*(7*u-3),96*rt(7)/7)]),
        'H': ((20,),(10,11),Q(12,13),Q(25,27),[
            (-(54*u**2-79*u+27)**2/(29*u-27)**2,702*(17*u-27)/(29*u-27),49,
             20*(53*u-51),-54*rt(13)),
            (52*(u-1)*(13*u-12),-702,1,8*(7*u-6),78*rt(3)/5)]),
        'I': ((23,),(14,15),Q(24,25),Q(49,51),[
            (-(2331*u**2-4371*u+2048)**2/(2025*u**2-4077*u+2048)**2,
             -2550*(513*u-512)/(2025*u**2-4077*u+2048),61,14*(101*u-99),-75*rt(34)/2),
            (100*(u-1)*(25*u-24),-2550,1,8*(13*u-12),50*rt(51)/7)]),
        'J': ((24,),(18,19),Q(4,5),Q(289,361),[
            (-(722*u**2-897*u+256)**2/(319*u-256)**2,3610*(353*u-512)/(319*u-256),
             287,156*(59*u-51),-722*rt(5)),
            (-288*(u+1)*(5*u-4)/(361*u-287)**2,-64980/(361*u-287),9,
             2*(189*u-136),361*rt(10)/12)]),
        'K': ((),(21,22),Q(9,10),Q(1369,1521),[
            (-(u+1)*(11232*u**2-20061*u+8957)**2/(10*(5832*u**2-10601*u+4817)**2),
             30420*(1944*u**2-14887*u+11919)/(5832*u**2-10601*u+4817),4767,
             1292*(119*u-111),-20280),
            (-608*(u+1)*(10*u-9)/(1521*u-1367)**2,-1155960/(1521*u-1367),
             19,2*(779*u-666),1521*rt(95)/38)])}


# Multipliers are rederived independently below.
MULT=[
 (Q(2,3),Q(8,9)),(1,),(1,),(1,-16),(-2,2),(-2,1),
 (-Q(1,36),Q(7,24)),(-Q(1,8),Q(7,8)),(-4,16),(-Q(4,9),Q(5,2)),
 (-Q(1,2),Q(5,2)),(-Q(11,240),Q(21,40)),(-Q(1,36),Q(7,6)),
 (-Q(16,5),Q(119,10)),(-Q(2,5),Q(7,5)),(-Q(1,2),Q(7,2)),
 (-Q(5,96),Q(21,16)),(-Q(44,19),Q(624,19)),(-Q(53,95),Q(624,95)),
 (-Q(20,9),50),(-Q(69,52),Q(2584,39)),(-Q(113,13),Q(5168,13)),
 (-Q(112,5),Q(1666,5)),(-Q(20,19),Q(636,19))]


def zero(v):
    if S.expand(S.together(v).as_numer_denom()[0])!=0:
        assert S.simplify(v)==0, f(v)


def kernel():
    # Zagier coefficients: the two constant terms and the recurrence
    a,b=0,1
    for n in range(21):
        s=sum(comb(n,j)*comb(2*j,j)*comb(2*n-2*j,n-j) for j in range(n+1))
        t=sum(comb(n,2*j)*comb(2*j,j)**2*4**(n-2*j) for j in range(n//2+1))
        assert b==s==t
        a,b=b,((12*n*(n+1)+4)*b-32*n*n*a)//(n+1)**2
    t,s,y,v=S.symbols("t s y v")
    # Derive the recurrence by pulling back (1-w)theta_w^2 F =
    # w theta_w F + w F/4, where w = 16y^2/(1-4y)^2.
    w=16*y*y/(1-4*y)**2
    F0,F1=S.symbols("F0 F1")
    F2=w*(F1+F0/4)/(1-w)
    def theta(g):
        return y*S.diff(g,y)+2/(1-4*y)*(S.diff(g,F0)*F1+S.diff(g,F1)*F2)
    phi=F0/(1-4*y)
    dphi=theta(phi)
    ddphi=theta(dphi)
    zero(ddphi-y*(12*ddphi+12*dphi+4*phi)+32*y*y*(ddphi+2*dphi+phi))
    # Elementary change x=t-s/t in the Landen integral.
    X=t-s/t
    zero((t*t+1)*(t*t+s*s)-t*t*(X**2+(1+s)**2))
    zero((t*X.diff(t))**2-(X**2+4*s))
    zero(1-4*s/(1+s)**2-((1-s)/(1+s))**2)
    # The linear-fractional moment identities used to move the endpoints.
    w=4*z*t/(1-4*z*t)
    zero((1-4*z*t)*(1-v*w)-(1-4*(1+v)*z*t))
    zero((1-8*z*t)*(1-v/(1-8*z*t))-(1-v-8*z*t))
    zero(2/(1+(1-8*y))-1/(1-4*y))
    zero((1-(1-8*y))/(1+(1-8*y))-4*y/(1-4*y))


def check_divergence():
    # Verify the identity before specialization. Differentiate the square
    # relation to eliminate H'. Other lowercase variables are independent.
    p, r, l, H, k, dp, dr, dl, dk = S.symbols("p r l H k dp dr dl dk")
    dH = H*(dr/r + dr/(r+1) + (dr+dl)/(r+l) - dp/p)/2
    beta = p*H*dr/(r*(r+1))
    U = p*(k+H/(x-r))
    V = beta*x*(x+1)/(x-r)
    Uu = sum(S.diff(U,v)*dv for v,dv in ((p,dp),(H,dH),(r,dr),(k,dk)))
    C2 = dp*k+2*p*dk-beta
    E = -p*k*dl+(p*H*dl+beta*l*(l-1))/(r+l)
    zero(2*Uu+2*S.diff(V,x)-U*(dp/p+dl/(x+l))
         - V*(1/x+1/(x+1)+1/(x+l))-C2-E/(x+l))


def interval_sign(poly,a,b,closed):
    # Positive variable v=(u-a)/(b-u). No root isolation is needed.
    y=S.Poly(poly,u)
    V=S.Symbol("V")
    coeffs=S.Poly(sum(c*(a+b*V)**i*(1+V)**(y.degree()-i)
                      for (i,),c in y.terms()),V).all_coeffs()
    signs={S.sign(c) for c in coeffs if c!=0}
    assert len(signs)==1 and signs<={-1,1}, (poly,coeffs)
    if closed:
        assert y.eval(a)!=0 and y.eval(b)!=0
    return signs.pop()


def regular(r,beta,H,K,a,b):
    for h in (r,beta,H,K):
        num,den=f(h).as_numer_denom()
        t=interval_sign(den,a,b,True)
        if h==r:
            assert interval_sign(num,a,b,False)==-t


def boundary(r,H,delta,L,a,b):
    P=(u-a)*(b-u)
    out=S.S.Zero
    for e,sgn in ((a,-1),(b,1)):
        if S.simplify(r.subs(u,e))!=0:
            continue
        speed=S.simplify(-r.diff(u).subs(u,e)/P.diff(u).subs(u,e))
        he=S.simplify(H.subs(u,e))
        assert speed>0 and he!=0 and delta>0
        zero(he**2*delta-speed*L.subs(u,e))
        out+=sgn*S.sign(he)/rt(delta)
    return S.simplify(out)


def column(a,b,L,row,reflect=False,show=False):
    r,k,c,e,J=map(S.sympify,row)
    P=(u-a)*(b-u)
    if reflect:
        L,r,k,c=1-L,f(-1-r),-k,-c
    beta=f(P.diff(u)*k+2*P*k.diff(u)-2*c)
    H=f(beta*r*(r+1)/(P*r.diff(u)))
    d=f(-r*(1+r)*(r+L)/(P*H**2))
    assert d.is_Rational and d!=0
    zero(r*(1+r)*(r+L)+d*P*H**2)
    zero(beta*r*(1+r)-P*H*r.diff(u))
    E=f(-P*k*L.diff(u)+(P*H*L.diff(u)+beta*L*(L-1))/(r+L))
    zero(E-e*u)
    regular(r,beta,H,k,a,b)
    value=boundary(r,H,d,L,a,b)
    if show:
        print("     r =",r," H =",H," beta =",beta," delta =",d," flux =",value)
    return c,E,value,d


def target(i,a,b,reflect):
    # Independently differentiate the endpoints and prefactor in z.
    b0,c,M,A,B,W=DATA[i-1] if i else EXTRA
    z0=Q(1,M)
    left,right=b0-2*rt(c),b0+2*rt(c)
    assert 8*(right if c>0 else rt(b0*b0-4*c))<abs(M)
    def end(t):
        if not reflect:
            return 4*z*t/(1-4*z*t)
        return 1-8*z*t if M>0 else 1/(1-8*z*t)
    U,V=end(left),end(right)
    if not reflect:
        R2=(1+U)*(1+V)
    else:
        R2=S.S.One if M>0 else U*V
    R2z=S.simplify(R2.subs(z,z0))
    R=rt(R2z)
    assert R2z>0
    C=S.simplify(B+(A*z*R2.diff(z)/(2*R2)).subs(z,z0))
    y=S.Symbol('y')
    w=U*(1-y)+V*y
    L=w*w if reflect else 1-w*w
    E=-A*z*L.diff(z)
    l0,r0=[S.simplify(S.expand_complex(t.subs(z,z0))) for t in (U,V)]
    def at_point(v,t):
        return S.cancel(v.subs(z,z0).subs(y,(t-l0)/(r0-l0)))
    if i==3:
        assert (a,b)==(0,Q(1,8)) and not reflect
        zero(l0+S.I*rt(2)/4)
        zero(r0-S.I*rt(2)/4)
        zero(at_point(L,S.I*u)-(1+u**2))
        even=S.simplify((at_point(E,S.I*u)+at_point(E,-S.I*u))/2)
        zero(even+6*u*u)
        return R,C,-6*u,W
    assert sorted([l0,r0])==[a,b]
    assert (-1<a<b<1) and (not reflect or a>0)
    zero(at_point(L,u)-(u*u if reflect else 1-u*u))
    val=at_point(E,u)
    if i==2:
        zero(val-42*u**2-21*u/32)
        assert a==-b
        val=(val+val.subs(u,-u))/2
    return R,C,f(val),W


def vec(c,e):
    return S.Matrix([c]+[S.expand(e).coeff(u,j) for j in (1,2)])


def verify_sun(show=False):
    seen=set()
    for label,(direct,dual,a,b,rows) in groups().items():
        L=1+u if label=="C" else 1-u*u
        for refl in ([False,True] if dual else [False]):
            cols=[]
            for j,row in enumerate(rows):
                c,e,flux,d=column(a,b,L,row,refl,show)
                active=(j==0) if refl else (j==1 if dual else True)
                zero(flux-(row[-1] if active else 0))
                if label=="D" and j==0:
                    assert d==-Q(9,4)
                if dual:
                    assert (d>0)==active
                cols.append((c,e,flux))
            mat=S.Matrix.hstack(*(vec(c,e) for c,e,_ in cols))
            for i in dual if refl else direct:
                assert i not in seen
                seen.add(i)
                R,C,E,W=target(i,a,b,refl)
                # This is an overdetermined rational linear system.
                m,free=mat.gauss_jordan_solve(vec(C,E))
                assert len(free)==0 and tuple(m)==MULT[i-1]
                zero(C-sum(v*t[0] for v,t in zip(m,cols)))
                zero(E-sum(v*t[1] for v,t in zip(m,cols)))
                final=S.simplify(R*sum(v*t[2] for v,t in zip(m,cols)))
                zero(final-W)
                print(f"(5.{i}) {label}{'*' if refl else ' '}: m={tuple(m)}, "
                      f"R={R}, pi*S={final}")
    assert seen==set(range(1,25))


def verify_extra():
    _,_,a,b,rows=groups()['K']
    R,C,E,W=target(0,a,b,False)
    cols=[column(a,b,1-u**2,row) for row in rows]
    first,second=cols
    v,w=EXTRA_M
    zero(16*(1+a)*(1+b)/(b-a)-EXTRA[2])
    zero(2*(a+b+2*a*b)/(b-a)-EXTRA[0])
    zero(C-v*first[0]-w*second[0])
    zero(E-v*first[1]-w*second[1])
    zero(R*(v*first[2]+w*second[2])-W)
    print("K companion: pi*S =",W)


def verify_wan():
    s=rt(6)
    alpha=(24-s)/(15*rt(2))
    q=(4-s)/(10*rt(3))
    t0,t1=-Q(1,3)+s/6,-Q(1,25)+3*s/50
    assert 0<t0<t1 and 8*t1<Q(43,50)
    zero(alpha*q-(t0+t1)/2)
    zero(q*q-t0*t1)
    a,b=(6*s-4)/25,(6*s+4)/25
    zero(a-4*t0/(1-4*t0))
    zero(b-4*t1/(1-4*t1))
    R=(3+2*s)/5
    zero(R**2-(1+a)*(1+b))
    lo,hi=S.expand(a/s),S.expand(b/s)
    P=S.expand((u-lo)*(hi-u))
    L=1-6*u**2
    w=s*u
    c0=(a-b)/(4*(1+b))
    e0=w*((a-b-1)*w+2*a+a*b)/(1+b)
    m0,m1=(58+12*s)/5,-75*(3+s)/64
    h1=(5*u-2)*(69*u**2-48*u+8)*(75*u**2-48*u+8)/(3*u-1)**3
    rows=[
        ((w-1)*(1+b),s*(w-1),s/(2*(1+b)),-(1+b)**2,c0,e0),
        (3*(5*u-2)**2*(75*u**2-36*u+4)/(16*(3*u-1)**2),h1,
         16*(23*u-6)/(5*(3*u-1)),Q(225,4096),-Q(512,375),-1024*u*(9*u-1)/125)]
    assert 0<lo<hi<Q(1,3)
    zero(75*u*u-36*u+4+75*P)
    total=0
    for (r,H,K,d,c,e),m in zip(rows,(m0,m1)):
        zero(r*(1+r)*(r+L)+d*P*H**2)
        # No pole in (lo,hi); 75u^2-36u+4=-75P, and w<1.
        beta=S.cancel(P*H*r.diff(u)/(r*(1+r)),extension=s)
        zero(P.diff(u)*K+2*P*K.diff(u)-beta-2*c)
        zero(-P*K*L.diff(u)+(P*H*L.diff(u)+beta*L*(L-1))/(r+L)-e)
        want=(b-w)/(1+b) if m==m0 else -32*(15*u-4)*(69*u**2-48*u+8)/(75*(3*u-1)**2)
        zero(beta-want)
        assert S.simplify(beta.as_numer_denom()[1].subs(u,lo))!=0
        assert S.simplify(beta.as_numer_denom()[1].subs(u,hi))!=0
        total+=m*boundary(r,H,d,L,lo,hi)
    zero(h1.subs(u,lo)-(-64+96*s)/5)
    zero(h1.subs(u,hi)-(-64-96*s)/5)
    zero(m0*c0+m1*rows[1][4]-(4-2*s+15*(a+b)/2))
    zero(m0*e0+m1*rows[1][5]-30*w*((1+a+b)*w-a*b))
    zero(R*total-6*(7+3*s))
    print("Wan-Zudilin: pi*S =",S.expand(R*total))


# Independent, rigorous checks of the original sums, using only integers.
# All endpoints in the following functions represent multiples of 1/SCALE.
from math import isqrt, log, ceil
from fractions import Fraction
SCALE=10**100


def atan_interval(q):
    p,n,v=q,0,0
    while True:
        a=SCALE//((2*n+1)*p)
        if not a:
            return v-n-1,v+n+1
        v+=(-1 if n%2 else 1)*a
        n+=1
        p*=q*q


def pi_interval():
    a,b=atan_interval(5)
    c,d=atan_interval(239)
    return (16*a-4*d,16*b-4*c)


def radical(p,q,d,r):
    # Enclose (p+q*sqrt(d))/r, even when p and q have opposite signs.
    assert r>0 and d>=0
    y=isqrt(d*(q*SCALE)**2)
    if q<0:
        y=-y-1
    return (p*SCALE+y)//r,(p*SCALE+y+1)//r+1


def check_interval(box,pi,W):
    # |pi*S-W| < 10^-80 by outward rational bounds.
    lo,hi=box
    assert 0<lo<=hi
    assert 0<pi[0]<=pi[1]
    assert W[0]<=W[1]
    lower=lo*pi[0]-W[1]*SCALE
    upper=hi*pi[1]-W[0]*SCALE
    assert -SCALE**2//10**80<lower<=upper<SCALE**2//10**80, (lower,upper)


def cutoff(rho,A,B):
    assert 0<rho<1
    n=ceil(235/(-log(float(rho))))
    tail=rho**n*(abs(A)*n+abs(B)+abs(A)*rho/(1-rho))/(1-rho)
    assert tail*10**86<1
    return n


def exact_coefficient(t,z,d):
    # Outward rounding after bounding three integers by their leading bits.
    # The sign is handled separately.
    if not t:
        return 0,0
    positive=(t>0)==(d>0)
    t,d=abs(t),abs(d)
    i,j,k=[max(0,h.bit_length()-380) for h in (t,z,d)]
    a,b,c=t>>i,z>>j,d>>k
    h=i+j-k
    scale=SCALE<<max(0,h)
    lo=scale*a*b//((c+(k>0))<<max(0,-h))
    hi=scale*(a+(i>0))*(b+(j>0))//(c<<max(0,-h))+1
    return (lo,hi) if positive else (-hi,-lo)


def sum_sun(i,pi):
    b,c,M,A,B,W=DATA[i-1] if i else EXTRA
    growth=b+2*isqrt(c) if c>=0 else isqrt(b*b-4*c)
    assert (c>=0 and (growth-b)**2==4*c) or (c<0 and growth**2==b*b-4*c)
    rho=Fraction(8*growth,abs(M))
    n=cutoff(rho,A,B)
    T0,Z0,T,Z,den=0,0,1,1,1
    lo=hi=0
    for j in range(n):
        if j<12:
            assert T==sum(comb(j,2*l)*comb(2*l,l)*b**(j-2*l)*c**l for l in range(1+j//2))
        v,w=exact_coefficient((A*j+B)*T,Z,den)
        lo+=v
        hi+=w
        den*=M
        t,r=divmod((2*j+1)*b*T-j*(b*b-4*c)*T0,j+1)
        assert r==0
        y,r=divmod((12*j*(j+1)+4)*Z-32*j*j*Z0,(j+1)**2)
        assert r==0
        T0,T,Z0,Z=T,t,Z,y
    pad=SCALE//10**86
    # Independently parse W as a rational constant plus a single radical.
    base,dpart=S.expand(W).as_coeff_Add()
    factor,rad=dpart.as_coeff_Mul()
    d=int(rad**2)
    assert S.sqrt(d)==rad
    right=radical(int(base.p*factor.q),int(factor.p*base.q),d,int(base.q*factor.q))
    check_interval((lo-pad,hi+pad),pi,right)
    label=f"(5.{i})" if i else "K companion"
    print(f"  {label} {n} terms, rho={rho}: OK")


def sum_wan(pi):
    # P_n(alpha) q^n = T_n(-28+17sqrt(6), (11-4sqrt(6))^2)/150^n.
    # Pairs encode integers in Z[sqrt(6)].
    def mul(a,b):
        return (a[0]*b[0]+6*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def lin(x,c,y,d):
        return (c*x[0]+d*y[0],c*x[1]+d*y[1])
    n=cutoff(Fraction(43,50),15,1)
    p,T0,T,Z0,Z=(0,0),(0,0),(1,0),0,1
    for j in range(n):
        p=lin(p,150,mul((15*j+4,-2),T),Z)
        nxt=lin(mul((-28,17),T),2*j+1,mul((1650,-600),T0),-j)
        assert all(x%(j+1)==0 for x in nxt)
        T0,T=T,tuple(a//(j+1) for a in nxt)
        nxt_z,rem=divmod((12*j*(j+1)+4)*Z-32*j*j*Z0,(j+1)**2)
        assert rem==0
        Z0,Z=Z,nxt_z
    lo,hi=radical(*p,6,150**(n-1))
    pad=SCALE//10**86
    check_interval((lo-pad,hi+pad),pi,radical(42,18,6,1))
    print(f"  Wan-Zudilin: {n} terms, rho <= 43/50: OK")


if __name__=="__main__":
    kernel()
    check_divergence()
    verify_sun("--show" in sys.argv)
    verify_extra()
    verify_wan()
    print("All algebraic checks passed.")
    if "--exact" not in sys.argv:
        pi=pi_interval()
        for i in range(1,25):
            sum_sun(i,pi)
        sum_sun(0,pi)
        sum_wan(pi)
        print("All independent bounds on |pi*S-W| are below 10^-80.")
