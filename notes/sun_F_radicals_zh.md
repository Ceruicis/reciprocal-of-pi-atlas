# F11、F12 的代数配方与实积分的支

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

沿用[正文](sun_F_square_zh.md)的记号。原式见[孙智伟 2020 年稿 (5.3)、(5.4)](https://arxiv.org/pdf/2009.04379#page=16)，也见[孙智伟的 MathOverflow 帖子](https://mathoverflow.net/q/369569)。这两个点的 $M$ 是负数。$0<u\le1$ 时，$D(x)=x^3+(ax+b)^2$ 只有一个实根 $e$，积分仍取 $x\le e$。

## 配方的来源

从 $D(r)=(ar+b)^2+r^3$ 出发，令
$$
r=-h^2+\delta P g^2,\qquad ar+b=h^3+3h\delta P g^2.
$$
这相当于在二次扩张中对 $h+g\sqrt{\delta P}$ 取三次方。消去 $g$ 即得
$$
r=\frac{b-4h^3}{3h-a},\qquad
\delta P g^2=\frac{b-(a+h)h^2}{3h-a},\qquad
H=(4h^2+r)g.
\tag{8}
$$
于是 $D(r)=\delta P H^2$。若 $3h-a$ 在普通点有一个单零点，右侧要求分子也消失，故该点应是 $4a^3-27b$ 的零点。F11、F12 各有一个很小的有理零点 $d$，分别为 2、5。为让 $r$ 在 $u=0$ 有单极点，试取
$$
3h-a=\lambda u(u-d)/q,\qquad q=1+\mu u.
$$
在相应数域中配平方后得到下表。$v$ 遍历最小多项式的全部根。

| 行 | 多项式 | $\mu$ | $\lambda$ | $m$ |
|---|---|---|---|---|
| F11 | $v^2-10$ | $689/(64v-514)$ | $5(64v+175)/(4(64v-514))$ | $12v/5-3$ |
| F12 | $v^3-75v-290$ | $645/(17v^2-110v-1360)$ | $-(5v^2-2v-400)/(2(17v^2-110v-1360))$ | $-v/4-1$ |

写 $c=4/(27d\lambda)$，$\delta=1/c$。定义 $g$ 时取 $ug\to c$。精确计算可用
$$
B=(uq)^2 c(r+h^2)/P,\qquad
l=B'(0)/(2c),\qquad k=(B''(0)/2-l^2)/(2c).
$$
此时 $B=(c+lu+ku^2)^2$，故 $g=(c+lu+ku^2)/(uq)$。在正文 (7) 取曲线项为
$$
\operatorname{Tr}_{\mathbb Q(v)/\mathbb Q}\big(m(A_r,C_r)\big).
$$
文末代码按 $1,v,\ldots$ 展开域迹，验证 (4)、(7)、(8)。取迹后求得的全导数系数仍为有理函数。

## 三种边界

对所有嵌入，$r\sim c/u$ 且 $H\sim c^2/u^2$。若 $c$ 不在负实轴上，正文的无穷远计算给出起点常数 $\sqrt c$，取实部为正的平方根。事实上在无穷远减去首项后，所需的积分是
$\int_0^\infty y^{-1/2}/(y+r)\,dy=\pi/\sqrt r$，此式从 $r>0$ 解析延拓。终点若为 $r(1)=e(1)$ 且 $H(1)>0$，则终端常数为 $-\sqrt c$。若 $r(1)$ 非实，终端常数为零。

**实根给出的正平方类。** F11 取 $v=-\sqrt{10}$，F12 取唯一实根 $s$。此时 $c>0$，$q$ 和 $u^2q^3 H$ 在闭区间均为正，终点的 $r$ 是唯一实根。因此开区间有 $r>e$，并且 $\Phi=-2\sqrt c$。

**F11 的另一个实嵌入。** 在 $v=\sqrt{10}$ 时 $c<0$，取积分的实主值。固定 $u$，置 $t=e-x$，写 $-D(e-t)=t\,Q(t)$，则 $Q(t)>0$。在 $r<e$ 时令 $s_0=e-r$。由
$$
\operatorname{PV}\int_0^\infty\frac{dt}{\sqrt t(t-s_0)}=0,
$$
可以将核中的 $Q(t)^{-1/2}$ 换成 $Q(t)^{-1/2}-Q(s_0)^{-1/2}$，因而实部在 $s_0=0$ 处也正则。这个主值等于从割线上方或下方取极限的实部，所以 (6) 对它仍成立。当 $r$ 趋于负无穷时，改用 $y=1/t$，再用
$$
\frac1{x-r}=-\frac1{r-e}+\frac1{(r-e)^2}\frac1{y+1/(r-e)}
$$
作同样的相减，得到实主值在该处关于 $1/(r-e)$ 的解析展开。乘上 $\sqrt P H$，两个端点都只有半整数次幂，开区间至多有亚纯极点，后者由 (7) 的正则导数消去。因此该支的常数项差为零。

**F12 的复共轭对。** 设非实根为 $\alpha,\bar\alpha$。为了直接使用积分，须确认 $r_\alpha$ 不落在 $(-\infty,e]$ 上。写 $r=r_0+r_1 v+r_2 v^2$，$r_j\in\mathbb Q(u)$。因 $\alpha+\bar\alpha=-s$，虚部只可能在 $r_1-sr_2=0$ 时消失。此时
$$
r_\alpha=r_0-(s^2-75)r_2.
$$
文末的有理区间检查表明，这只可能发生在 $373/1000<u<374/1000$，在那里上式大于 $-11/20$ 且 $D(-11/20)>0$。所以经过实轴时仍在积分段之外。$q_\alpha$ 在实区间无零点，且 $r_\alpha(1)$ 非实。因此这两个嵌入各给 $\Phi=-\sqrt c$。

## 合并常数

F11 只有 $v=-\sqrt{10}$ 的一项。$m<0$，并且
$$
4m^2c=\frac{576}{625}(375-120v),
$$
从而 $\Lambda=-2m\sqrt c=24\sqrt{375+120\sqrt{10}}/25$。

F12 设 $y(v)=(v^2+5v-5)/45$。模 $v^3-75v-290$ 有 $2m^2c=y(v)^2$。实支上 $-m\sqrt c=y(s)/\sqrt2$。非实支上 $-m\sqrt c=-y(v)/\sqrt2$，因为 $y(v)/m$ 的实部为正。可用 $\operatorname{Re}v=-s/2$、$|v|^2=s^2-75$ 及 $10.17<s<10.18$ 检查符号。又 $\operatorname{Tr} y=3$，所以
$$
\Lambda=\frac{2y(s)-y(\alpha)-y(\bar\alpha)}{\sqrt2}
=\frac{3y(s)-3}{\sqrt2}
=\frac{\sqrt{30(10+s)}}5.
$$
末步平方后由 $s^3=75s+290$ 直接得到，两边为正。

## 核验

在本目录执行。只复用[前一份附录](sun_F_check_zh.md)的函数定义。区间判号把每个有理小区间 $[a,b]$ 写成 $u=(a+bt)/(1+t)$，清分母后以同号系数证明在 $t\ge0$ 时不变号。数域中的运算使用有理函数的二元组或三元组。

```python
from pathlib import Path
source=Path('sun_F_check_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1]
exec(source.split('for i in targets:verify(i)')[0])
class E:
    N=2
    def __init__(s,a):
        if type(a)==E:s.v=a.v
        elif type(a) in (tuple,list):s.v=tuple(F(t) for t in a)
        else:s.v=(F(a),)+(F(0),)*(s.N-1)
    def __add__(s,g):return E([j+k for j,k in zip(s.v,E(g).v)])
    __radd__=__add__
    def __neg__(s):return E([-j for j in s.v])
    def __sub__(s,g):return s+-E(g)
    def __rsub__(s,g):return -s+g
    def __bool__(s):return any(s.v)
    def __mul__(s,g):
        t=conv(s.v+(F(0),)*(s.N-1),E(g).v+(F(0),)*(s.N-1),2*s.N-2)
        if s.N==2:return E([t[0]+10*t[2],t[1]])
        return E([t[0]+290*t[3],t[1]+75*t[3]+290*t[4],t[2]+75*t[4]])
    __rmul__=__mul__
    def inv(s):
        if s.N==2:
            a,b=s.v;z=E([a,-b])
        else:
            a,b,c=s.v
            z=E([(a+75*c)**2-b*(75*b+290*c),c*(75*b+290*c)-b*(a+75*c),b*b-c*(a+75*c)])
        v=(s*z).v
        assert not any(v[1:]) and v[0]
        return E([t/v[0] for t in z.v])
    def __truediv__(s,g):return s*E(g).inv()
    def __rtruediv__(s,g):return s.inv()*g
    def __pow__(s,j):
        if j<0:return s.inv()**(-j)
        w=E(1)
        for _ in range(j):w=w*s
        return w
    def D(s):return E([t.D() for t in s.v])
    def val(s,x0):return E([t.n(x0)/t.d(x0) for t in s.v])
    def expr(s):return sum(f(t.expr())*S.Symbol('v')**j for j,t in enumerate(s.v))
    def __str__(s):return str(s.expr())
    __repr__=__str__
    def tr(s):return 2*s.v[0] if s.N==2 else 3*s.v[0]+150*s.v[2]
def alg(i,pr=False):
    E.N=i-9
    v=E([0,1] if i==11 else [0,1,0]);e=2 if i==11 else 5
    x=E(X);a,b=map(E,coeffs(i));q=1+x*(689/(64*v-514) if i==11 else 645/(17*v**2-110*v-1360))
    lm=5*(64*v+175)/(4*(64*v-514)) if i==11 else -(5*v**2-2*v-400)/(2*(17*v**2-110*v-1360))
    c=4/(27*e*lm)
    h=(a+lm*x*(x-e)/q)/3
    r=(b-4*h**3)/(3*h-a)
    g2=(r+h**2)*c/P
    w=g2*(q*x)**2
    l=w.D().val(0)/(2*c)
    m=(w.D().D().val(0)/2-l**2)/(2*c)
    g=(c+l*x+m*x**2)/(x*q)
    assert not g**2-g2
    H=(4*h**2+r)*g
    D=(a*r+b)**2+r**3
    assert not (H**2*P/c-D)
    if pr:print('c,l,lm,q,r(1),H(1)',c,l,lm,q,r.val(1),H.val(1),m)
    R=D.D()/D;Z=H*P
    j=-R
    l1=2*a*a.D()+3*r.D()-(a**2+r)*R
    t=2*(a*b).D()+2*a*a*r.D()-2*a*b*R+r*l1
    A=Z*(a*t-b*l1)/(2*a*b**2)
    C=Z*(-2*a**4*t+2*a**3*b*l1-2*a**2*b**2*j+12*a*b*t-9*b**2*l1)/(6*a*b**3)
    return (A,C),c,l,h,r,H,q,v
def calg(i,pr=False):
    (A,C),c,l,h,r,H,q,v=alg(i,pr)
    a2,w,Y=jets(i)
    _,_,B,K,_=dat[i]
    vs=[((A*v**j).tr(),(C*v**j).tr()) for j in range(E.N)]
    out=reducevecs(a2,w,vs,[add(mul(B,Y[1]),mul(K,Y[0]))],extra=4,sg=Q(2,9),show=pr,returnh=True,addD=P.n*a2.n)
    assert out[0] is not None
    M=E(out[0][0])
    return M,c,l,h,r,H,q,v

V=S.symbols('v')
def signbox(p,aa,bb,lo,hi,N):
    # check strictly one sign by subdivisions and the positive ray
    p=S.Poly(S.cancel(p),u,domain="QQ[v]")
    n=p.degree()
    def test(t):
        z=S.Poly(t,V)
        vals=[(a*lo**i,a*hi**i) for (i,),a in z.terms()]
        x=sum(min(g) for g in vals);y=sum(max(g) for g in vals)
        return 1 if x>0 else -1 if y<0 else 0
    prev=None
    for j in range(N):
        a=aa+(bb-aa)*T(j,N);b=a+(bb-aa)/N
        v=p.shift(a)
        vv=[v.nth(i)*(b-a)**i for i in range(n+1)]
        coeffs=[sum(vv[l]*math.comb(n-l,k-l) for l in range(k+1)) for k in range(n+1)]
        for c0 in coeffs:
            w=test(c0)
            if w==0 or (prev is not None and prev!=w):return 0
            prev=w
    return prev
def exact(i):
    M,c,l,h,r,H,q,v=calg(i)
    if i==11:
        lo,hi=T(-31622776601684,10**13),T(-31622776601683,10**13)
        assert lo**2>10>hi**2
        assert not (M-(12*v/5-3)) and not (4*M**2*c-T(576,625)*(375-120*v))
    else:
        lo,hi=T(10173730182895,10**12),T(10173730182896,10**12)
        assert lo**3-75*lo-290<0<hi**3-75*hi-290
        y=(v**2+5*v-5)/45
        assert not (M+v/4+1) and not (y**2-2*M**2*c)
        assert not ((3*y-3)**2/2-6*(10+v)/5)
    assert not (r.val(1)**3+(r.val(1)*(1-4*dat[i][0]*T(1,dat[i][1]))+16*T(1,dat[i][1]))**2)
    def sg(p,a=0,b=1,N=8):return signbox(p,a,b,lo,hi,N)
    assert sg(c.expr())==1 and sg(q.expr())==1
    HH=H*q**3*E(X)**2
    assert all(y.d.degree()==0 for y in HH.v) and sg(HH.expr(),N=32)==1
    if i==12:
        r0,r1,r2=[x.expr() for x in r.v]
        W,D=f(r1-V*r2).as_numer_denom()
        B,G=f(r0-(V**2-75)*r2).as_numer_denom()
        assert sg(S.cancel(D/u))==sg(S.cancel(G/u))==1
        a=T(373,1000);b=T(374,1000)
        assert sg(W,0,a,16)*sg(W,b,1,24)==-1
        assert sg(B+T(11,20)*G,a,b)==1
        t=-T(11,20)
        assert sg(t**3+(t*(1-u/2)-u/10)**2,a,b)==1
    print(i,'OK')
for i in (11,12):exact(i)
```
