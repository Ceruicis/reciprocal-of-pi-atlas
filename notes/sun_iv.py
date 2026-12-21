"""Sun, type IV. See sun_periods_zh.md for the proof."""
from sun_periods import *
ivrows=[(7,1,-48**2,5,26,'48/5'),(62,1,-480**2,59,340,'120'),(322,1,-5760**2,1559,13940,'4320'),(10,1,96**2,1,8,'10*sqrt(2)/3'),(38,1,240**2,1,10,'15*sqrt(6)/4'),(198,1,39200**2,899,14280,'1155*sqrt(6)'),(18,1,320**2,13,120,'12*sqrt(15)'),(30,1,896**2,2,21,'5*sqrt(7)/2'),(110,1,24**4,3,56,'30*sqrt(7)'),(322,1,48**4,5,56,'72*sqrt(7)/5'),(198,1,2800**2,1,10,'25*sqrt(14)/24'),(102,1,10400**2,14,195,'85*sqrt(39)/12'),(1298,1,46800**2,263,3230,'675*sqrt(26)/4'),(1298,1,5616**2,-111,520,'1326*sqrt(3)'),(4898,1,20400**2,-149,280,'330*sqrt(51)'),(5778,1,28880**2,-1,78,'741*sqrt(10)/20'),(5778,1,439280**2,3967,57720,'2890*sqrt(19)'),(54758,1,243360**2,-314,1615,'1989*sqrt(95)/4'),(10,-2,4608,5,34,'12*sqrt(6)'),(238,-14,1161216,1,130,'288*sqrt(2)'),(9918,-19,-16629048064,299,2380,'860*sqrt(7)/3')]
ivorders=[(3,5),(5,9),(5,17),(3,3),(5,3),(3,17),(3,5),(3,7),(7,3),(7,5),(5,7),(3,13),(5,13),(13,3),(17,3),(13,5),(5,19),(19,5),(3,1),(7,1),(7,19)]

def points4(row,numeric):
    b,c,M,A,B,C=row
    T=(arb(16) if numeric else sp.Integer(16))/M
    h=T*(b*b-4*c)
    sq=(lambda x:x.sqrt()) if numeric else sp.sqrt
    j=sq((1+h)**2-4*b*b*T)
    V=sq((1+h+j)/2)
    if M>0:
        u=sq(h)
        R=sq((1+h-j)/2)
        base=[V,u,R]
    else:
        ur=-sq(h*(1+h-j)/2)
        base=[V,ur]
    if not numeric:
        F=sp.QQ.algebraic_field(*[x for x in base if not x.is_Rational])
        h=F.from_sympy(h)
        base=list(map(F.from_sympy,base))
    V=base[0]
    J=2*V**2-1-h
    r2=V**2-J
    dv=(h-r2)/(2*J)
    dr=(V**2-h)/(2*J)
    half=V**0/2
    if M>0:
        u,R=base[1:]
        X=(V+u)/(1+R)
        Y=(V-u)/(1+R)
        dx=(V*dv+u*half)/(V+u)-R*dr/(1+R)
        dy=(V*dv-u*half)/(V-u)-R*dr/(1+R)
        y=1-Y**2
        by=-2*B*dy/y
        if c>0:
            x=1-X**2
            bx=-2*B*dx/x
            W2=V**0/((1+R)**2)
            a=A-B*R*dr/(1+R)
            x2=((1-X)/(1+X))**2
        else:
            x=1-V**0/X**2
            bx=2*B*dx/x
            W2=V**0/((V+u)**2)
            a=A-B*(V*dv+u*half)/(V+u)
            x2=None
    else:
        ur=base[1]
        def pull(w):
            x=(1-(V+w)/(1-r2))/2
            dx=-(V*dv+w*(half+dr)+(V+w)*2*r2*dr/(1-r2))/(2*(1-r2))
            return x,B*dx/g(x)
        x,bx=pull(-ur)
        y,by=pull(ur)
        x2=None
        W2=V**0/(1-r2)
        a=A+B*r2*dr/(1-r2)
    return x,y,x2,W2,a,bx,by

def run4(j,row,order):
    b,c,M,A,B,C=row
    m,N=order
    assert 16*((b+2*arb(c).sqrt())**2 if c>0 else b*b-4*c)<abs(M)
    xa,ya,x2a,w2a,aa,bxa,bya=points4(row,True)
    assert 0<xa<ya<1 and w2a>0
    assert bxa>0 and bya>0,(j,bxa,bya)
    x,y,x2,w2,a,bx,by=points4(row,False)
    u,h=tau(2,m,x,y,xa,ya)
    if N==1:
        assert x==1-y
        v,k=x**0,x*0
    elif x2 is None:
        v,k=tau(2,N,x,1-y,xa,1-ya)
    else:
        # r(x2)=2*r(x)=(N)*r(1-y)
        w,l=tau(2,2,x2,x,x2a,xa)
        p,q=tau(2,N,x2,1-y,x2a,1-ya)
        v=p/w
        k=q-v*l
    L=(bx+by*u)/(u+v)
    assert not(a+L*(h+k)-by*h),j
    C2=sp.expand(sp.sympify(C)**2)
    assert C2.is_Rational
    assert not(w2*L**2*v*(2 if x2 is not None else 1)*int(C2.q)-N*int(C2.p)),j
    print('IV'+str(j),m,N,'ok')

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    assert len(ivrows)==len(ivorders)==21
    for j,(row,order) in enumerate(zip(ivrows,ivorders),1):
        run4(j,row,order)
    print('All 21 type IV identities verified.')
