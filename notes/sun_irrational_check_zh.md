# 无理参数和经典基点的平方恒等式核验

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[公式与证明](sun_irrational_zh.md)给出数学记号和解释。本页代码可独立运行，使用 Python 3.10 以上版本、SymPy 和 python-flint。只作本地运算。输出每行的原式号、映射参数 $N$、交数 $b$。第 (5.6) 行次数最高，运行时间占绝大部分。

- 每行原始数据为 $(s,M,A,B,\Lambda)$。由 $z=\kappa_s/M$ 计算 $y^2$，找正整数 $b,N$ 使 $b^2y^2=N$。选取此候选时按 $z$ 的符号区分两种分母。证明仅依赖后面的恒等式和区间检验。
- 整数运算基底为 $1,\sqrt d,W,W\sqrt d$，其中 $W$ 是 $\sqrt{1-z}$ 的整数倍，$W^2\in\mathbb Z[\sqrt d]$。若平方根已在二次数域中则直接代入。为去分母，将 $U,V,S$ 同时乘以 $\ell^2,\ell^3,\ell$，即把 $X$ 换成 $\ell X$。所有整数除法都检验整除。程序中的 $K$ 表示缩放后的 $S$。
- 两次多项式零检验对应正文两条证书。之后只需区分相邻整数，使用 Arb 的严格区间加上解析尾界。代码先做这一步，再展开较大的多项式。

```python
import sympy as S,math
from sympy import sqrt as r,Rational as T
def get16():
 a,b,c,d,e,f,g,h,l,v=map(r,[6,10,3,34,265,2,7,33,57,5])
 w=r(13)
 return [(3,27*(37102+15147*a),9*(51-11*a),2*(54-19*a),T(375,8)),
 (3,8*(13-7*a)**2,2*(182-27*a),3*(16-a),250*f),
 (3,108*(14-5*b)**2,30*(7*b-2),25*b+16,162*a),
 (3,(114-63*c)**3,15*(377*c-378),4*(122*c-27),11979),
 (3,108*(1876-325*d)**2,30*(59228-7*d),125792+7157*d,215622*a),
 (3,-15*(60*(341*e+5551))**2,3*(20801*e-24115),7049*e-82795,25920*r(15)),
 (4,36*(746-425*c),5*(32*c-17),18*c-2,121*c),
 (4,162*(884-627*f),352*f+57,2*(23*f+15),T(441,2)),
 (4,(9*(325-119*g))**2/2,35*(2176-13*g),8*(98*g+841),171**2),
 (4,(48*(57+40*f))**2,40*(3*f+19),71-12*f,98*c),
 (4,-(32*(340*c+589))**2,20*(323-124*c),1329-708*c,T(968,3)),
 (4,-3072*(75-13*h)**2,20*(13*h+11),33*h+119,384*c),
 (4,18432*(71825*l-542267),260*(l+323),513*l+7331,18816*c),
 (6,96**3*(165393*v-369830),92158*v,5*(1393*v+1600),T(32,5)*r(30*(3777190-165393*v))),
 (6,60**3*(15965-4428*w),20124,125*w+1339,T(10,3)*r(195*(14230-41*w))),
 (6,135*(274207975-122629507*v)/2,13629,220*v+1052,T(3,2)*r(3*(5607725+661856*v)))]
scale={2:64,3:108,4:256,6:1728}
def yd(row):
 s,M,A,B,L=row
 z=S.radsimp(scale[s]/S.sympify(M)).expand()
 y2=S.radsimp((({2:2,3:3}.get(s,1))*A)**2/(4*L**2*(1-z))).expand()
 if y2.is_Rational:
    b=int(y2.q) if s==2 or z>0 else math.lcm(2,int((y2+T(1,4)).q))
    N=int(b*b*y2)
    assert T(N,b*b)==y2 and N>0 and A>0 and L>0
 else:b=N=None
 return z,y2,b,N
from flint import fmpz as Z, fmpz_poly as Poly
def fields(row,d):
    s,M,A,B,L=row
    z,yy,b,N=yd(row)
    def qpair(value):
        a=S.expand(S.radsimp(value))
        c=a.coeff(r(d))
        e=a-c*r(d)
        assert c.is_Rational and e.is_Rational
        return [e,c]
    w=S.symbols('w')
    rt=S.expand(S.sqrtdenest(r(1-z)))
    def clear(values,j):
        D=math.lcm(*(int(t.q) for t in values))
        return math.prod(int(k)**((v+j-1)//j) for k,v in S.factorint(D).items())
    den=clear(qpair(1-z),2)
    p,q=[int(t*den**2) for t in qpair(1-z)]
    def coordinates(expr):
        parts=S.Poly(expr,w).all_coeffs()[::-1]+[0,0,0]
        u,v=parts[0]+parts[2]*(1-z),parts[1]
        if all(j.is_Rational for j in (rt.coeff(r(d)),rt-rt.coeff(r(d))*r(d))):
            u,v=u+v*rt,0
        return qpair(u)+qpair(S.sympify(v)/den)
    def pair(a,b):
        e,f=a;g,h=b
        return (e*g+d*(f*h),e*h+f*g)
    def mult(a,b):
        aa,bb=pair(a[:2],b[:2]),pair(a[2:],b[2:])
        cc,dd=pair(a[2:],b[:2]),pair(a[:2],b[2:])
        return (aa[0]+p*bb[0]+d*q*bb[1],aa[1]+q*bb[0]+p*bb[1],cc[0]+dd[0],cc[1]+dd[1])
    t=(1-w)/2
    if s==2:U,V,C,H=-(1-t+t**2)/3,-w*(8+z)/108,T(1,2),-w/6
    if s==3:U,V,C,H=8*t/27-T(1,3),-T(2,27)+8*t/81-16*t**2/729,T(3,4),-w/6-T(1,12)
    if s==4:U,V,C,H=-T(1,3)-t,-T(2,27)+2*t/3,T(1,4),-w/8+T(1,24)
    if s==6:U,V,C,H=-3,-2*w,T(1,12),-w/12
    trace=(2*N/C)*(H+w*S.sympify(B)/(2*A))
    co=list(map(coordinates,(U,V,trace)))
    scale0=4*N*math.lcm(*(clear(a,j) for a,j in zip(co,[2,3,1])))
    U,V,K=[tuple(Z(int(x*scale0**j)) for x in a) for j,a in zip([2,3,1],co)]
    return N,b,U,V,K,mult,scale0

def add4(*ls):return tuple(map(sum,zip(*ls)))
def times(c,a):return tuple(c*x for x in a)
def div4(a,t):
    assert all(x%t==0 for x in a),t
    return tuple(x//t for x in a)
def eq0(a):return not any(a)
def der4(a):return tuple(v.derivative() for v in a)
def shift4(a,j):return tuple(v.left_shift(j) for v in a)
def kernel(row,d,show=False):
    N,b,U,V,K,m,sc=fields(row,d)
    if show:print(N,b,sc,U,V,K,flush=True)
    one=Z(1),Z(0),Z(0),Z(0)
    zero=times(0,one)
    c=[zero,div4(times(1-N*N,U),5),div4(times(1+N**3,V),7) if N>2 else zero]
    for j in range(3,N):
        y=add4(zero,*(m(c[i],c[j-1-i]) for i in range(1,j//2)))
        y=times(2,y)
        if j%2:y=add4(y,m(c[j//2],c[j//2]))
        c.append(div4(add4(times(6,y),times(-2*(j-2)*(2*j-3),m(U,c[j-2])),times(-4*(j-3)*(j-2),m(V,c[j-3]))),2*(j-2)*(2*j+3)))
    T0=[times(N-1,one),K]
    for j in range(2,N):
        T0.append(div4(add4(c[j-1],times(3-2*j,m(U,T0[j-2])),times(-2*(j-2),m(V,T0[j-3]))),2*j-1))
    e=[one]
    for j in range(1,N):
        e.append(div4(add4(*(m(e[j-i],T0[i]) for i in range(1,j+1))),-j))
    def poly(rows):return tuple(Poly(list(x)) for x in zip(*rows))
    T1=poly(e[::-1])
    cc=poly(([one]+c[:N])[::-1])
    F=tuple(x.right_shift(N-1) for x in m(T1,cc))
    D=poly([V,U,zero,one])
    dT,dF=der4(T1),der4(F)
    T2=m(T1,T1)
    hh=add4(m(T1,dF),times(-1,m(F,dT)))
    RHS=m(T1,add4(m(m(F,F),F),m(T2,add4(m(times(N*N,U),F),m(times(-N**3,V),T1)))))
    assert eq0(add4(m(D,m(hh,hh)),times(-1,RHS)))
    D2=add4(times(2,m(D,add4(m(T1,der4(dT)),times(-1,m(dT,dT))))),m(der4(D),m(T1,dT)))
    assert eq0(add4(D2,m(F,T1),m(K,T2),times(-N,shift4(T2,1))))
    return N,b,sc
ds=[6,6,10,3,34,265,3,2,7,2,3,33,57,5,13,5]
from flint import arb,ctx
def ball(q):
    q=S.sympify(q)
    if q.is_Rational:return arb(int(q.p))/int(q.q)
    if q.is_Mul:return math.prod(ball(t) for t in q.args)
    if q.is_Add:return sum(ball(t) for t in q.args)
    if q.is_Pow:
        t,p=q.args
        assert p.q in [1,2]
        y=ball(t)
        return (y if p.q==1 else y.sqrt())**int(p.p)
    raise ValueError(q)
def isolate(row):
    ctx.prec=200
    s,M,A,B,L=row
    z,yy,b,N=yd(row)
    A,B,L,z=map(ball,(A,B,L,z))
    a=arb(1)/(2*s)
    j=arb(1)/2-a
    if z<0:
        # Pfaff transformation
        y=z/(z-1);j=1-j
        C=(1-z)**(-arb(1)/s)
        A,B=A/(1-z),B+2*a*z*A/(1-z)
    else:y=z;C=arb(1)
    assert y>0 and y<1
    f=g=arb(0);v=arb(1)
    n=512
    for k in range(n):
        f=f+v;g=g+v*k
        v=v*(k+a)*(k+j)*y/(k+1)**2
    tail=y**n/(1-y)
    f+=arb(0,1)*tail
    g+=arb(0,1)*tail*(n+y/(1-y))
    e=arb.pi()*C*(2*A*g*f+B*f*f)*b/L-b
    assert abs(e)<arb(1)/2
    return e
def base27():
 rows=[
 (1,3,'-9/16',5,1,(4*r(3))/3),
 (3,3,'-1/80',9,1,(4*r(15))/5),
 (5,3,'-1/3024',165,13,(108*r(7))/7),
 (7,4,'-16/9',5,1,r(3)),
 (8,4,'-1/48',28,3,(16*r(3))/3),
 (10,4,'-256/3969',65,8,9*r(7)),
 (12,4,'-1/25920',644,41,(288*r(5))/5),
 (14,3,'1/2',6,1,3*r(3)),
 (15,3,'-4',15,4,3*r(3)),
 (17,3,'2/27',15,2,T(27,4)),
 (18,3,'-1/16',51,7,12*r(3)),
 (19,3,'4/125',33,4,(15*r(3))/2),
 (21,3,'-1/1024',615,53,96*r(3)),
 (22,3,'-1/250000',14151,827,1500*r(3)),
 (23,4,'-1/4',20,3,8),
 (25,4,'1/9',8,1,2*r(3)),
 (26,4,'32/81',7,1,T(9,2)),
 (28,4,'1/81',10,1,(9*r(2))/4),
 (29,4,'-1/324',260,23,72),
 (30,4,'1/2401',40,3,(49*r(3))/9),
 (31,4,'1/9801',280,19,18*r(11)),
 (32,6,'4/125',11,1,(5*r(15))/6),
 (33,6,'-64/125',63,8,5*r(15)),
 (34,6,'27/125',28,3,5*r(5)),
 (35,6,'-1/512',342,25,32*r(6)),
 (36,6,'-27/512',154,15,32*r(2)),
 (37,6,'8/1331',63,5,(11*r(33))/4)]
 for i,s,z,A,B,L in rows:
    yield i,(s,scale[s]/T(z),A,B,L)

def report(label,row,d):
    isolate(row)
    N,b,_=kernel(row,d)
    print(label,N,b,flush=True)
for i,row in enumerate(get16(),1):
    report('5.'+str(i),row,ds[i-1])
report('R5.2',(4,(48*(57-40*r(2)))**2,40*(19-3*r(2)),12*r(2)+71,294*r(3)),2)
for i,row in base27():
    y=1-yd(row)[0]
    d=math.prod(int(v) for v,e in S.factorint(int(y.p*y.q)).items() if e%2)
    report('4.'+str(i),row,2 if d==1 else d)

```
