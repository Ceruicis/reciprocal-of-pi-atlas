"""Number field operations and odd-degree square certificates for types IV and V."""
from flint import fmpq_poly as FP

class E:
    def __init__(self,x):
        self.f=x % E.mod if isinstance(x,FP) else FP([x])
    def __neg__(self):return E(-self.f)
    def __add__(self,x):return E(self.f+(x.f if isinstance(x,E) else x))
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):return E(self.f*(x.f if isinstance(x,E) else x))
    __rmul__=__mul__
    def inv(self):
        d,a,_=self.f.xgcd(E.mod)
        assert d==1
        return E(a)
    def __truediv__(self,x):return self*x.inv() if isinstance(x,E) else E(self.f/x)
    def __rtruediv__(self,x):return self.inv()*x
    def __pow__(self,n):return E(self.f**n)
    def __eq__(self,x):return self.f==(x.f if isinstance(x,E) else x)


def odd_map(D,pkg):
    """Check the two identities via the square root of the denominator."""
    A,B,U,V,ell,s,m=pkg
    assert D%2 and D>=7
    r=(D-1)//2
    G,H=(ell*D)**2*U%m,(ell*D)**3*V%m
    S=s*D
    zero,one=FP(),FP([1])
    t=[one*(D-1),S,((A-G)/5-A*(D-1))/3,((B-H)/7-3*A*S-2*B*(D-1))/5]
    Q=[one]
    for j in range(1,4):
        Q.append(-sum((t[i]*Q[j-i] for i in range(1,j+1)),zero)%m/(2*j))
    # A_v=(d log Z/dv)^2. Laurent polynomials are stored in descending order.
    T=[4*one,zero,4*A,4*B]
    b=[t*(1-j)/2 for j,t in enumerate(T)]
    db=[t*(1-j) for j,t in enumerate(b)]
    ddb=[t*(1-j) for j,t in enumerate(db)]
    g=[D*one,-S]
    def mul(f,h):
        t=[zero]*7
        for a,u in enumerate(f):
            for b0,v in enumerate(h):t[a+b0]+=u*v
        return [a%m for a in t]
    T2,Tb,Tdb,Tg,b2,bdb,Tddb,bg,g2=(mul(a,b0) for a,b0 in
          [(T,T),(T,b),(T,db),(T,g),(b,b),(b,db),(T,ddb),(b,g),(g,g)])
    g2=[12*a for a in g2]
    g2[0]-=12*D
    g2[2]+=4*G-4*D*A
    acc=[zero]*(2*r+7)
    for j in range(2*r+7):
        k=2*r-j
        M0,M2,M4=zero,zero,zero
        for i in range(max(0,j-len(Q)+1),min(j//2+1,len(Q))):
            f=Q[i]*Q[j-i]
            if i*2!=j:f=2*f
            M0+=f
            f=f*((j-2*i)**2)
            M2+=f
            M4+=f*((j-2*i)**2)
        M0,M2,M4=M0%m,M2%m,M4%m
        def part(i):
            return (M4*T2[i]+M2*(6*k*Tb[i]+4*Tdb[i]-12*Tg[i])
                 +M0*(3*k*k*b2[i]+k*(bdb[i]+Tddb[i]-12*bg[i])+g2[i]))%m
        v=(acc[j]+part(0))%m
        if 4<=j<=r:
            c=-v/(8*j*(j-3)*(2*j-1)*(2*j+1))
            Q.append(c)
            M0+=2*c
            M2+=2*j*j*c
            M4+=2*j**4*c
            assert not (acc[j]+part(0))%m
        elif v:
            raise ArithmeticError('nonzero coefficient at '+str(j))
        if k>=0:
            for i in range(1,7):
                acc[j+i]+=part(i)
    return True
