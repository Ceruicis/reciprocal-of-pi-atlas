"""Exact verification of the type V examples. Requires Python 3.10+ and python-flint."""
import ast,math,sys,time
from pathlib import Path
from flint import arb,ctx,fmpq_poly as FP,fmpq_mat
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import E,odd_map
from maps import get_h,mapdata,certify_map
ctx.dps=430
def ev(F,x):
    v=0*x
    for a in reversed(F):v=v*x+a
    return v
def ab(v):return ev(v.f,E.real)
def adj(poly,approx,old):
    """Adjoin a simple real root by rational linear algebra."""
    n=E.mod.degree()
    a=[-b/poly[-1] for b in poly[:-1]]
    k=len(a)
    F=E(FP([0,1]))
    for s in range(10):
        v=[E(1)]+[E(0)]*(k-1)
        def row(vec):return [a.f[i] for a in vec for i in range(n)]
        cols=[]
        for _ in range(k*n+1):
            cols.append(row(v))
            v=[(s*F)*v[i]+a[i]*v[-1]+(v[i-1] if i else 0) for i in range(k)]
        cols += [row([F]+[E(0)]*(k-1))]
        mat,r=fmpq_mat(cols).transpose().rref()
        if not all(mat[i,i]==1 for i in range(r)): continue
        def col(j):return FP([mat[i,j] for i in range(r)])
        L=FP([0,1])**r-col(r)
        R=(s*E.real+approx).mid()
        J=R+arb(0,'1e-260')
        for f,_ in L.factor()[1]:
            if ev(f,J.lower())*ev(f,J.upper())<0 and abs(ev(f.derivative(),J))>0:
                prev,oldroot=E.mod,E.real
                E.mod=f
                E.real=J
                f0=E(col(r+1))
                assert ev(prev,f0)==0
                assert abs(ev(prev.derivative(),oldroot.union(ab(f0))))>0
                z=E(FP([0,1]))-s*f0
                lift=lambda b:ev(b.f,f0)
                assert ev([lift(b) for b in poly],z)==0
                return [lift(b) for b in old]+[z]
    raise ArithmeticError('root isolation')
def coeffs(row,v):
    def get(t):
        a,b=t
        return a+v*b
    b,c,M,A,B,R=map(get,row[1:7])
    g,e=row[7:9]
    return c/b**2,M/b**3,A/B,R*g*g/(e*e*B**2)
def field(row):
    d,*_,N,L,j,h,sgn,eps=row
    E.mod=FP([-1,1]) if d==1 else FP([-d,0,1])
    E.real=arb(d).sqrt()
    v=E(FP([0,1]))
    c,M,A,C=coeffs(row,v)
    z=27/M
    # Eliminant for P=ab/t^2.
    poly=[4*c,-4+4*z*(1-4*c),36*z,-64*z**2-8*z**2*(1-4*c),4*z**2+32*z**3*(1-4*c)]
    P=arb(h)
    b=list(map(ab,poly)); db=[i*b[i] for i in range(1,len(b))]
    for i in range(6):P=(P-ev(b,P)/ev(db,P)).mid()
    v,P=adj(poly,P,[v])
    c,M,A,C=coeffs(row,v)
    z=27/M
    H=(1+2*z*P**2)/(1-4*z*P)
    disc=H**2-4*P
    v,P,H,delta=adj([-disc,E(0),E(1)],sgn*ab(disc).sqrt(),[v,P,H])
    c,M,A,C=coeffs(row,v)
    z=27/M
    a,b=(H+delta)/2,(H-delta)/2
    D=1+4*z*P*H
    assert ab(v)>0 and v**2==d and a*b==P and H-2*z*P**2==D
    x,y=z*a**3,z*b**3
    assert H**2-4*P==(1-4*c)*D and c*D**2==P*(1-x)*(1-y)
    t=ab(z)
    t=t.root(3) if t>0 else -(-t).root(3)
    aa,bb=ab(a)*t,ab(b)*t
    assert ab(D)>0 and abs(aa)<1 and abs(bb)<1 and aa+bb+2*aa*bb<1
    assert aa*bb<0 or (aa>0 and bb>0)
    e,f=1-4*z*P,-4*z*(P+H)
    g,k=2*H-4*z*(1-4*c)*P,-4-4*z*(1-4*c)*H
    i,r=D/3,2*(1-4*c)*D/3
    det=e*k-f*g
    ds,dp=(i*k-f*r)/det,(e*r-i*g)/det
    da=(dp-a*ds)/(b-a)
    w,X,Y=2*z*(dp*H+P*ds)/D,3*da/(a*(1-x)),3*(ds-da)/(b*(1-y))
    mid=(16*L*C/(9*j*j*D)-2*X*Y)/(2*Y**2)
    B=mid**2-(X/Y)**2
    x,y,D,w,X,Y,C,A,mid,root=adj([-B,E(0),E(1)],eps*ab(B).sqrt(),[x,y,D,w,X,Y,C,A,mid])
    u=mid+root
    assert ab(u)>0 and 9*j*j*D*(X+u*Y)**2==16*L*C*u
    hp=get_h(N,x,y,u)
    hm=hp+2*u*(A+w-Y*hp)/(X+u*Y)
    return mapdata(x,y,u,hp),mapdata(x,y,-u,hm)
def sum_check(row):
    v=arb(row[0]).sqrt()
    b,c0,M0,A0,B0,R=[a+v*u for a,u in row[1:7]]
    assert b>0 and B0>0 and R>0 and row[7]>0 and row[8]>0
    c,M,A,C=coeffs(row,v)
    assert abs(c)>0 and abs(1-4*c)>0
    rho=27*((1+2*c.sqrt()) if c>0 else (1-4*c).sqrt())**3/abs(M)
    assert 0<rho<1 and C>0
    terms=math.ceil(90/(-math.log10(float(rho))))
    s,w,p,t=arb(0),arb(1),arb(0),arb(1)
    for n in range(terms):
        s+=(n+A)*w*t
        w*=3*(3*n+1)*(3*n+2)/((n+1)**2*M)
        for k in range(3*n,3*n+3):
            p,t=t,((2*k+1)*t-k*(1-4*c)*p)/(k+1)
    tail=rho**terms*((abs(A)+terms)/(1-rho)+rho/(1-rho)**2)
    v=arb.pi()*(s+arb(0,tail))/C.sqrt()
    assert abs(v-1)<arb('1e-80') and abs(v-1)*2*row[11]<1
    return float(rho),terms
def records():
    return {k:ast.literal_eval(s) for k,s in (row.split(maxsplit=1) for row in Path(__file__).with_name('data.txt').read_text(encoding='utf-8-sig').splitlines())}
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Please enable assertions.')
    data=records()
    pairs=[coeffs(t,arb(t[0]).sqrt())[:2] for t in data.values()]
    pairs.append((arb(1)/62**2,-arb(240)**3/62**3))
    for i,(c,M) in enumerate(pairs):
        assert all(abs(c-d)>0 or abs(M-m)>0 for d,m in pairs[:i])
    for key in sys.argv[1:] or list(data):
        start=time.monotonic()
        row=data[key]
        rho,n=sum_check(row)
        print('%s  rho=%.13g  terms=%d'%(key,rho,n),end='  ',flush=True)
        N,L=row[9:11]
        p,r=field(row)
        print('field=%d  maps=(%d,%d)'%(E.mod.degree(),N,L),end='  ',flush=True)
        assert certify_map(N,p)
        assert (odd_map if L%2 and L>=7 else certify_map)(L,r)
        print('OK  %.3fs'%(time.monotonic()-start),flush=True)
