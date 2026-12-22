import sys,math,ast
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flint import arb,ctx,fmpq_poly as FP
from common import E,odd_map
from verify import curve

def mapdata(x,y,ell,h):
    U,V,p=curve(x)
    A,B,t=curve(y)
    return [u.f for u in (A,B,U,V,ell,-2*(ell*p-t-h))]+[E.mod]

def evalp(a,x):
    y=0*x
    for z in reversed(a):y=y*x+z
    return y


def compress(pkg,scale):
    # Scale the Weierstrass Z-coordinate, then use the even subfield when available.
    A,B,U,V,ell,t,m=pkg
    c=scale.f
    data=[A*c**2%m,B*c**3%m,U,V,ell*c%m,t*c%m]
    # Combine the multiplier with U and V so all inputs can descend.
    a,b,u,v,r,s=data
    data=[a,b,u*r**2%m,v*r**3%m,FP([1]),s,m]
    if all(not any(f[j] for j in range(1,len(f),2)) for f in data):
        data=[FP(list(f)[::2]) for f in data]
    return data

ctx.dps=350
def records():
    return {k:ast.literal_eval(s) for k,s in (t.split(maxsplit=1) for t in Path(__file__).with_name('data.txt').read_text().splitlines())}
def check(k,d,den,weight):
    i,j=den
    a,b,c=weight
    pos=k[0]=='P'
    n=int(k[1:])
    assert math.isqrt(d)**2!=d and j
    z=1/(i+j*arb(d).sqrt())
    A=(a+b*arb(d).sqrt())/c
    C=(1/((2*n if pos else n)*(1-z))).sqrt()
    r=abs(z)
    assert A>0 and (z>0 if pos else z<0) and 0<r<16/(59362+3762*arb(249).sqrt())**2
    total,w=arb(0),arb(1)
    for l in range(40):
        total+=w*(l+A)
        h=l+1
        tail=r**h*((h+A)/(1-r)+r/(1-r)**2)
        if abs(arb.pi()*total/C-1)+arb.pi()*tail/C<arb('1e-150'):break
        w*=z*((4*l+1)*(2*l+1)*(4*l+3))/(32*h**3)
    else:raise ValueError(k)
    X=FP([0,1])
    if pos:
        P,Q=16*(1-X*X)**2*X*X,(1+X*X)**4
        x=z.sqrt()
        for _ in range(10):
            x=(x-(16*x*x*(1-x)/(2-x)**4-z)/(16*x*(4-4*x-x*x)/(2-x)**5)).mid()
        u=(1-x).sqrt().mid()
    else:
        P,Q=-16*X*(1-X),(1-2*X)**4
        x=-z/16
        for _ in range(10):
            x=(x-(-16*x*(1-x)/(1-2*x)**4-z)/(-16*(1+4*x-4*x*x)/(1-2*x)**5)).mid()
        u=x
    u+=arb(0,'1e-280')
    f=(Q-i*P)**2-d*j*j*P*P
    for m,_ in f.factor()[1]:
        if evalp(m,u.lower())*evalp(m,u.upper())<0:
            assert abs(evalp(m.derivative(),u))>0
            assert 0<u<1 and (1-u*u if pos else u)<arb('0.001')
            assert (evalp(Q,u)/evalp(P,u)-i)/j>0
            E.mod=m
            break
    else:raise ArithmeticError(k)
    w=E(X)
    if pos:
        x=1-w*w
        z=16*x*x*(1-x)/(2-x)**4
        W=(2-x)/2
        delta=(4-4*x-x*x)/(2-x)
        beta=-x*(1-x)/(delta*(2-x))
        y=((1-w)/(1+w))**2
        v,e=(1+w)**2/2,w*(1-w)/2
    else:
        x=w
        z=-16*x*(1-x)/(1-2*x)**4
        W=1-2*x
        delta=(1+4*x-4*x*x)/(1-2*x)
        beta=-2*x*(1-x)/(delta*(1-2*x))
        y,v,e=x,x**0,0
    rt=(1/z-i)/j
    assert rt**2==d
    A=(a+b*rt)/c
    shift=delta*(A+beta)
    assert ((4 if pos else 1)*(1-z)*W**2)==delta**2
    pkg=mapdata(x,y,-1/v,(shift+e)/v)
    assert odd_map(n,compress(pkg,v))
    print(f'{k}  rho={float(r):.14g}  digits={-math.log10(float(r)):.7f}  terms={h}  degree={E.mod.degree()}  map={n} verified',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    data=records()
    for key in sys.argv[1:] or data:check(key,*data[key])
