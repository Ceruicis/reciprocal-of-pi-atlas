# 三条带一次或二次分母的二项式级数

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

下面沿用[孙智伟 2026 年导数稿](https://arxiv.org/pdf/2603.29973)中的 $g_4,g_{11},g_{12}$ 编号，记其未求导级数为 $G_i$。来源分别为[早期版本中的 $729$ 式](https://arxiv.org/pdf/2307.03086v6)、[第二篇的 (5.20) 和 (5.34)](https://arxiv.org/pdf/2307.03086)。要证
$$
\begin{aligned}
G_4&=\sum_{n\ge0}\frac{(66n^2+37n+4)\binom{3n}n^2\binom{4n}n}{(2n+1)729^n}
=\frac{27\sqrt3}{2\pi},\\
G_{11}&=\sum_{n\ge0}\frac{(360n^3+612n^2+230n+15)\binom{3n}n\binom{6n}{3n}^2}{(3n+1)(3n+2)2^{15n}}
=\frac{32\sqrt2}{\pi},\\
G_{12}&=\sum_{n\ge0}\frac{(28n^2+10n+1)\binom{2n}n^5}{(6n+1)(-64)^n\binom{3n}n\binom{6n}{3n}}
=\frac3\pi.
\end{aligned}
$$

前两式分别是图谱的 [DC060](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DCR/DC060) 和 [DC134](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DCT/DC134)。第二式的原核在 $n=0$ 取 $1/2$，所以总表的 Pochhammer 写法在两端同时乘了 $2$。这里把[通式证明](circle_hour_proof_zh.md)专门化，给出可单独核对的计算。第三式先按 Hou 与 Sun 的 WZ 变换降阶，再给出一组四次有理映射的平方证书。

## $G_4$ 的三重覆盖

设
$$
E=1+w+w^2,\quad x=\frac{w^3}{w^3-1},\quad
P=\frac{4E^2}{27w^2},\quad Q=-\frac{4(1-w)^3E}{27w},\quad
f=\frac{2w^3-2w^2+w+2}{w}.
$$
这里有两个关键恒等式
$$
PQ=\frac{16}{729x(1-x)^2},\qquad 1-P-Q=-\frac{f^2}{27}.
$$
取 $|x|=1/3$ 的全部 $w$ 原像，取 $|y|=\sqrt{|Q/P|}$。由于 $4|PQ|\le16/27$，$H=1-Py-Q/y$ 可取主平方根。记
$$
J=2f'Q-fQ'+y(fP'-2f'P)=\frac{y(2Hf'-fH_w)}{y-1},
$$
撇号为 $w$ 导数。令
$$
T=\frac1{(2\pi i)^2}\iint\frac{J}{H^{3/2}}dw\wedge\frac{dy}y.
$$
被积微分等于 $2\,d[(f/\sqrt H)\,dy/(y-1)]$。若需要，可将 $y$ 的半径同时乘一足够接近 $1$ 的常数，使与 $y=1$ 的交点横截。积分值由连续变形或下述取系数不变。挖去交点小圆盘，再用 Stokes 公式。每点的 $f/\sqrt H$ 都是 $\pm i\sqrt{27}$，每个小圆的绕数为 $\pm1$，故 $T\in(\sqrt{27}/\pi)\mathbb Z$。

另一方面，若 $J=J_0+yJ_1$，沿三个 $w$ 原像作和，有
$$
\sum J_0\frac{dw}{dx}=\frac{16}{9x(1-x)^2},\quad
\sum J_1Q\frac{dw}{dx}=\frac{32}{729x^2(1-x)^3}.
$$
取 $y$ 常数项后再取 $x$ 留数，得到
$$
T=\sum_{n\ge0}\left(\frac{16}{729}\right)^n
\left[\frac{16(3/2)_{2n}}{9(n!)^2}\binom{3n+1}n
+\frac{32(3/2)_{2n+1}}{729\,n!(n+1)!}\binom{3n+3}{n+1}\right].
$$
第二项下标平移一位，对同一个二项式核留下的权重是
$\frac{16}9(4n+1)(3n+1)+4n(2n+1)=\frac49(66n^2+37n+4)$。故 $T=4G_4/9$。$G_4$ 第一项等于 $4$，第二项小于 $2$，相邻项之比小于 $16/27$，从而 $4<G_4<9$。唯一可能的整数是 $T\pi/\sqrt{27}=2$。

## $G_{11}$ 的两个交点

记
$$
U=1-x,\quad w=-\frac{U^2Y^3}{4x},\quad V=1-w,\quad
S=\frac{V}{2UY},\quad D^2=UV(1-S),\quad F=\frac{(x+1)(3x-1)}x .
$$
代 $Y=1$ 便得 $D^2=-F^2/32$。取 $|x|=1/2$，$w=z/(z-1),\ |z|=1/3$，并取全部三张 $Y$ 支。因
$$
|S|^3=\left|\frac{(1-w)^3}{32x(1-x)w}\right|\le\frac{27}{32},
$$
$U,V,1-S$ 的平方根均可取主支。记 $\theta=x\partial_x$，求导时固定 $Y$，令
$$
N=\frac{YV(1-S)}{Y-1}\left(2\theta F-F\frac{\theta D^2}{D^2}\right),\qquad
T=\frac1{(2\pi i)^2}\iint\frac{N}{D V(1-S)}\frac{dx}x\wedge\frac{dY}Y.
$$
被积微分等于 $2\,d[(F/D)\,dY/(Y-1)]$。条件 $Y=1$ 等价于 $z=(1-x)^2/(1+x)^2$。由两个半径可知 $\Re x=5/16$，有且仅有两个共轭交点，沿 $x$ 圆周该模长的导数非零，故均横截。两点的绕数相反，$F/D=\pm i\sqrt{32}$ 的值共轭。因此 $|T|=8\sqrt2/\pi$。

为直接核对系数，写 $x^2U N=\sum h_{ab}x^aY^b$，这是一个多项式。先按 $S$ 的次数 $m$ 展开。$dY/Y$ 在固定 $x$ 时给出 $dw/(3w)$，三支求和只保留 $m\equiv b\pmod3$ 的项。令 $m=3n+(b\bmod 3),\ v=(m-b)/3,\ l=v+2-a$。对每个 $h_{ab}$，取 $w$ 和 $x$ 的常数项得
$$
h_{ab}\,2^{-m}(-4)^{-v}
\frac{(3/2)_m}{m!}
\frac{(3/2-m)_v}{v!}
\frac{(3/2+m-2v)_l}{l!}.
\tag{1}
$$
负下标项视为零。设 $J_n=\binom{3n}n\binom{6n}{3n}^2/[(3n+1)(3n+2)2^{15n}]$，并置
$$
g(n)=-\frac{96n^2(2n-1)(3n+1)(3n+2)}{(2n+1)(6n-1)}.
$$
把 (1) 对 $a,b$ 求和得到
$$
\frac{360n^3+612n^2+230n+15}{4}J_n
+g(n+1)J_{n+1}-g(n)J_n.
$$
文末将 (1) 除以 $J_n$，用有理函数核验此式。负下标的倒阶乘对应下降阶乘中的零因子。因 $g(0)=0$ 且 $J_{n+1}/J_n\to27/32$，故 $T=G_{11}/4>0$。与交点计算合并即得结论。

## $G_{12}$ 的差分降阶和平方证书

这里使用 [Hou 与 Sun 定理 1.2 的证明](https://arxiv.org/pdf/2604.15172#page=17)在两参数取零时的变换。先观察
$$
G_{12}=\sum_{n\ge0}\frac{(1/2)_n^5(28n^2+10n+1)}
{(1)_n^3(5/6)_n(7/6)_n}\left(-\frac1{27}\right)^n .
$$
按 $G_{11}$ 的嵌套二项式办法尝试时，五个上参数全部重合，未取得直接的双圆配方。此处改从下列混合证明求值。

记 $Q=6n+4k+3$，
$$
L_{nk}=\frac{(-1)^n4^k(1/2)_n^3(1/2)_{n+k}^3}
{(n!)^3(3/2)_k(3/2)_{3n+2k}},
\quad F_{nk}=-24n^3L_{nk},
$$
$$
G_{nk}=L_{nk}\frac{3(2k+1)}Q
\left[56n^3+(72k+48)n^2+(24k^2+36k+12)n+(2k+1)^2\right].
$$
直接通分得 $\Delta_n F_{nk}=\Delta_k G_{nk}$。由于 $F_{0k}=0$ 而 $F_{nk}$ 对固定 $k$ 随 $n$ 指数衰减，$\sum_nG_{nk}$ 与 $k$ 无关，取 $k=0$ 即为 $G_{12}$。再令 $k\to\infty$。由
$$
\frac{(k+1/2)_n^3}{(2k+3/2)_{3n}}\le8^{-n},\qquad
k^2 L_{0k}=k^2\frac{(1/2)_k^3}{(3/2)_k(3/4)_k(5/4)_k}\longrightarrow\frac{\sqrt2}{8}
$$
可用 $O((n+1)^3 8^{-n})$ 一致控制，得到
$$
G_{12}=\frac{3\sqrt2}{4}\sum_{n\ge0}
(6n+1)\frac{(1/2)_n^3}{(n!)^3}\left(-\frac18\right)^n .
$$

最后一式中的和是图谱 TA064。可按[椭圆曲线证书](sun_irrational_zh.md)直接求它。对 $z=-1/8$，取 $t=(1-\sqrt{1-z})/2$。由二次变换，$\vphantom{F}{}_3F_2(1/2,1/2,1/2;1,1;z)={}_2F_1(1/2,1/2;1;t)^2$。用 $x(x-1)(x-t)$ 上从 $1$ 到 $\infty$ 的实周期并平移 $x=X+(1+t)/3$，得到该稿 (1) 的参数
$$
D=X^3-\frac{11}{32}X-\frac{7\sqrt2}{128},\quad K=1,\qquad
zp=-\frac16,\quad zq=-\frac{\sqrt2}3.
$$
后二者由同一微分归约得到。取 $N=4,\ S=-\sqrt2$，令
$$
T=(X+\sqrt2/4)(X+3\sqrt2/8)^2,\qquad
F=\frac{X^4+\sqrt2 X^3+27X^2/16+19\sqrt2 X/32+137/1024}{T}.
$$
代入即得 $D(-F/4)=-D(X)(F')^2/64$ 与 $\tfrac12\mathcal L\log T=4X+\sqrt2-F$，其中 $\mathcal L=4D\partial_X^2+2D'\partial_X$。所以该和是 $2\sqrt2/\pi$ 的整数倍。由交错级数界，它在 $1-7/64$ 与 $1$ 之间，整数只能为 $1$。因此 $G_{12}=3/\pi$。

## 归属对照

[导数稿](https://arxiv.org/pdf/2603.29973)中的 $g_3,\ldots,g_{12}$ 都伴随一条 $1/\pi$ 求值。作者将 $g_3,g_5,\ldots,g_{10}$ 的基础等式归于 Chu 与 Zhang，所猜的是新伴随式。为避免把它们重复计作孙智伟猜想，这里只列旧表行号。$G_4$ 的已有证明也可参看 [Au](https://arxiv.org/abs/2312.14051)。

| 下标 | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 双圆表 | 43 | 60 | 58 | 38 | 55 | 132 | 70 | 65 | 134 | 本次补证 |
| 孙智伟猜的基础值 |  | 是 |  |  |  |  |  |  | 是 | 是 |

## 有理函数核验

只需 Python 和 SymPy。依次验证三重覆盖的迹、双圆常数项合并、差分恒等式、四次配方。最后一行使用 $D(X)(F')^2=F^3+16UF-64V$。

```python
import sympy as s
w,x=s.symbols("w x");E=1+w+w**2
p=4*E**2/(27*w**2);q=-4*(1-w)**3*E/(27*w)
f=(2*w**3-2*w**2+w+2)/w
j=[2*f.diff(w)*q-f*q.diff(w),f*p.diff(w)-2*f.diff(w)*p]
for i in [0,1]:
  h=s.expand(w*j[i]*q**i)

  v=sum(t.subs(w,1)*(x/(x-1))**(int(k)//3) for t in s.Add.make_args(h) if not (k:=t.as_powers_dict()[w])%3)
  assert s.cancel(v/(x*(1-x))-[16/(9*x*(1-x)**2),32/(729*x**2*(1-x)**3)][i])==0
assert s.factor(1-p-q+f**2/27)==0
n=s.symbols("n")
J=(66*n**2+37*n+4)
h=s.Rational(16,27)*J.subs(n,n+1)/J
for a,b in zip([s.Rational(1,4),s.Rational(3,4),s.Rational(1,3),s.Rational(2,3)],[1,1,1,s.Rational(3,2)]):h*=(n+a)/(n+b)
assert all(x>=0 for x in s.Poly(s.cancel(s.Rational(16,27)-h).as_numer_denom()[0],n).all_coeffs())
import sympy as s
x,Y,n=s.symbols('x Y n')
U=1-x;V=1+U**2*Y**3/(4*x);W=V/(2*U*Y);D2=U*V*(1-W);F=(x+1)*(3*x-1)/x
N=s.factor(x*Y*V*(1-W)/(Y-1)*(2*F.diff(x)-F*D2.diff(x)/D2))
p=s.Poly(s.cancel(N*U*x**2),x,Y)
d=s.Rational(3,2)
terms=list(p.terms())
def rel(a,b,e):
 k=(e-b)//3
 return s.Rational(1,2)**e*(-s.Rational(1,4))**k*s.rf(3*n+d,e)/s.rf(3*n+1,e)*s.rf(d-2*n,k-e)/(s.rf(d-3*n,-e)*s.rf(n+1,k))*s.rf(2*n+d,e-k+2-a)/(s.rf(n+d,e-2*k)*s.rf(n+1,k+2-a))
B=(6*n+1)*(4*n-1)*(4*n+1)*(3*n+1)*(3*n+2)/((6*n-1)*(2*n+1))
P0=(360*n**3+612*n**2+230*n+15)/4
R=s.factor(sum(h*rel(a,b,b%3) for (a,b),h in terms)*B)
ratio=3*(2*n+1)*(6*n+1)**2*(6*n+5)**2/(1024*(n+1)**3*(3*n+4)*(3*n+5))

g=-96*n**2*(2*n-1)*(3*n+1)*(3*n+2)/((2*n+1)*(6*n-1))
assert s.cancel(R-P0-ratio*g.subs(n,n+1)+g)==0
assert s.factor(D2.subs(Y,1)+F**2/32)==0
k=s.Symbol('k')
Q=6*n+4*k+3
C=4*(2*n+2*k+1)**3
G=3*(2*k+1)*(56*n**3+(72*k+48)*n**2+(24*k**2+36*k+12)*n+(2*k+1)**2)/Q
assert s.cancel(C/((2*k+3)*Q*(Q+2))*G.subs(k,k+1)-G-24*n**3
     -3*(2*n+1)**3*(2*k+2*n+1)**3/(Q*(Q+2)*(Q+4)))==0
from sympy import *
X=symbols('X')
w=sqrt(2);U=-Rational(11,32);V=-7*w/128
D=X**3+U*X+V;S=-w;N=4
c1=-3*U
c2=65*V/7
t1=S
t2=(c1-U*3)/3
t3=(c2-3*U*t1-2*V*3)/5
g2=(S**2-t2)/2
g3=-(g2*t1-S*t2+t3)/3
T=X**3-S*X**2+g2*X+g3
P=X*T+c1*(X**2-S*X+g2)+c2*(X-S)+(6*c1**2-6*U*c1)/18
F=P/T
assert cancel(D*diff(F,X)**2-F**3-N**2*U*F+N**3*V)==0 and cancel(2*D*diff(log(T),X,2)+diff(D,X)*diff(log(T),X)-N*X+S+F)==0
```
