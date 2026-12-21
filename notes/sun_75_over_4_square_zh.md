# 孙智伟讲稿中的 $75/(4\pi)$ 公式

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

孙智伟在[历史回顾第 42 页](http://maths.nju.edu.cn/~zwsun/HistoryConjSeries%2840m%29.pdf#page=42)标明这是他 2019 年找到的式子，又在[2023 年综述第 35 页](http://maths.nju.edu.cn/~zwsun/ConjSeriesPi.pdf#page=35)列为猜想。设
$$
p_n(v)=\sum_{j=0}^n\binom{2j}j^2\binom{2n-2j}{n-j}v^{n-j}.
$$
则
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{12n+1}{100^n}\binom{2n}n p_n(9/4)=\frac{75}{4\pi}.}
$$
这里的 $p_n(v)$ 是[早期配方表](sun_early_36_square_zh.md)的 $D_n(v)$。对照该表 (2.20)，两式权重相同，但该行用 $p_n(36)/1600^n$，右端为 $75/(8\pi)$。下面给出这条讲稿公式的独立证明。

写 $P=u(1-u)$，
$$
a=1-36zu,\qquad b=(1-36zu)(1-64zu),\qquad
Z=\sqrt{P x(x+a)(x+b)}.
$$
由二项展开与 $\pi^{-1}\int_0^1 u^n\,du/\sqrt P=\binom{2n}n/4^n$，
$$
\begin{aligned}
\sum_{n\ge0}z^n\binom{2n}n p_n(9/4)
&=\frac1\pi\int_0^1\frac{{}_2F_1(1/2,1/2;1;64zu)}{\sqrt{aP}}\,du\\
&=\frac1{\pi^2}\int_0^1\int_0^\infty\frac{dx\,du}Z.
\end{aligned}
$$
第二步用 $x=bt/(1-t)$。当 $|z|<1/64$ 时级数绝对收敛。在 $z=1/100$ 附近，$a,b$ 有正的下界，可以在积分下作用 $1+12z\partial_z$。以下均取 $z=1/100$。所需的两条配方恰为
$$
r_j(r_j+a)(r_j+b)=-P H_j^2,\qquad
\begin{array}{c|c|c|c}
j&r_j&H_j&m_j\\ \hline
1&u-1&48u/125&75/4\\
2&-P/25&(5-u)(25-13u)/625&25/4
\end{array}
$$
其中 $m_j$ 是乘数。令
$$
U=P\left(\frac{13}4+\sum_{j=1}^2\frac{m_jH_j}{x-r_j}\right),\qquad
V=x\left(\frac{5-26u}4+\sum_{j=1}^2\frac{P m_jH_jr_j'}{r_j(x-r_j)}\right).
$$
直接通分，或用[配平方引理](sun_vii_ix_complete_zh.md)，得到
$$
\partial_u\frac UZ+\partial_x\frac VZ
=\frac1Z\left(1-\frac{6ua'}{x+a}-\frac{6ub'}{x+b}\right)
=\left.(1+12z\partial_z)\frac1Z\right|_{z=1/100}.
$$
这里撇号表示 $u$ 导数。先对 $\epsilon<u<1-\epsilon$ 积分，$x=0,\infty$ 两端的 $V/Z$ 均为零。令 $\epsilon\downarrow0$，$U$ 中的常数项以及 $r_j$ 在端点非零的项都无贡献。若 $r_j(e)=0$，在 $x$ 积分中换元 $x=-r_j t$，得到该端的极限
$$
\frac{m_j H_j(e)}{\sqrt{(-r_j/P)(e)\,a(e)b(e)}}
\int_0^\infty\frac{dt}{\sqrt t(1+t)}=\pi m_j.
$$
最后一步由配平方和 $H_j(e)>0$ 得到。因 $a,b$ 一致有正下界，极限可用常数倍的 $1/(\sqrt t(1+t))$ 支配。第二条曲线在 $0,1$ 两端都接触，正负抵消。第一条曲线只在 $1$ 接触。因此总和为 $\pi m_1/\pi^2=75/(4\pi)$。

下列 Python 片段用 SymPy 直接核验两条配方和通分恒等式。

```python
from sympy import symbols, Rational as Q, cancel
x,u=symbols("x u")
P=u*(1-u)
a=1-9*u/25
b=a*(1-16*u/25)
D=P*x*(x+a)*(x+b)
U,V=13*P/4,x*(5-26*u)/4
for r,H,m in [(u-1,48*u/125,Q(75,4)),(-P/25,(5-u)*(25-13*u)/625,Q(25,4))]:
    assert cancel(r*(r+a)*(r+b)+P*H**2)==0
    U+=P*m*H/(x-r)
    V+=x*P*m*H*r.diff(u)/(r*(x-r))
L=1-6*u*(a.diff(u)/(x+a)+b.diff(u)/(x+b))
assert cancel(2*D*(U.diff(u)+V.diff(x)-L)-U*D.diff(u)-V*D.diff(x))==0
```
