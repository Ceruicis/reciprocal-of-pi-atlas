# 带撇及 S 型级数的计算附录

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[证明和勘误表](sun_primed_S_zh.md)给出了核、积分、约化方程和边界论证。这里列出所有输入数据和一个精确核验程序，式号沿用[2020 年稿第 3 节](https://arxiv.org/pdf/1911.05456#page=26)和[高次权重稿第 7 节](https://arxiv.org/pdf/2110.03651#page=36)。四处改动的原文位置及反证见证明稿。

## 一阶约化系数

下表读作 $\partial_b G=jG+l\theta G$，其中 $b$ 是 $T_{\ell n}(b,c)$ 的第一个参数。给定主式和这个表，只需做有理函数的线性消元即可独立检查变体。程序从原来的代数曲线重新求出这些数。

| 核 | $j$ | $l$ |
|---|---|---|
| I1 | $-1/63$ | $-1/21$ |
| I2 | $-1/576$ | $1/96$ |
| I3 | $1/2240$ | $1/224$ |
| I4 | $1/1920$ | $3/320$ |
| I5 | $1/24-\sqrt{2}/48$ | $1/4-\sqrt{2}/8$ |
| II1 | $1/225$ | $1/30$ |
| II2 | $1/240$ | $17/360$ |
| II3 | $13/25200$ | $1/210$ |
| II4 | $1/10395$ | $1/990$ |
| II5 | $1/7280$ | $1/910$ |
| II6 | $1/265200$ | $29/8840$ |
| II7 | $1/1940400$ | $109/64680$ |
| II10 | $-9/896+3\sqrt{5}/640$ | $-59/896+27\sqrt{5}/896$ |
| II11 | $-3/1210+3\sqrt{5}/4840$ | $-97/9680+27\sqrt{5}/9680$ |
| II12 | $21/5290-33\sqrt{2}/10580$ | $251/10580-189\sqrt{2}/10580$ |
| II13 | $-4/735$ | $1/245$ |
| II14 | $-1/504$ | $1/84$ |
| III1 | $1/594$ | $19/1188$ |
| III2 | $-1/1728$ | $1/432$ |
| III3 | $3/5600$ | $1/140$ |
| III4 | $1/8415$ | $1/561$ |
| III5 | $20/7623-52\sqrt{5}/38115$ | $43/2541-64\sqrt{5}/7623$ |
| III6 | $1/18144$ | $1/567$ |
| III7 | $1/21280$ | $1/1596$ |
| III8 | $1/136800$ | $1/1710$ |
| III9 | $29/5266800$ | $1/12540$ |
| III10 | $1/18061344$ | $109/2257668$ |
| III12 | $1/256237344$ | $409/32029668$ |
| IV1 | $-1/90$ | $1/9$ |
| IV2 | $-1/1440$ | $7/360$ |
| IV3 | $-1/38880$ | $79/19440$ |
| IV4 | $1/240$ | $7/60$ |
| IV5 | $1/540$ | $11/270$ |
| IV6 | $1/1940400$ | $817/161700$ |
| IV7 | $1/1440$ | $7/120$ |
| IV8 | $1/6720$ | $19/560$ |
| IV9 | $23/30240$ | $17/1080$ |
| IV10 | $47/362880$ | $13/2592$ |
| IV11 | $1/14700$ | $17/2450$ |
| IV12 | $1/265200$ | $217/22100$ |
| IV13 | $1/631800$ | $163/157950$ |
| IV14 | $49/716040$ | $53/35802$ |
| IV15 | $61/3534300$ | $101/252450$ |
| IV16 | $287/28721160$ | $59/184110$ |
| IV17 | $1/12519480$ | $241/1043290$ |
| IV18 | $1589/1454197680$ | $119/3376620$ |
| IV19 | $1/108$ | $7/54$ |
| IV20 | $23/45360$ | $5/648$ |
| IV21 | $-173/147550200$ | $26/175655$ |
| V1 | $-61/49280$ | $111/3520$ |

## 程序的输入约定

在本目录中执行下方的 Python 代码块，需要 SymPy、python-flint，以及 [sun_iv.py](sun_iv.py)、[sun_periods.py](sun_periods.py)、[sun_curves.py](sun_curves.py)、[证书目录](sun_curves/) 和 [sun_viii_five.py](sun_viii_five.py)。程序只读取前稿的代数曲线、参数和通用配方。运行时保留断言。

* OP 的每行给出 $d,\ell,b,c,M,(A,B),\Lambda$。PP 的每行给出带撇公式的分子系数（降幂）及 $\pi$ 乘右端。三个无撇行是 I5、II13、II14。
* SP 的每行给出 $j,a,b,c,\Lambda$，权重为 $n^j(an^2+bn+c)$。V1c 用 $n^2+1$ 代替 $n^j$。小写 s 对应原文的 S，a、b、c 是该组内其余各式的顺序，z 代表附核的零恒等式。
* QS 对应 VI–IX，权重统一为 $n^3(an^2+bn+c)$，每行给出 $a,b,c,\Lambda$。键 1 至 7 是 VII，8 至 11 是 VIII，13 和 14 是 IX，15 至 17 是 VI。V7 给 $v,w,M,A,B$，V8 给外层参数、内层两参数、$M,A,B,\Lambda$，V9 先给两对角平均端点。
* 程序先通分求解，再把所得乘数代回两个有理函数，逐项检查余式为零。可把末行改成调用 `verify(k,True)` 显示各条配方的乘数，或用 `print(tested)` 查看 I–V 各式除以主式的比值。四条原文偏差的前三条另用有限有理和核对，第四条直接看 $n=0$ 项。

```python
import sympy as S, math
from flint import fmpq_poly as Poly, fmpq as Q, fmpq_mat as Mat
x=Poly([0,1]);e=Poly([1]);u=S.Symbol('u')
def sym(p):
    return sum(S.Rational(str(c))*u**i for i,c in enumerate(p))
def polyp(p):
    if type(p) is Poly:return p
    if type(p) in (int,Q):return Poly([p])
    return Poly([Q(str(c)) for c in S.Poly(p,u).all_coeffs()[::-1]])
class F:
    __slots__=('n','d')
    def __init__(self,n=0,d=1):
        if type(n) is F:self.n,self.d=n.n,n.d;return
        if type(n) not in (int,Q,Poly):
            n,dd=S.cancel(n).as_numer_denom()
            assert d==1
            d=dd
        n,d=polyp(n),polyp(d)
        g=n.gcd(d)
        if g.degree()>0:n,d=n//g,d//g
        if d.leading_coefficient()!=1:
            c=1/d.leading_coefficient()
            n,d=n*c,d*c
        self.n,self.d=n,d
    def __neg__(s):return F(-s.n,s.d)
    def __add__(s,v):
        v=F(v)
        if s.d==v.d:return F(s.n+v.n,s.d)
        return F(s.n*v.d+v.n*s.d,s.d*v.d)
    __radd__=__add__
    def __sub__(s,v):return s+-F(v)
    def __rsub__(s,v):return -s+v
    def __mul__(s,v):
        v=F(v)
        return F(s.n*v.n,s.d*v.d)
    __rmul__=__mul__
    def __truediv__(s,v):
        v=F(v)
        return F(s.n*v.d,s.d*v.n)
    def __rtruediv__(s,v):
        return F(v)/s
    def __pow__(s,n):
        return F(s.n**n,s.d**n) if n>=0 else F(s.d**(-n),s.n**(-n))
    def D(s):return F(s.n.derivative()*s.d-s.n*s.d.derivative(),s.d**2)
    def expr(s):return sym(s.n)/sym(s.d)
    def __str__(s):return str(S.factor(s.expr()))
    def __bool__(s):return bool(s.n)
    __repr__=__str__
X=F(x);P=X*(1-X)
def vd(*args):
    return tuple(map(F,args))
zero=vd(0,0)
one=vd(1,0)
def mul(c,y):return tuple(p*c for p in y)
def add(*args):return tuple(sum(a,F(0)) for a in zip(*args))
def lcm(a,b):return a//a.gcd(b)*b
def common(vecs):
    c=e
    for v in vecs:
        for t in v:c=lcm(c,t.d)
    return c
def matrix(vecs):
    blocks=[]
    for q in zip(*vecs):
        h=common([q])
        s=[t.n*(h//t.d) for t in q]
        blocks.extend([[p[i] for p in s] for i in range(max(a.degree() for a in s)+1)])
    return Mat(blocks)
def sol(mat,nrhs=1):
    M,rk=mat.rref()
    n=M.ncols()-nrhs
    out=[[Q(0)]*n for _ in range(nrhs)]
    for i in range(rk):
        j=next((j for j in range(n) if M[i,j]),None)
        if j is None:
            for k in range(nrhs):
                if M[i,n+k]:out[k]=None
        else:
            for k in range(nrhs):out[k][j]=M[i,n+k]
    return out
def stirl(j,k):
    return sum((-1)**(k-r)*math.comb(k,r)*r**j for r in range(k+1))
def conv(a,b,d):return [sum((a[k]*b[j-k] for k in range(j+1)),F()) for j in range(d+1)]
def half(t,d):
    return [F(Q(math.comb(2*j,j),4**j))*t**j for j in range(d+1)]
def jet(w,d,sg=Q(1,4)):
    z=w[0];y=[one,vd(0,1/z)]
    for j in range(d-1):
        y.append(mul(1/((j+2)*(j+1)*z*(1-z)),add(mul(j**2+j+sg,y[-2]),mul((j+1)**2*(2*z-1),y[-1]))))
    y=y[:d+1]
    g=[F(1)]+[F(0)]*d
    v=[zero]*(d+1)
    for j in range(d+1):
        v=[add(r,mul(h,y[j])) for r,h in zip(v,g)]
        g=conv(g,[F(0)]+list(w[1:]),d)
    return v
def moments(w,pref,d,sg=Q(1,4)):
    Y=jet(w,d,sg)
    t=[add(*(mul(pref[l-j],Y[j]) for j in range(l+1))) for l in range(d+1)]
    return [add(*(mul(stirl(j,i),t[i]) for i in range(j+1))) for j in range(d+1)]
P0=P
def connection(a,w,sg=Q(1,4)):
    G=-(a.D()/a+P.D()/P)/2
    H=w.D()/w; I=w.D()/(1-w)
    def derivative(v):
        f,g=v
        return (f.D()+G*f+I*sg*g,g.D()+(G+I)*g+H*f)
    return derivative
def reducevecs(a,w,ys,targets,extra=4,sg=Q(1,4),s0=True,show=False,addD=None,returnh=False):
    D=common(ys+targets)
    D=D.gcd(D.derivative())
    if addD is not None:D=lcm(D,addD)
    if show:print('D',S.factor(sym(D)))
    h1=P/D;h2=P/D
    if s0:h2/=w.n.gcd(P.n)
    deg=D.degree()+extra
    hs=[(h1*x**i,F(0)) for i in range(deg+1)]+[(F(0),h2*x**i) for i in range(deg+1)]
    d=connection(a,w,sg)
    xx=[d(v) for v in hs]+ys
    M=matrix(xx+targets)
    if show:print(M.nrows(),M.ncols())
    sols=sol(M,len(targets))
    ans=[]
    for y,z in zip(targets,sols):
        if not z:ans.append(None);continue
        res=add(*(mul(c,t) for c,t in zip(z,xx)),mul(-1,y))
        assert not any(res)
        if returnh:
            G=add(*(mul(c,t) for c,t in zip(z,hs)))
            ans.append((z[len(hs):],G))
        else:ans.append(z[len(hs):])
    return ans

from sympy import Rational as T,sqrt,sympify as sp,factor as f,simplify as simp
import json,re
import sys
from pathlib import Path
if Path("sun_iv.py").is_file():
    sys.path.insert(0,str(Path(".").resolve()))
import sun_iv as si
from flint import ctx as flint_ctx
flint_ctx.prec=768  # Restore the precision needed for the branch test after other examples.
K={2:16,3:27,4:64}
OP={k:[d,1,b,c,M,[B,A],v] for k,d,b,c,M,A,B,v in si.data+si.extra}
OP.update({'IV'+str(j+1):[2,2,b,c,M,[B,A],v] for j,(b,c,M,A,B,v) in enumerate(si.ivrows)})
OP.update({'I5':[2,1,8,-2,256,[6,1],'2*sqrt(8+6*sqrt(2))'],'II13':[3,1,15,-5,-675,[9,2],'7*sqrt(15)/8'],'II14':[3,1,18,-3,-1944,[39,7],'9*sqrt(3)'],'V1':[3,3,62,1,-240**3,[1638,277],'44*sqrt(105)']})
PP={
"I1'":[[50,1],"8/3"],
"I1''":[[100,-4,-7],"-24"],
"I2'":[[30,23],"-20/3"],
"I2''":[[36,-12,1],"-6"],
"I3'":[[110,103],"304"],
"I3''":[[20,28,-11],"-6"],
"I4'":[[238,263],"112*sqrt(3)/3"],
"I4''":[[44,4,-5],"-4*sqrt(3)"],
"I5":[[6,1],"2*sqrt(8 + 6*sqrt(2))"],
"I5'":[[2,3],"-16*2**(1/4)/3 + 2*sqrt(8 + 6*sqrt(2))"],
"I5''":[[4,2,-1],"-3*2**(1/4)/4"],
"II1'":[[3,4],"63*sqrt(3)/40"],
"II2'":[[91,107],"275*sqrt(3)/18"],
"II3'":[[195,83],"9423*sqrt(3)/10"],
"II4'":[[483,-419],"6550*sqrt(3)"],
"II5'":[[666,757],"3475*sqrt(3)/4"],
"II6'":[[8427573,8442107],"125137*sqrt(6)/20"],
"II7'":[[959982231,960422503],"5335011*sqrt(3)/20"],
"II10'":[[99,1],"-688*sqrt(3) + 4624*sqrt(15)/15"],
"II11'":[[45,1],"-157*sqrt(15)/6 + 115*sqrt(3)/2"],
"II12'":[[252,-1],"-21475*sqrt(6)/24 + 2525*sqrt(3)/2"],
"II13":[[9,2],"7*sqrt(15)/8"],
"II13'":[[45,31],"-19*sqrt(15)/8"],
"II14":[[39,7],"9*sqrt(3)"],
"II14'":[[312,263],"-45*sqrt(3)/2"],
"III1'":[[17,18],"77*sqrt(33)/12"],
"III2'":[[4,3],"-sqrt(6)/3"],
"III3'":[[8,9],"154*sqrt(21)/135"],
"III4'":[[3568,4027],"869*sqrt(66)/10"],
"III5'":[[144,1],"-2723*sqrt(210)/60 + 2443*sqrt(42)/24"],
"III6'":[[3496,3709],"182*sqrt(7)"],
"III7'":[[286,229],"1113*sqrt(210)/20"],
"III8'":[[8426,8633],"703*sqrt(114)/20"],
"III9'":[[1608,79],"67849*sqrt(399)/105"],
"III10'":[[134328722,134635283],"93961*sqrt(434)/4"],
"III12'":[[39600310408,39624469807],"1334161*sqrt(817)"],
"IV1'":[[356,288,7],"-304/3"],
"IV2'":[[172,141,-1],"-80/3"],
"IV3'":[[782,771,19],"-90"],
"IV4'":[[34,45,5],"-20*sqrt(2)/3"],
"IV5'":[[106,193,27],"-10*sqrt(6)"],
"IV6'":[[214166,221463,7227],"-9240*sqrt(6)"],
"IV7'":[[112,126,9],"-6*sqrt(15)"],
"IV8'":[[926,995,55],"-60*sqrt(7)"],
"IV9'":[[1136,2962,503],"-90*sqrt(7)"],
"IV10'":[[5488,8414,901],"-294*sqrt(7)"],
"IV11'":[[170,193,11],"-6*sqrt(14)"],
"IV12'":[[104386,108613,4097],"-2040*sqrt(39)"],
"IV13'":[[7880,8217,259],"-144*sqrt(26)"],
"IV14'":[[6152,45391,9989],"-663*sqrt(3)"],
"IV15'":[[147178,2018049,471431],"-3740*sqrt(51)"],
"IV16'":[[1979224,5771627,991993],"-73872*sqrt(10)"],
"IV17'":[[233656,239993,5827],"-4080*sqrt(19)"],
"IV18'":[[5890798,32372979,6727511],"-600704*sqrt(95)/9"],
"IV19'":[[148,272,43],"-28*sqrt(6)"],
"IV20'":[[3332,17056,3599],"-744*sqrt(2)"],
"IV21'":[[11511872,10794676,72929],"-390354*sqrt(7)"],
}
SP={
'I1s':(3,3054600,-16826114,11236485,'-1952307/5'),
'I2s':(3,357600,-239434,401075,'25983/10'),
'I3s':(3,28823880,-740215234,3516311133,'-152854918/3'),
'I4s':(3,1336776,-5896258,4457117,'-188698*sqrt(3)/7'),
'I5a':(1,12,-28,-9,'-4*(sqrt(8+6*sqrt(2))+3*2**(1/4))/3'),
'I5b':(2,162,-969,872,'(708*2**(1/4)-1951*sqrt(8+6*sqrt(2)))/12'),
'I5s':(3,31392,-277274,594637,'(90563*sqrt(8+6*sqrt(2))-221844*2**(1/4))/12'),
'II1s':(3,3401775,-37884933,65097406,'158875*sqrt(3)'),
'II2s':(3,34073404820,-166944861551,136909066683,'-3441159450*sqrt(3)/7'),
'II3s':(3,138317121900,-11341624063599,169057291391203,'-1285805325750*sqrt(3)'),
'II10s':(3,515565,-1452888,614707,'-64*(195423*sqrt(3)+532925*sqrt(15))/98415'),
'II11s':(3,1326294,-4598217,2285731,'-2*(78460655*sqrt(3)+13402757*sqrt(15))/2187'),
'II12s':(3,4076131815,-7828831071,7124292568,'25*(32473732248*sqrt(3)-33657641611*sqrt(6))/91854'),
'II13s':(3,17276571,-9174528,19362029,'159680563*sqrt(15)/3456'),
'II14s':(3,5837598,-6981399,6325061,'11336*sqrt(3)'),
'III5a':(1,133120,-28704,2669,'21*(14481*sqrt(42)+5650*sqrt(210))/256'),
'III5b':(2,2733056,-1413552,-1735253,'63*(26395881*sqrt(42)+13904950*sqrt(210))/40960'),
'III5s':(3,17768990720,-81509977344,73509891901,'189*(181371717913*sqrt(42)-200347079650*sqrt(210))/1310720'),
'IV1s':(3,253607171350,-231835223289,295912225514,'-7110645399/5'),
'IV19s':(3,220693694,-1203431385,1673732470,'-20525967*sqrt(6)/4'),
'V1a':(1,24501204,511623432,-17450401,'-318713456*sqrt(105)/49'),
'V1b':(2,1543522869252,354135873240,3269250841643,'-11867637235544*sqrt(105)/343'),
'V1s':(3,41310253635000948,-37929668348178936,56105265685716343,'-127447736489940892*sqrt(105)/2401'),
'V1c':(0,263893057256556,46715038856064,6234077522125,'-429939571410644*sqrt(105)/343')}

def weights(w,sg,d=5):
    y=[one]
    for j in range(d):
        f,g=y[-1]
        y.append((f.D()*X/ell+sg*w/(1-w)*g,g.D()*X/ell+f+w/(1-w)*g))
    return y
def calc(key,pr=False,cert=False):
    global ell,P
    d,ell,b,c,M,(A,B),v=OP[key]
    P=4*c-(X-b)**2
    w=Q(K[d],M)*X**ell;sg=Q(d-1,d*d)
    mm=weights(w,sg)
    dy=[mm[0],mm[1],vd(0,ell/X),mm[2]]
    targets={}
    for tag,(poly,rhs) in PP.items():
        if tag.rstrip("'")!=key or tag==key:continue
        R=vd(0,(1-w)/(sg*w));L=vd(w-1,2*(w-1));L2=vd(1-w,4*(1-w))
        if tag.endswith("''"):
            a,h,l=poly
            y=add(mul(Q(a,4),one),mul(Q(a+h,2),L),mul(Q(a+2*h+4*l,4),L2))
        elif key.startswith('IV'):
            a,h,l=poly
            b1=Q(h-a-l,3)
            y=add(mul(Q(a,2),one),mul(b1,R),mul(l+Q(a,2)+b1,L))
        else:
            a,h=poly
            y=add(vd(h-a,a),mul(a-h,R))
        targets[tag]=y,rhs
    for tag,(j,a,h,l,rhs) in SP.items():
        if tag[:-1]!=key:continue
        y=add(*(mul(q,mm[j+k]) for k,q in enumerate((l,h,a))))
        if tag=='V1c':y=add(y,*(mul(q,mm[j+k+2]) for k,q in enumerate((l,h,a))))
        targets[tag]=y,rhs
    if key=='V1':targets['V1z']=(add(*(mul(r,t) for r,t in zip([79678364,437210809,995541624,47675628],mm))),'0')
    if not targets:return {}
    out=reducevecs(F(1),w,dy,[v[0] for v in targets.values()],3,sg=sg,returnh=True)
    res={}
    for (tag,(y,rhs)),z in zip(targets.items(),out):
        assert z is not None,tag
        vals,H=z
        a,h,r,j=[T(str(i)) for i in vals]
        if pr:print(tag,[a,h,r,j],simp(sp(rhs)-sp(v)*h/A) if not r and not j else '')
        res[tag]=[a,h,r,j,sp(rhs)]
    return res


from sun_periods import tau,g
def normal(T0,T1,m,h):
    w0,x0,y0=T0;w1,x1,y1=T1
    l=(x1+m*y1)/(x0+m*y0)
    j=w1-l*w0-(y1-l*y0)*h
    return (j,l)
def first(key):
    d,l,b,c,M,(A,B),W=OP[key]
    if key.startswith('IV'):return fourth(int(key[2:])-1)
    if key=='V1':return fifth()
    z=T(K[d],M);D=sqrt(b*b-4*c)*z;R=sqrt(1-2*b*z+D**2)
    alg=S.QQ.algebraic_field(*[x for x in [R,D] if not x.is_Rational])
    z,D,R=map(alg.from_sympy,(z,D,R))
    x,y=(1-R-D)/2,(1-R+D)/2
    if key=='I5':
        U,H=tau(2,2,x/(x-1),y,None,None)
        m=U/(1-x);h=H+m*x/2
        assert not (y*2-1)
        assert not (B+A*h/(m*R))
        assert not ((A*(1+m)/(2*m*R))**2*m/2-alg.from_sympy(S.expand(sp(W)**2)))
    else:
        if key in ('II13','II14'):n=2
        else:n=dict((v[0],t[0]) for v,t in zip(si.data+si.extra,si.orders+si.extra_orders))[key]
        m,h=tau(d,n,x,y,None,None)
        if key in ('II13','II14'):
            N={'II13':5,'II14':7}[key]
            v,k=tau(3,N,x,1-x,None,None)
            assert not (v-1)
            x0=si.arb(1)/2+(-11*si.arb(5).sqrt()/50 if N==5 else (si.arb(21).sqrt()-13*si.arb(3).sqrt())/36)
            si.tau(3,N,x,1-x,x0,1-x0)
            assert not(B+A*((1+m)*k/2-h)/R)
            assert not((A*(1+m)/(2*R))**2*3/(2*m*N)-alg.from_sympy(S.expand(sp(W)**2)))
    Dp=z*z*b/D;Rp=(b*z-1)*z/R
    T0=alg.zero,alg.one/R,alg.one/R
    T1=alg.zero,(-Rp-Dp)/(2*g(x)),(-Rp+Dp)/(2*g(y))
    return [alg.to_sympy(r) for r in normal(T0,T1,m,h)]
def fourth(idx):
    row=si.ivrows[idx];m,N=si.ivorders[idx]
    b,c,M,A,B,C=row
    z=T(16,M);w=z*(b*b-4*c);sq=sqrt((1+w)**2-4*b*b*z)
    V=sqrt((1+w+sq)/2)
    L=[V,sqrt(w),sqrt((1+w-sq)/2)] if M>0 else [V,-sqrt(w*(1+w-sq)/2)]
    alg=S.QQ.algebraic_field(*[x for x in L if not x.is_Rational])
    V,*ws=map(alg.from_sympy,L)
    w,z=map(alg.from_sympy,(w,z))
    J=2*V**2-1-w;r2=V**2-J
    x,y,x2,W2,a,bx,by=si.points4(row,False)
    t,h=tau(2,m,x,y,None,None)
    def calc(w1,d):
        dv=(w1-r2*d)/(2*J);dr=(V**2*d-w1)/(2*J);du=w1/(2*w)
        if M>0:
            U,R=ws
            dx=(V*dv+U*du)/(V+U)-R*dr/(1+R)
            dy=(V*dv-U*du)/(V-U)-R*dr/(1+R)
            if c>0:return -R*dr/(1+R),-2*dx/x,-2*dy/y
            return -(V*dv+U*du)/(V+U),2*dx/x,-2*dy/y
        ur=ws[0]
        def dxy(a):return -(V*dv+a*(du+dr)+(V+a)*2*r2*dr/(1-r2))/(2*(1-r2))
        return r2*dr/(1-r2),dxy(-ur)/g(x),dxy(ur)/g(y)
    T0=calc(w,alg.one);T1=calc(2*b*z,alg.one*2/b)
    assert not any(i*B-j for i,j in zip(T0,(a-A,bx,by)))
    return [alg.to_sympy(r) for r in normal(T0,T1,t,h)]
def fifth():
    P,U=S.symbols('P U')
    pol=17408*P**4+69184*P**3+44640*P**2+9376*P-1
    G=S.groebner([pol,(U**2+P)*(1+31*P/10)-U*(2*P**2-T(31,40))],P,U,order='lex',domain=S.QQ)
    alg=S.QQ.alg_field_from_poly(G[1].as_poly(U))
    a=alg.unit
    p=alg.zero
    for z in (-G[0].subs(P,0)).as_poly(U).all_coeffs():p=p*a+alg.from_sympy(z)
    b=p/a
    x,y=a**3,b**3
    v,h=tau(3,7,x,y,None,None)
    s=a+b;D=1+4*p*s;t=-alg.one/80
    e,f=1-248*t*p,-4*p-248*t*s
    h0,k=2*s-15360*t*t*p,-4-15360*t*t*s
    def calc(i,j):
        det=e*k-f*h0
        ds,dp=(i*k-f*j)/det,(e*j-i*h0)/det
        da=(dp-a*ds)/(b-a)
        db=ds-da
        return 2*(dp*s+p*ds)/D,3*da*a**2/g(x),3*db*b**2/g(y)
    return [alg.to_sympy(r) for r in normal(calc(62*t*D/3,7680*t*t*D/3),calc(t*D,124*t*t*D),v,h)]
def check(key,verbose=False):
    outs=calc(key)
    if not outs:return
    q,l=first(key)
    d,ell,b,c,M,(A,B),w=OP[key]
    if verbose:print(key,q,l)
    ratio=[]
    for t,(a,h,r,j,v) in outs.items():
        coeff=simp(a+r*q-(h+r*l)*B/A)
        rat=simp((h+r*l)/A)
        wt=simp(sp(w)*rat-v)
        assert not coeff and not wt and not j, t
        ratio.append([t,str(rat)])
    return [str(q),str(l),ratio]

tested={k:z for k in OP if (z:=check(k)) is not None}
assert sum(len(v[-1]) for v in tested.values())==79
print('I-V: 54 extra rows from the 2020 list, 24 polynomial rows and one zero identity')
P=P0
from fractions import Fraction as fracQ
from math import comb
data=[(3,1,40,1548,-13500,[0,0,0,7124292568,-7828831071,4076131815],1458),
(4,1,7,4096,-28224,[0,0,3470506],0),(3,3,62,1,-240**3,[0,34900802],0)]
def sums(d,l,b,c,M,a,N=180):
    t=[1,b]
    for n in range(1,l*N):
        t.append(((2*n+1)*b*t[n]-(b*b-4*c)*n*t[n-1])//(n+1))
    return sum(sum(x*n**i for i,x in enumerate(a))*fracQ(t[l*n]*comb(2*n,n)*(comb(3*n,n) if d==3 else comb(4*n,2*n)),M**n) for n in range(N))
for (d,l,b,c,M,a,cp),lb in zip(data,[2631501,53756,-2353596]):
    y=sums(d,l,b,c,M,a)
    if cp:y-=sums(d,l,b,cp,M,a)
    assert lb+fracQ(1,10)<y<lb+fracQ(99,100)
    assert (2*sum(map(abs,a))*180**5*fracQ(3,5)**180/(1-fracQ(3,5)*fracQ(181,180)**5)) < fracQ(1,10**16)


V7={1:(6,2,450,221,28),3:(5,1,484,560,71),4:(7,1,2116,3696,445),5:(3,-3,-108,56,19),6:(171,-171,-5177196,450296,53323),2:(4,9,784,24,5),7:(73,576,434**2,2800512,435257)}
V9={1:((12,16),(9,25),3136,4290,367),2:((-16,20),(-4,32),3136,540,137)}

QS={
1:(1717562453635471595698,-20741022469043431508721,29930651775020896516895,'-1525516918799600750400/7'),
2:(761948702208,-4717770389584,2473620838841,'-49*(1744223791168*sqrt(3)+307854304805*sqrt(6))/46656'),
3:(25818737554793894400,-148156855009332208624,136699546718553502681,'-861143519145937597955*sqrt(7)/1536'),
4:(60405940502779625588736,-194226790034061510982928,113445302068806184048447,'-675829671880947233751995193*sqrt(7)/2458624'),
5:(23575340288,-30724817208,70092391411,'83673484461*sqrt(7)/512'),
6:(10084570997509032944421348793965204251648,-19349061584246199246547660635419016030648,10272620865354618637287798800250376143247,'3506889487729535368666818898433157048375*sqrt(7)/1024'),
7:(8486970607342072180410168982128577900986728448,-33680299486772296440807451280403962121626343552,17329177465492357868335964242267514081171615873,'-1941824970252133568742562638158781654482433600879227*sqrt(6)/28311552'),
8:(4158282880,-22813966696,40778481375,'-29231055627965*sqrt(15)/124416'),
9:(498872838526220266559278065,-7594176317285717732725105481,15117694789961557184766131894,'-2602848822349382206432377936*sqrt(5)/7'),
10:(1921491176698673825280,-2877654926621770908536,2447787507626240957299,'4114638030580119213489*sqrt(15)/7168'),
11:(46821333085900052992621725937920,-71580243731698230860035196766952,47098473251985583734378482612735,'237825864689214465834201682328565*sqrt(5)/3584'),
13:(8566416619450156417918110,-73211973506397665606012003,109289868688706912564582106,'-70662375766828100018060759/24'),
14:(650373941133830880,-11795256486234065124,5657835264086004473,'-49*(16031198128567258016+6632521068118111355*sqrt(5))/2916')}
V8={8:(4,1,-1,-50,40,13,'55*sqrt(15)/9'),9:(7,10,10,3240,1435,113,'1452*sqrt(5)'),10:(8,5,-5,-2430,840,197,'189*sqrt(15)/2'),11:(14,11,-11,-29700,39480,7321,'6795*sqrt(5)')}
W0={1:"2700/7",2:"49*(sqrt(3)+sqrt(6))/9",3:"605*sqrt(7)/3",4:"1587*sqrt(7)/2",5:"9*sqrt(7)",6:"113535*sqrt(7)/2",7:"10406669/(2*sqrt(6))",13:"5390",14:"98*(10+7*sqrt(5))/3"}
rs7={
1:[-(32*u**2 + 88*u + 169)**2/(120*u + 169)**2,256*u*(u - 1)*(8*u - 13)**2/(144*u - 169)**2],
3:[28*u*(7*u - 25)/625,-(2*u**2 + 9*u + 25)**2/(11*u + 25)**2],
4:[-5488*u*(5*u + 121)/(14641*(3*u + 4)**2),-(2*u**2 + 21*u + 121)**2/(23*u + 121)**2],
5:[u - 1,-(2*u**2 - 5*u + 4)**2/(3*u - 4)**2],
6:[-(2*u**2 - 89*u + 1936)**2/(87*u - 1936)**2,(u - 1)*(2500*u**2 - 101761*u + 234256)**2/(25600*u**2 - 218647*u + 234256)**2],
13:[8*u*(2*u - 5)/49,-(2*u - 13)**2/196,-(20*u + 13)**2/(196*(2*u + 1)**2)],
14:[45*(u - 1)/49,9*(u - 1)*(4*u + 5)/49,9*(u + 2)**2*(5*u - 6)/(49*(u - 2)**2)],
2:[4*u*(u-9)/81,8*u*(5*u-9)/(81*(u-2)**2)],
7:[484*u*(121*u-459)/210681]}

QS.update({15:(5939142726,-50217677843,47679239989,'125366398162515*sqrt(2)/644204'),
16:(182075646906594,-658193121766971,498776294291290,'-317993969514116005*sqrt(5)/64827'),
17:(29814661986490996566930,-138270524135932079678425,91756685418870140080439,'-9*(2778571005723952224834213458*sqrt(2)+2335639592156477133727790625*sqrt(14))/30008125')})
V8.update({15:(10,10,121,55296,66,17,'540*sqrt(2)/11'),16:(22,22,441,-80**3,126,31,'880*sqrt(5)/21'),17:(62,62,9025,-288**3,3990,1147,'432*(195*sqrt(14)+94*sqrt(2))/95')})
rs6={15:[-3*u/2,-(u+2)/2,-(u+1)**2/4],16:[-u*(u+3)/4,-(u+2)**2/4],17:[-9*u/2,-(7*u+2)/2,(u-1)*(3*u+1)**2*(9*u+7)/(16*(u+1)**2)]}

def data(k,d=5):
    if k<12 or k in rs6:
        if k<8:
            v,w,M,A,B=V7[k]; l,h=0,4
            rs=rs7[k]
        elif k in rs6:
            t,v,w,M,A,B,T0=V8[k];l,h=t-2*sqrt(w),t+2*sqrt(w)
            if k==15:l,h=h,l
            rs=rs6[k]
        else:
            import sun_viii_five as vi
            t,v,w,M,A,B,T0=V8[k];l,h=t-2,t+2
            if k==9:l,h=h,l
            y=[T(1,2),T(-2,7),T(1,4),T(1,7)][k-8]
            L,r1,r2=vi.common(y)
            rs=[r1[0],r2[0],[-u/4,-256*u*(1-u)*(8*u+7)**2/(176*u+49)**2,(u-1)*(9*u**2-128*u+1344)/(25*(3*u-8)**2),15*(u-1)*(5*u-49)**2/(16*(25*u-49)**2)][k-8]]
        D=v*v-4*w
        s0=T(l,M-D*l);s1=T(h,M-D*h)
        R=sqrt((1+D*s0)*(1+D*s1))
        def ser(t):return [F(t)]+[F(t*(1+D*t)*(D*t)**(i-1)) for i in range(1,d+1)]
        s=[(1-X)*a+X*b for a,b in zip(ser(s0),ser(s1))]
        wk=[(y+z*D)*(16*w) for y,z in zip(s,conv(s,s,d))]
        pr=conv(half(F(D*s0),d),half(F(D*s1),d),d)
        a,b=S.Integer(1),f(1-wk[0].expr())
        if 8<=k<12:assert f(b-L)==0
    else:
        (g,s),(l,h),M,A,B=V9[k-12]
        rs=rs7[k]
        t=l+(h-l)*u
        a,b=[1-4*t*z/M for z in (g,s)]
        R=1
        z=F(1/a-1);x0=F(1-b/a)
        wk=[x0]+[x0*(z+1)*z**(i-1) for i in range(1,d+1)]
        pr=half(z,d)
    return a,b,wk,pr,R,A,B,rs
def roots(z):
    if not z:return 1
    return S.Poly(z,u).count_roots(0,1)
def fine(z):
    return not roots(f(z).as_numer_denom()[1])
def rt(z):
    t,F=S.factor_list(z,u)
    assert all(e%2==0 for h,e in F)
    return t,S.prod(h**(e//2) for h,e in F)
def shape(r,a,b):
    v=f(-r*(r+a)*(r+b)/(u*(1-u)))
    (s,A),(t,B)=[rt(w) for w in v.as_numer_denom()]
    d,h=S.prod(k for k,e in S.factorint(int(s*t)).items() if e%2),S.prod(k**(e//2) for k,e in S.factorint(int(s*t)).items())
    H=f(h*A/(t*B))
    assert f(d*H**2-v)==0
    return S.Integer(d),H
def sect(a,b,r):
    d,H=shape(r,a,b)
    fl=0
    if not fine(r) or r.subs(u,T(1,2))>=0: return None
    if roots(r.as_numer_denom()[0])>sum(r.subs(u,e)==0 for e in (0,1)):return None
    for e in (0,1):
        if r.subs(u,e)==0:
            s=f(-r/(u*(1-u))).subs(u,e)
            if not s>0:return None
            fl+=(2*e-1)*H.subs(u,e)/sqrt(s*(a*b).subs(u,e))
    return (r,H,d,fl)
def rv(a,b,r):
    row=sect(a,b,r)
    if not row:return None
    r,H,delta,flux=row[:4]
    sign=S.sign(H.as_leading_term(u).subs(u,1))
    H=F(H*sign);r=F(r)
    def j(g):
        return P*H*(g.D()-g*r.D()/r)/(g+r)
    a,b=F(a),F(b)
    return (j(a)/(2*a),(a*j(b)-b*j(a))/(a*(a-b))),flux*sign
def verify(k,show=False):
    a,b,wk,pr,R,A,B,rs=data(k)
    n=k
    ys=[];fl=[]
    for r in rs:
        c=rv(a,b,r)
        assert c is not None
        ys.append(c[0]);fl.append(c[1]*R)
    mm=moments(wk,pr,5)
    E,F1,G,H=QS[n]
    base=add(mul(B,mm[0]),mul(A,mm[1]))
    target=add(mul(E,mm[5]),mul(F1,mm[4]),mul(G,mm[3]))
    wt=S.sympify(W0[n] if n in W0 else V8[n][-1])
    out=reducevecs(F(a),wk[0],ys+[base],[base,target],2,show=show)
    assert all(y is not None for y in out)
    assert not out[1][-1] or k==7
    for i,t in enumerate(out):
        if t:
            v=S.simplify(sum(T(str(m))*w for m,w in zip(t,fl+[wt])))
            chk=S.simplify(v-(wt if i==0 else S.sympify(H)))
            if show or chk:print('wt',k,i,t,chk)
            assert chk==0
for k in QS:verify(k)
print('VI-IX: all 16 polynomial identities')
```
