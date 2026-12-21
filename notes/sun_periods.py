"""Exact certificates for Sun, arXiv:1102.5649 section 3 (v47).
Use Python 3, python-flint and sympy. See sun_periods_zh.md."""
from sun_curves import *
from flint import arb
from math import isqrt
import sympy as sp
from sympy import sqrt
from functools import cache
import json
fl.ctx.prec=768
data=[
('I3',2,194,1,4096,-1,30,'80'),('I4',2,62,1,4096,5,42,'16*sqrt(3)'),
('II1',3,18,6,972,2,15,'45*sqrt(3)/4'),('II2',3,10,1,1000,12,91,'75*sqrt(3)/2'),('II3',3,198,1,18**3,-4,15,'135*sqrt(3)/2'),('II4',3,970,1,30**3,-41,42,'525*sqrt(3)'),('II5',3,730,729,30**3,1,18,'25*sqrt(3)'),('II6',3,102,1,102**3,559,6930,'1445*sqrt(6)/2'),('II7',3,198,1,198**3,15724,222105,'114345*sqrt(3)/4'),('II8',3,39202,1,102**3,-3967,390,'56355*sqrt(3)'),('II9',3,287298,1,198**3,-7157,210,'114345*sqrt(3)'),
('III1',4,52,1,66**2,2,85,'33*sqrt(33)'),('III3',4,98,1,112**2,3,40,'70*sqrt(21)/9'),('III4',4,257,256,264**2,9,80,'11*sqrt(66)/2'),
('III6',4,322,1,336**2,71,760,'126*sqrt(7)'),('III7',4,1442,1,336**2,-1,10,'7*sqrt(210)/4'),
('III8',4,898,1,912**2,69,770,'95*sqrt(114)/4'),('III9',4,12098,1,912**2,-139,280,'95*sqrt(399)'),
('III10',4,10402,1,10416**2,6011,84370,'3689*sqrt(434)/4'),('III11',4,1684802,1,10416**2,-50087,8840,'7378*sqrt(8463)'),
('III12',4,39202,1,39216**2,732103,11657240,'80883*sqrt(817)'),('III13',4,23990402,1,39216**2,-58871,3080,'17974*sqrt(2451)')]

orders=[(5,3),(3,5),(2,2),(2,3),(5,2),(7,2),(3,2),(2,13),(2,17),(13,2),(17,2),(3,2),(3,3),(2,3),(3,5),(5,3),(3,7),(7,3),(3,13),(13,3),(3,17),(17,3)]
@cache
def curve(d,N):
    P=ctx.from_dict({(i,j):v for i,j,v in json.loads((root/f'p{d}_{N}.json').read_text())})
    check(P,d,N)
    def diff(i,j):
        p=P
        for _ in range(i):p=p.derivative(0)
        for _ in range(j):p=p.derivative(1)
        return [(int(a),int(b),int(c)) for (a,b),c in p.to_dict().items()]
    return [diff(*pair) for pair in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
def g(x):return x*(1-x)
def isolate(d,N,x,t,px):
    a=arb(1)/d
    def ratio(z):
        inv=z>arb("0.55")
        u=1-z if inv else z
        assert 0<u<arb("0.56")
        w=arb(1)
        f=h=arb(0)
        l=(K[d]/u).log()
        init=l
        for j in range(500):
            f+=w
            h+=w*l
            l+=arb(2)/(j+1)-1/(a+j)-1/(1-a+j)
            w*=u*(a+j)*(1-a+j)/(j+1)**2
        tail=arb(0,w/(1-u))
        r=a.sin_pi()/arb.pi()*(h+init*tail)/(f+tail)
        return 1/r if inv else r
    assert 0<x<t and t<1
    e=arb(2)**-350
    I=x+arb(0,e)
    assert 0<I<1
    assert not (0 in sum(v*I**i*t**j for i,j,v in px))
    assert ratio(x-e)>N*ratio(t)>ratio(x+e)
def tau(d,N,x,t,Xa,Ta):
    polys=curve(d,N)
    if isinstance(Xa,arb):isolate(d,N,Xa,Ta,polys[1])
    xx=[x**k for k in range(1+max(i for i,j,a in polys[0]))]
    tt=[t**k for k in range(1+max(j for i,j,a in polys[0]))]
    p,px,py,pxx,pxy,pyy=[sum(xx[i]*tt[j]*a for i,j,a in terms) for terms in polys]
    assert not p
    r=-py/px
    rr=-(pyy+2*pxy*r+pxx*r*r)/px
    u=g(t)*r/g(x)
    h=(g(t)*rr/r+1-2*t-u*(1-2*x))/2
    return u,h
# Seven points requiring continuation off (0,1).
extra=[('I1',2,1,16,-256,7,30,'24'),('I2',2,34,1,-1024,7,30,'12'),('II10',3,26,729,24**3,7,45,'8*(3*sqrt(3)+sqrt(15))/3'),('II11',3,70,3645,-5400,2,9,'(15*sqrt(3)+sqrt(15))/6'),('II12',3,40,1458,-13500,11,63,'25*(3*sqrt(3)+4*sqrt(6))/12'),('III2',4,110,1,-96**2,5,28,'3*sqrt(6)'),('III5',4,7,4096,-168**2,13,80,'(14*sqrt(210)+21*sqrt(42))/8')]
extra_orders=[(1,2),(3,7),(1,3),(1,2),(1,3),(3,5),(1,2)]

from flint import acb
from math import comb
@cache
def disk(d):
    # Uniform bounds for delta=H/F, used to justify the continuation paths.
    a=arb(1)/d
    for radius,bound in [('0.5','0.55'),('0.77','1.5')]:
        z=arb(radius)
        w=arb(1)
        f=h=l=arb(0)
        for j in range(140):
            f+=w
            h+=w*l
            l+=1/(a+j)+1/(1-a+j)-arb(2)/(j+1)
            w*=z*(a+j)*(1-a+j)/(j+1)**2
        err=w/(1-z)
        assert 2-f-err>0 and (h+5*err)/(2-f-err)<arb(bound)
    assert arb('0.5')*(-arb('0.55')).exp()>arb('0.28')
    assert arb('0.5')*arb('0.55').exp()<1
    assert (arb('0.77')*arb('1.5').exp())**3/K[d]**2<arb('0.28')
    N={2:7,3:15,4:5}[d]
    lo=(arb(K[d])/arb('0.77')).log()-arb('1.5')
    hi=(arb(K[d])/arb('0.46')).log()+arb('1.5')
    assert lo>0
    for L in [lo,hi]:
        W=N*arb.pi()**2/a.sin_pi()**2*L/(L**2+(arb.pi()+arb('1.5'))**2)
        assert K[d]*(-W).exp()<arb('0.28')

def values(d,z):
    # Returns K*q(z), its derivative, and log(1/q(z)).
    a=arb(1)/d
    assert 0<abs(z)<arb('0.77')
    w=acb(1)
    f=h=acb(0)
    l=arb(0)
    for j in range(1000):
        f+=w
        h+=w*l
        l+=1/(a+j)+1/(1-a+j)-arb(2)/(j+1)
        w*=z*(a+j)*(1-a+j)/(j+1)**2
    err=arb(0,abs(w)/(1-abs(z)))
    box=acb(err,err)
    f+=box
    delta=(h+5*box)/f
    w=z*delta.exp()
    return w,w/(g(z)*f*f),arb(K[d]).log()-z.log()-delta

def isolate_extra(d,m,N,x,y):
    disk(d)
    a=arb(1)/d
    assert abs(x)<arb("0.27")
    wx,dx,_=values(d,x)
    wy,_,ell=values(d,y)
    if m==1:
        assert abs(y)<arb("0.27") and abs(wy)<arb("0.26") and ell.real>0
        root3=acb(-1,-arb(3).sqrt())/2
        first=wy*(root3 if d==3 else -1)
    else:
        assert m in (3,7) and y.imag.is_zero() and arb('0.46') < -y.real < arb('0.77')
        assert N=={2:7,3:15,4:5}[d]
        assert ell.real>0 and ell.imag<0
        first=wy**m/K[d]**(m-1)
    second=K[d]*(-N*arb.pi()**2/(a.sin_pi()**2*ell)).exp()
    # The inverse image of either value is in |X-x|<2^(-150).
    assert abs(dx)>arb("0.01")
    eps=arb(2)**-150
    J=arb(0,eps)
    for t,order,w,idx in [(y,m,first,1),(1-y,N,second,3 if m>1 else 1)]:
        assert abs(w)<arb("0.28") and abs(wx-w)<arb(2)**-180
        # P_X for simple roots, P_XX for double roots.
        poly=curve(d,order)[idx]
        assert not (0 in sum(c*(x+acb(J,J))**i*t**j for i,j,c in poly))

def node(d,N,x,t,F):
    poly=curve(d,N)[0]
    def p(k,l):
        return sum(comb(i,k)*comb(j,l)*a*x**(i-k)*t**(j-l)
                   for i,j,a in poly if i>=k and j>=l)
    assert not p(0,0) and not p(1,0) and not p(0,1)
    a,b,c=p(2,0),p(1,1),p(0,2)
    D=F.to_sympy(b*b-4*a*c)
    assert D.is_Rational and D<0
    positive=sp.simplify(F.to_sympy(a)).is_positive
    assert positive is not None
    # x'(1-y) has positive imaginary part, since r(y)=a-i*sigma with a>0.
    r=(-b+(1 if positive else -1)*F.from_sympy(sp.sqrt(D)))/(2*a)
    assert not (a*r*r+b*r+c)
    rr=-2*sum(p(i,3-i)*r**i for i in range(4))/(2*a*r+b)
    u=g(t)*r/g(x)
    return u,(g(t)*rr/r+1-2*t-u*(1-2*x))/2

def sign_extra(row):
    # Rigorous lower bound using the original series.
    name,d,b,c,M,A,B,C=row
    z=arb(K[d])/M
    q=abs(z)*(b+2*arb(c).sqrt())
    a=arb(1)/d
    nterms=600
    last,T=0,1
    S,w=arb(0),arb(1)
    for j in range(nterms):
        S+=(A+B*j)*T*w
        last,T=T,((2*j+1)*b*T-j*(b*b-4*c)*last)//(j+1)
        w*=z*(j+a)*(j+1-a)/(j+1)**2
    assert S>q**nterms*((A+B*nterms)/(1-q)+B*q/(1-q)**2)

def run(row,order):
    name,d,b,c,M,A,B,C=row
    m,N=order
    special=row in extra
    assert (b+2*arb(c).sqrt())*K[d]<abs(M)
    def points(num,sq):
        z=num(K[d])/M
        delta=sq(num(b*b-4*c))*z
        R=sq(1-2*b*z+delta**2)
        return (1-R-delta)/2,(1-R+delta)/2,R
    if special:
        xa,ya,ra=points(acb,lambda x:x.sqrt())
        assert ra.real>0
        isolate_extra(d,m,N,xa,ya)
        sign_extra(row)
    else:
        xa,ya,ra=points(arb,lambda x:x.sqrt())
        assert ra>0 and 0<xa<=ya<1
    x,y,r=points(sp.Integer,sp.sqrt)
    sq=sp.expand(sp.sympify(C)**2)
    basis=[a for a in (y-x,r) if not a.is_Rational]
    if special and m==3:basis.append(sp.sqrt(-3 if d==2 else -21))
    F=sp.QQ.algebraic_field(*basis)
    x,y,r,C2=map(F.from_sympy,[x,y,r,sq])
    u,h=tau(d,m,x,y,xa,ya)
    if special and m==3:v,k=node(d,N,x,1-y,F)
    else:v,k=tau(d,N,x,1-y,xa,1-ya)
    L=B*(1+u)/(r*(u+v))
    assert not (A+L*(h+k)-B*h/r),name
    assert not (L**2*v*{2:4,3:3,4:2}[d]-4*N*C2),name
    print(name,m,N,'ok')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    assert len(orders)==len(data) and len(extra_orders)==len(extra)
    for row,order in zip(extra+data,extra_orders+orders):
        run(row,order)
    print('All 29 identities verified.')
