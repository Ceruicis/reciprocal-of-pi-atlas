"""Exact checks for Z.-W. Sun, Conjecture 7.1, (7.1)-(7.12),
and the Wan-Zudilin evaluation in the appendix.

Run: python sun_gn_verify.py with Python >= 3.10 and SymPy 1.14.
No data files, floating point arithmetic, or network access required.
See sun_gn_zh.md for the proof, in particular the convergence of (7.1).
"""
from math import comb
from sympy import QQ as q
from sympy.polys.fields import field

F,u=field("u",q)
# m,c,M,A,B,W^2. In every row W is positive.
DATA = [
    (7,-8,-81,8,3,3*q(9,4)**2),
    (31,-32,-1089,4,1,q(33,16)**2),
    (52,1,540,7,-1,3*30**2),
    (65,64,3969,20,3,3*q(63,8)**2),
    (178,1,-1980,280,93,33*20**2),
    (502,1,12600,176,15,42*25**2),
    (970,1,13068,560,-23,3*693**2),
    (2158,1,105840,12880,1353,3*4410**2),
    (2252,1,-101430,299,59,115*q(735,64)**2),
    (4048,1,-53550,385,118,17*q(2415,64)**2),
    (10582,1,114264,385,-114,3*q(15939,16)**2),
    (17498,1,510300,16016,1273,3*q(14175,2)**2),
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
    lift3(lambda t: -(t+48)*(t+80)/3840),
    lambda t: (1-10*t)/(27*t**2),
    lift3(lambda t: -(9*t+40)*(16*t+65)**2/(80*(t+5)**2*(5*t+22))),
    lambda t: -8*(1081*t-352)**2/(27*(121*t-40)*(121*t-32)**2),
    lambda t: (16-25*t)/(8*(8*t-5)**2),
    lift6(lambda t: -(49*t-40)*(81*t-65)**2/(240*(6*t-5)**2*(60*t-49))),
    lift6(lambda t: 3*(5*t-6)*(211*t-256)**2/(2*(686*t**2-1463*t+768)**2)),
    lift6(lambda t: 6*(1063*t-1792)**2/(7*(25*t-42)*(175*t-256)**2)),
    lambda t: -(49*t-40)/(16*(16*t-13)**2),
    lift3(lambda t: -32*(121*t+1400)/(7*(7*t+80)**2)),
]
NEG = [
    F(-3)/2,
    F(-9)/8,
    -(49*u-40)/(9*(9*u-8)),
    F(-15)/16,
    -(49*u+32)/(12*(3*u+2)),
    -(121*u-40)/(48*(3*u-1)),
    -(25*u-16)*(25*u-9)**2/(144*(14*u-9)),
    -(529*u-88)/(96*(6*u-1)),
    -4*(144*u+25)/(23*(23*u+4)),
    -4*(16*u+9)*(64*u+17)**2/(153*(121*u+68)),
    -(49*u-40)*(81*u-65)**2/(240*(6*u-5)**2*(60*u-49)),
    -(169*u-48)*(169*u-25)**2/(1200*(88*u-25)),
]

# p_+, -delta_-, k with C^2 delta_+=k^2.
CERT = [
    (2*(u**2-1),q(1,9),2),
    ((15*u**2-4*u-2)/18,q(4,9),2),
    (40*(21*u**2+20*u-32)/441,q(4,441),2),
    ((35*u**2+12*u-2)/10,q(4,225),1),
    (40*(217*u**2-63*u-136)/147,q(1,15876),2),
    (5*(2222*u**2+1311*u-680)/363,q(1,17424),1),
    (3*(1925*u**2+1609*u-1824)/50,q(1,453600),1),
    (35*(56649*u**2+21749*u-5192)/1058,q(1,73205136),2),
    (35*(582084*u**2-159673*u-45320)/423936,q(64,1718721),2),
    (161*(118052*u**2-36671*u-57936)/247808,q(64,2240073),2),
    (11*(16905*u**2+15689*u-24080)/2240,q(16,10595025),1),
    (315*(118547*u**2+63771*u-27680)/14872,q(1,160617600),1),
]

# Franel parameters b,d,N,L,J and multipliers p^g_+ / p^f_+, p^g_- / p^f_-.
# No Franel evaluation is required in the proof of the twelve identities.
FRANEL = [
    (4,-2,-48,3,1,q(9,4),3),
    (8,-2,-288,99,23,q(1,26),q(1,24)),
    (47,1,441,45,-2,q(4,23),q(1,6)),
    (8,1,480,105,17,q(9,46),q(3,16)),
    (194,1,-2352,165,46,q(3,2),q(18,11)),
    (482,1,11616,42,5,q(75,17),q(30,7)),
    (898,1,11200,990,31,q(21,34),q(3,5)),
    (2114,1,101568,90,11,147,q(434,3)),
    (2302,1,-105984,94185,17014,q(7,2272),q(19,6048)),
    (4354,1,-61952,5355,1381,q(23,352),q(11,160)),
    (9602,1,94080,2277,-412,q(3,16),q(31,168)),
    (16898,1,475904,210,23,q(4455,56),q(1485,19)),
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


def val(z, t):
    return z.numer(t)/z.denom(t)


def check_lifts():
    """Both polynomial identities for the curve transformations hold over the two-variable field."""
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

def franel_table(N):
    return [sum(comb(n,j)**3 for j in range(n+1)) for n in range(N)]

def enclosure(m,c,M,A,B,W2,D,E,f):
    # Endpoints after the binomial transformation: a,b are roots of D.
    # a+b=2h, ab=l. R[n] is the moment of the arcsine measure.
    l, twoh = val(D,0), -val(D.diff(u),0)
    h = twoh/2
    assert D == u**2 - twoh*u + l
    rho = q(8,9)
    if c < 0:
        assert h*h < l <= rho**2 and 81*(m*m-4*c)<=M*M
    else:
        assert abs(h) < rho and 0<h*h-l<=(rho-abs(h))**2
        assert (abs(M)-9*m)>0 and (abs(M)-9*m)**2>324*c
    C2=E*W2
    assert 0<A and A*A<9*C2 and B*B<C2
    nmax=len(f)
    R=[q(1),h]
    for n in range(1,nmax):
        R.append(((2*n+1)*h*R[n]-n*l*R[n-1])/(n+1))
    L=sum(q(fn,8**n)*((A*n+B)*R[n]+q(A*(n+1),8)*R[n+1])
          for n,fn in enumerate(f))
    assert L>0 and q(9,100)*C2<L**2<q(1,9)*C2
    assert 36*(nmax+9)*rho**nmax < q(1,100)
    return L**2/C2

def wan_zudilin(f):
    """Appendix. Check (15) with cleared denominators over Q(sqrt(3)).
    The equation (13) and contour argument are identical to the main proof.
    """
    from sympy import sqrt
    from sympy.polys.rings import ring
    K = q.algebraic_field(sqrt(3))
    R, u = ring("u",K)
    t = R(K.from_sympy(sqrt(3)))

    def div(x,n):
        return x*K.convert(q(1,n))

    def pos(x):
        # Exact sign of a constant a+b*sqrt(3).
        assert x.degree() <= 0
        v = x.get((0,),K.zero).to_list()
        a = v[-1] if v else q(0)
        b = v[-2] if len(v)>1 else q(0)
        if a*b >= 0:
            return a+b > 0
        return (a>0) == (a*a>3*b*b)

    a,b = div(4+36*t,121),12*t-20
    pa,pb = 3*t-5,1-div(t,3)
    A,B,W = 22,7-3*t,div(9*(9+4*t),2)
    z1,z2 = div(t,27),div(2-t,3)
    assert z1*z2 == div(2*t-3,81)
    assert z1+z2 == div(2*(9-4*t),27)
    assert (9-4*t)**2 == (14*t-15)*(2*t-3) and pos(9-4*t)
    assert (1-z1)*a == 8*z1 and (1-z2)*b == 8*z2
    assert (8+a)*pb == 8*(1-a) and (8+b)*pa == 8*(1-b)
    assert all(pos(x) for x in (z1,z2-z1,1-9*z2,a,b-a,8-9*b))
    E = (1-z1)*(1-z2)
    C2 = E*W**2
    D = (u-a)*(u-b)
    total = B*D+A*(1+div(u,8))*(div(u*D.diff(u),2)-D)
    # Check the two low-degree curves before the change of variable.
    D0 = (u-pa)*(u-pb)
    s0 = -div(t,2)
    r0 = (u-1)*(u-pa)*(div(5+3*t,2))
    assert pa*div(5+3*t,2) == R.one
    assert s0*(s0**2+(2-u-div(u**2,4))*s0+1-u) == -div(3*D0,16)
    assert r0*(r0**2+(2-u-div(u**2,4))*r0+1-u) == (63+div(291*t,8))*D0*(u-1)**2*(u+4-div(8*t,3))**2
    assert (8+a)*(8+b)*(8-8*u-pa*(8+u))*(8-8*u-pb*(8+u)) == 72**2*D
    p,den = u+8,u-1

    def lift(N,V):
        # T6 of a curve whose value at -8*den/p is N/V.
        y = p**2*N**2+(2*p**2+8*p*den-16*den**2)*N*V+(p**2+8*p*den)*V**2
        v = 16*den**2*N*V
        return -y*(den*y+(den-p)*v)**2,27*v*(y+v)**2

    rp = lift(-t,2*R.one)
    rm = lift((-8*den-p)*(-8*den-pa*p),pa*p**2)

    def diff(x):
        return x.diff(u)

    def check(N,V,weight,delta_times_C2):
        # y=N/V, Q(y,u)=T/V^2. J/H and G/(2H) are j,g.
        h,L = 1-div(u,2)-div(u**2,8),1-u
        hp,Lp = diff(h),diff(L)
        T = N**2+2*h*N*V+L*V**2
        h0 = 2*L*hp-h*Lp
        U = N*T*V
        w = (diff(N)*V-N*diff(V))*T
        e = diff(T)*N-2*diff(N)*T
        ell = (N+2*h*V)*e+2*h*w-2*hp*U
        J = L*e*V-h*ell
        G = Lp*e*V-2*hp*ell
        H = U*h0
        assert H and w
        assert 2*hp*J-h*G == h0*e*V and Lp*J-L*G == h0*ell
        Z = diff(N)*T*V+N*diff(T)*V-3*N*T*diff(V)
        psi = 4*(diff(J)*H-J*diff(H))+2*J*Z*h0-G*H
        # psi/(4*H^2) is Psi. Check the complete polynomial identity (15).
        assert psi and C2*D**3*N*T*psi**2 == 16*V**3*H**4*weight**2*delta_times_C2

    pp = div(6*(13*t-12),11)*(u**2+div(8*t-4,11)*u+div(128-80*t,11))
    check(*rp, pp, 4)
    check(*rm, total-pp, -81-54*t)
    assert pos(9*C2-A*A) and pos(C2-B*B)
    d,e = div(a+b,2),a*b
    R0,R1 = R.one,d
    z = R.zero
    for n,fn in enumerate(f):
        z += div(fn*((A*n+B)*R0+div(A*(n+1)*R1,8)),8**n)
        R0,R1 = R1,div((2*n+1)*d*R1-n*e*R0,n+1)
    assert pos(z) and pos(100*z**2-9*C2) and pos(C2-9*z**2)
    print("Wan-Zudilin  OK    k=2    3/10 < L_128/C < 1/3",flush=True)

def main():
    if not __debug__:
        raise RuntimeError("Run without -O. The exact checks use assertions.")
    check_lifts()
    f = franel_table(128)
    assert len(DATA) == len(POS) == len(NEG) == len(CERT) == len(FRANEL) == 12
    c_squared = (18,q(9,2),2205,180,15680,24200,1234800,55989360,
                 q(253575,16),q(448063,16),q(39220335,16),140540400)
    for i, (m,c,M,A,B,W2) in enumerate(DATA, 1):
        E = q((M-m)**2-4*c,M**2)
        D = (((M-m)*u-8*m)**2-4*c*(u+8)**2)/((M-m)**2-4*c)
        assert E > 0 and W2 > 0 and E*W2 == c_squared[i-1]
        H = u*D.diff(u)/2-D
        P = B*D + A*(1+u/8)*H
        h = A*u*(1+u/8)
        assert P == (B+A*u/8-h.diff(u))*D + h*D.diff(u)/2
        rp, rm = POS[i-1](u), NEG[i-1]
        pp, dm, k = CERT[i-1]
        pm = P-pp
        assert rp != rm and rp.diff(u) and (rm.diff(u) or val(rm,0) < 0)
        assert k in (1,2) and dm > 0
        K, J, G, T = certificate(D,rp,pp,F(k*k)/(E*W2))
        Km,Jm,Gm,Tm = certificate(D,rm,pm,-dm)
        if i==4:
            assert D==(u-q(1,10))*(u-q(1,6)) and E*W2==180
            assert K/D == 10*(21*u**2-14*u+2)/(27*u**3)
            assert Km/D == F(-225)/64
            assert (h+J+Jm)/D == 5*(3*u+16)/(4*u)
            assert G+Gm == (15*u**3-42*u**2+32*u-4)/(6*u**2)
            assert T == K*rp.diff(u)/rp and not Tm
            assert val(K/D,q(1,10))>0
        # An independent rational enclosure eliminates all but one
        # possible multiple of W/(2*pi). No floating point is used.
        enclosure(m,c,M,A,B,W2,D,E,f)
        b,d,N,L,R,alpha,beta = FRANEL[i-1]
        assert D == (u-q(8*b,N))**2-q(256*d,N*N)
        assert R*D + L*H == pp/alpha + pm/beta
        print(f"(7.{i})  OK    k={k}    C^2={E*W2}    3/10 < L_128/C < 1/3",flush=True)
    print("All twelve pairs, weights, bounds, and Franel transfers verified.")
    wan_zudilin(f)

if __name__ == "__main__":
    main()
