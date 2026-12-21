# 五条 Apéry 多项式级数的配平方证明

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

孙智伟[早期总表](https://arxiv.org/pdf/1102.5649v47) (2.1)–(2.3)、(6.1)–(6.2) 可以用一套三次曲线处理。[Zudilin 的文章末节](https://arxiv.org/pdf/1210.2493)指出这五式可从两种生成函数变换出发。下面从原积分直接得到权重与常数。

令 $A_n(v)=\sum_{k=0}^n\binom nk^2\binom{n+k}k v^k$。原表前三式的 $a_n(x)=x^n A_n(1/x)$。统一写成
$$
\boxed{\displaystyle\sum_{n\ge0}\binom{2n}n A_n(v)q^n(An+B)=\frac{\Lambda}{\pi}.}
$$

| 行 | 原式 | $v$ | $q$ | $An+B$ | $\Lambda$ |
|---|---|---:|---:|---|---|
| 1 | 2.1 | $-1/8$ | $-1/12$ | $13n+4$ | $9\sqrt2/2$ |
| 2 | 2.2 | $-1/32$ | $-1/36$ | $290n+61$ | $99\sqrt2$ |
| 3 | 2.3 | $1/64$ | $1/60$ | $962n+137$ | $252\sqrt5$ |
| 4 | 6.1 | $-27$ | $1/676$ | $114n+31$ | $338\sqrt3/11$ |
| 5 | 6.2 | $27$ | $1/784$ | $930n+143$ | $980\sqrt3$ |

## 积分与三次曲线

设 $P=u(1-u),\ z=4qu$。利用 Legendre 多项式的展开 $P_n(1+2t)=\sum_k\binom nk\binom{n+k}k t^k$ 及母函数，有
$$
\Pi(u)=\sum_{n\ge0} A_n(v)z^n
=\operatorname{CT}_s\left[(1-z(1+s))^2-4vz(1+s)/s\right]^{-1/2}.
$$
代入 $x=-4vz/s$，根号内乘 $x^2$ 得
$$
D(x)=x^3+[(1-z)^2-4vz]x^2+8vz^2(1-z)x+16v^2z^4 .
$$
记 $e$ 为最小实根。取 $u$ 近零，围住原点附近的两根，取 $u=0$ 时常数项为 $1$ 的支。割线积分给出
$$
\Pi(u)=\frac1\pi\int_{-\infty}^e\frac{dx}{\sqrt{-D(x)}}.
$$
具体地，三根实且相异时，两小根之间的周期与从 $-\infty$ 到最小根的周期相等，见[$F_n$ 证明 (3)](sun_F_square_zh.md)。两小根为共轭对时，上式由参数解析延拓得到。也可先固定小的正 $z$，让 $v$ 从正值经过零，外侧割线与围住两小根的圆均保持正则。五行的判别式除去 $u^5$ 后在闭单位圆盘都无零点，见文末 Schur 检验。因此原点解析支在稍大的圆盘单值解析，沿 $0\le u\le1$ 仍取上述实周期。

由 $\binom{2n}n=\pi^{-1}\int_0^1(4u)^n du/\sqrt P$，所求常数满足
$$
\Lambda=\int_0^1(Au\Pi'+B\Pi)\frac{du}{\sqrt P}.
$$

## 两条曲线与一个边界

沿用[一般三次曲线的 (1)–(3)](sun_higher_cubic_zh.md)。为每行选两条有理函数 $r_i$，使 $D(r_i)=\delta_i P H_i^2$，取 $H_i(0^+)>0$。记
$$
I_i=\frac{\sqrt P H_i}{\pi}\int_{-\infty}^e\frac{dx}{(x-r_i)\sqrt{-D(x)}} .
$$
极点在割线上时取实主值。下表给出的有理数满足
$$
\frac{Au\Pi'+B\Pi}{\sqrt P}
=\frac{d}{du}\left(m_1 I_1+m_2 I_2+\frac{p(u)\Pi}{\sqrt P}\right).
\tag{1}
$$
$p$ 是有理函数。结尾直接给出十条 $r_i$，从配平方分解出 $\delta_i,H_i$，再计算 $p,m_i$ 并代回 (1)。最后一列 $\phi_2$ 是 $I_2$ 的终端与初端常数项之差。

| 行 | $(\delta_1,\delta_2)$ | $m_1$ | $m_2$ | $(r_2(0),r_2(1))$ | $\phi_2$ |
|---|---|---:|---:|---|---|
| 1 | $(-6,2)$ | $-6$ | $-9/2$ | $(+\infty,+\infty)$ | $-2/\sqrt2$ |
| 2 | $(-2,2)$ | $-72$ | $-198$ | $(+\infty,1/648)$ | $-1/\sqrt2$ |
| 3 | $(-15,5)$ | $-600$ | $-1260$ | $(+\infty,-1/3600)$ | $-1/\sqrt5$ |
| 4 | $(-1,3)$ | $-676/33$ | $1014/11$ | $(0,+\infty)$ | $1/\sqrt3$ |
| 5 | $(-1,3)$ | $-784/3$ | $2940$ | $(-1,-9/784)$ | $1/\sqrt3$ |

以 (2.2) 为例，配方很短，
$$
\begin{aligned}
r_1&=\frac{u^3+288u^2-2592u+23328}{23328(u-1)},\\
r_2&=\frac{1089u^4-5720u^3+19512u^2-25920u+11664}{648u(11u+14)^2},\\
H_2&=-\frac{45859u^5-101310u^4-1236168u^3+3394224u^2-1644624u-629856}{11664u^2(11u+14)^3},\\
p&=-\frac{187u^3-5537u^2-57u+1782}{3(11u+14)} .
\end{aligned}
$$
选择 $r_2$ 时，$u=0$ 处的极点给出所需边界，$u=1$ 处选 $D(x)=(648x-1)(648x^2+792x-1)/419904$ 的有理根。可设 $r_2=N(u)/(uG(u)^2)$，$\deg N\le4,\ \deg G=1$。令 $D(r_2)/(2P)$ 为平方即可找到表中解。

说明 (1) 的边界。每行 $r_1(0)=e(0)=-1,\ r_1(1^-)=-\infty$，且 $H_1$ 在开区间非零，所以 $r_1<e$。此支的主值两端没有常数项。确切地说，在分支点附近取局部参数 $s^2=e-x$，奇异部分是光滑偶函数乘 $ds/(s^2-\epsilon)$。将分子减去 $s^2=\epsilon$ 处的值，余项正则，减去的一项的实主值在 $\epsilon=0$ 也解析，因
$$
\operatorname{PV}\int_0^b\frac{ds}{s^2-\epsilon}
=\frac1{2\sqrt{\epsilon}}\log\frac{b-\sqrt{\epsilon}}{b+\sqrt{\epsilon}}.
$$
在无穷远取 $s^2=1/(e-x)$ 同理。乘上 $\sqrt P H_1$ 后只剩半整数幂。主值是绕过极点的闭路积分的实部，(1) 在内部仍成立。$p\Pi/\sqrt P$ 的常数项同样为零。

第二支在开区间满足 $r_2>e$。前三行可由 $3r_2+[x^2]D>0$ 和 $e\le-[x^2]D/3$ 看出，第四行只有一个实根，直接由 $r_2>0$ 看出。第五行 $H_2$ 在内部不为零且 $D(r_2)>0$。对有限且与 $e$ 分离的端点，常数为零。若 $r_2\to e$，常数是 $-\operatorname{sgn}(H_2)/\sqrt{\delta_2}$。若 $r_2\to+\infty$，减去 $-1/r_2$ 后缩放，常数是 $\operatorname{sgn}(H_2)/\sqrt{\delta_2}$，详见[$F_n$ 的端点计算](sun_F_square_zh.md)。第一行 $H_2(1^-)<0$，其余四行均为正。组合的导数可积，故只有表中常数项留下。这样 $\Lambda=m_2\phi_2$，特别是第二行得到 $(-198)(-1/\sqrt2)=99\sqrt2$。

## 精确核验

从本目录执行，依赖 [三次曲线的有理函数核验](sun_higher_cubic_zh.md)及其引用的两个Markdown 文件。消元使用的是恒等式 (1) 的系数，所有等式均在有理函数域中验证。

```python
from pathlib import Path
source=Path('sun_higher_cubic_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1]
exec(source[:source.index('def check_core')])
adat={1:(T(-1,8),T(-1,12),13,4,2),2:(T(-1,32),T(-1,36),290,61,2),3:(T(1,64),T(1,60),962,137,5),4:(-27,T(1,676),114,31,3),5:(27,T(1,784),930,143,3)}
def cd(i):
    v,M,*_=adat[i]
    z=4*M*u
    return f((1-z)**2-4*v*z), f(8*(1-z)*v*z*z), f((4*v*z**2)**2)

rs=[
 ((u**3 + 24*u**2 - 72*u + 216)/(216*(u - 1)),
  -(729*u**8 - 2376*u**7 + 5544*u**6 - 8256*u**5 + 8496*u**4 - 6912*u**3 + 4224*u**2 - 1536*u + 256)/(288*u*(u - 1)*(3*u**2 - 2*u - 4)**2)),
 ((u**3 + 288*u**2 - 2592*u + 23328)/(23328*(u - 1)),
  (1089*u**4 - 5720*u**3 + 19512*u**2 - 25920*u + 11664)/(648*u*(11*u + 14)**2)),
 ((u**3 + 960*u**2 + 14400*u + 216000)/(216000*(u - 1)),
  -(137781*u**5 - 1416420*u**4 + 5803200*u**3 - 10896000*u**2 + 9600000*u - 3200000)/(3600*u*(69*u + 100)**2)),
 ((1431*u**2 + 13689*u + 28561)/(28561*(u - 1)),
  -108*u**2*(2704*u**2 + 376*u + 169)/(28561*(u - 1)*(4*u - 13)**2)),
 ((1485*u**2 - 15876*u + 38416)/(38416*(u - 1)),
  -(637*u**2 - 1412*u + 784)/784),
]
def schur(d):
    c=S.Poly(d,u).all_coeffs()[::-1]
    while len(c)>1:
        assert abs(c[0])>abs(c[-1])
        c=[c[0]*a-c[-1]*b for a,b in zip(c,c[::-1])][:-1]
def no_zeros(g):
    w=S.Poly(g,u)
    assert not w.is_zero
    for h in (S.Poly(u,u),S.Poly(u-1,u)):
        while w.rem(h).is_zero:w=w.exquo(h)
    assert w.count_roots(0,1)==0
def end(g,h=0):
    return plus(f(g.subs(u,1-u) if h else g))
def check(i):
    v,M,A,B,delta=adat[i]
    a,b,c=cd(i)
    t=S.symbols('t')
    D=t**3+a*t**2+b*t+c
    schur(f(S.discriminant(D,t)/u**5))
    r1,r2=rs[i-1]
    for r in r1,r2:no_zeros(f(r).as_numer_denom()[1])
    pr=pair(F(a),F(b),F(c))
    y,d1,h1=vectorC(F(a),F(b),F(c),F(r1),pr)
    w,d2,h2=vectorC(F(a),F(b),F(c),F(r2),pr)
    assert d1==[-6,-2,-15,-1,-1][i-1] and d2==delta
    assert r1.subs(u,0)==-1 and f((1-u)*r1).subs(u,1)<0
    for v0 in f(h1).as_numer_denom():no_zeros(v0)
    no_zeros(f(h2).as_numer_denom()[1])
    if i<5:
        no_zeros(f(3*r2+a).as_numer_denom()[0])
        assert end(3*r2+a)>0
    else:no_zeros(f(h2).as_numer_denom()[0]);assert r2.subs(u,0)==-1
    assert end(h2)>0 and end(h2,1)==(-1 if i==1 else 1)
    assert all(f(h2).as_numer_denom()[1].subs(u,t0)!=0 or
               f(r2).as_numer_denom()[1].subs(u,t0)==0 for t0 in (0,1))
    if i<=3:assert f(u*r2).subs(u,0)>0
    if i in (1,4):assert f((1-u)*r2).subs(u,1)>0
    if i==4:assert r2.subs(u,0)==0
    if i in (2,3,5):assert S.simplify(r2.subs(u,1)-[0,T(1,648),-T(1,3600),0,-T(9,784)][i-1])==0
    op=connectionC(F(a),F(b),F(c),pr)
    target=add(mul(B,one),mul(X*A,op(one)))
    m,p,q=solveC(op,[y,w],[target])[0]
    assert not q and nz(sym(p.d))
    phi=[-2,-1,-1,1,1][i-1]/sqrt(delta)
    assert S.simplify(phi*T(str(m[1]))-[9*sqrt(2)/2,99*sqrt(2),252*sqrt(5),338*sqrt(3)/11,980*sqrt(3)][i-1])==0
    print(i,m,p,phi)
for i in range(1,6):check(i)
```
