# 孙智伟 VII2 的二角配平方证明

令 $T_n(b,c)=[z^0](b+z+c/z)^n$。下证[孙智伟清单第 29 页的 VII2](https://arxiv.org/pdf/1102.5649v47#page=29)
$$
\boxed{\displaystyle
\sum_{n=0}^{\infty}\frac{24n+5}{28^{2n}}
\binom{2n}{n}T_n(4,9)^2=\frac{49(\sqrt3+\sqrt6)}{9\pi}.}
\tag{1}
$$

取 $X=\cos u,\ Y=\cos v$，尖括号表示 $[0,\pi]^2$ 上的归一化平均。由于 $T_n(4,9)=\langle(4-6X)^n\rangle$，令
$$
U=\frac{(2-3X)(2-3Y)}{49},\qquad
H=15+2(X+Y)-3XY .
$$
有 $|U|\le25/49,\ 1-U=3H/49$。由二项展开及其导数，(1) 的左边等于
$$
\left\langle\frac{5+7U}{(1-U)^{3/2}}\right\rangle
=\frac{49}{\sqrt3}\left\langle\frac{28-H}{H^{3/2}}\right\rangle .
\tag{2}
$$

用 $H(3,3)=0$ 作换元
$$
s=\frac{1+X}{3-X},\quad t=\frac{1+Y}{3-Y},\quad
q=s+t,\quad p=st,\quad Q=2+7q .
$$
写 $P(s)=s(1-s^2)$，$Z=\sqrt{QP(s)P(t)}$。由
$H=4Q/[(1+s)(1+t)]$ 和 $|du|=\sqrt2\,ds/\sqrt{(1+s)P(s)}$ 得
$$
\left\langle\frac{28-H}{H^{3/2}}\right\rangle
=\frac1{\pi^2}\iint_{[0,1]^2}\frac{7(1+q+p)-Q}{QZ}\,ds\,dt
=\frac1{\pi^2}\iint_{[0,1]^2}\frac{5+7p}{QZ}\,ds\,dt .
\tag{3}
$$

沿用[让曲线经过角点的做法](two_angle_corner_series_zh.md)，取
$$
G=(5q+2)^2(1-s)(1-t)+32q(2-q)st,\qquad
F=(5q+2)^2+32q(2-q).
$$
在 $G=0$ 上有
$$
\begin{aligned}
Fp&=(q-1)(5q+2)^2,&F(1-q+p)&=32q(2-q)(1-q),\\
F(1+q+p)&=18q(q+2)^2,&F(s-t)^2&=(2-q)(q+2)^2Q.
\end{aligned}
$$
故
$$
\boxed{\displaystyle Z^2=-576\left(\frac{q(1-q)(5q+2)(s-t)}{F}\right)^2.}
$$
这里 $G$ 只在 $(1,0),(0,1),(1,1)$ 处碰到闭方形。

对有理函数 $f$ 置
$$
\mathbf V_f=\frac1Z\left(P(s)f(s,t),P(t)f(t,s)\right),\qquad
\mathcal D f=2QZ\operatorname{div}\mathbf V_f .
$$
取
$$
f_0=\frac1q,\qquad f_1=\frac{(q+2)[7t(s+3t)-5q-2]}{G}.
$$
对两式直接求导，清分母得
$$
\mathcal D f_0=-2q-7-21p,\qquad \mathcal D f_1=q-4.
\tag{4}
$$
第二式的分子也可用总次数不超过三的多项式待定，要求 $\mathcal D f_1$ 是 $1,q,p$ 的线性组合，得到一维解空间。[脚本](two_angle_corner_series.py) 给出精确检验。

在每个角点 $(i,j)$ 附近令 $u=|s-i|,\ v=|t-j|$，切去 $u+v<\varepsilon$。若 $f=N/D$ 且 $D=\alpha u+\beta v+O((u+v)^2)$，置
$$
K=(1-2i)(1+i)N(i,j)=(1-2j)(1+j)N(j,i).
$$
则由 $P(s)=(1+i)u+O(u^2)$，新边上的外向通量极限为
$$
-\frac{K}{\sqrt{Q(i+j)(1+i)(1+j)}}
\int_0^1\frac{dr}{(\alpha r+\beta(1-r))\sqrt{r(1-r)}}
=-\frac{\pi K}{\sqrt{\alpha\beta Q(i+j)(1+i)(1+j)}} .
$$
原有边上的法向分量为零。由 (4) 散度可积，可以先将四条边内移再取极限，最后令 $\varepsilon\to0$。

| 函数 | 角点 | $(\alpha,\beta,K)$ | 通量除以 $\pi$ |
|---|---|---|---:|
| $f_0$ | $(0,0)$ | $(1,1,1)$ | $-1/\sqrt2$ |
| $f_1$ | $(1,0)$ | $(49,32,42)$ | $-1/4$ |
| $f_1$ | $(0,1)$ | $(32,49,42)$ | $-1/4$ |
| $f_1$ | $(1,1)$ | $(64,64,-128)$ | $1/4$ |

因此 $\iint\operatorname{div}\mathbf V_{f_0}=-\pi/\sqrt2$，$\iint\operatorname{div}\mathbf V_{f_1}=-\pi/4$。由 (4) 有 $5+7p=-(\mathcal D f_0+2\mathcal D f_1)/3$，代回 (3) 得
$$
\left\langle\frac{28-H}{H^{3/2}}\right\rangle
=-\frac{2}{3\pi^2}\left(-\frac{\pi}{\sqrt2}-\frac{\pi}{2}\right)
=\frac{1+\sqrt2}{3\pi}.
$$
再乘以 (2) 的 $49/\sqrt3$ 即得 (1)。$\square$
