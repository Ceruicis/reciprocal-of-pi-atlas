# 让配平方曲线经过角点：一条超 Catalan 数的 $1/\pi$ 级数

记 $S(k,j)=\binom{2k}{k}\binom{2j}{j}/\binom{k+j}{k}$ 为超 Catalan 数。令
$$
A_n=\sum_{k=0}^n 9^k(-11)^{n-k}\binom{2k}{k}\binom{2n-2k}{n-k}S(k,n-k).
$$
则
$$
\boxed{\displaystyle
\sum_{n=0}^\infty \binom{2n}{n}
\frac{42n+11}{(2^{6}\cdot 5^{2})^n}
\sum_{k=0}^n
\frac{9^k(-11)^{n-k}\binom{2k}{k}^2
\binom{2n-2k}{n-k}^2}{\binom nk}
=\frac{75}{2\pi}.}
\tag{1}
$$
前五个 $A_n$ 为 $1,-8,6480,-231296,98007616$，级数相邻项之比趋于 $-11/25$。

在 [VII7 的证明](sun_vii7_square_zh.md) 中，配平方曲线避开实积分域，所得全导数积分为零，只有 $s+t=0$ 在原点贡献常数。这里反过来先选曲线要经过的角点。让它碰到另外三个角点，就能用同一条曲线同时确定权重并计算一部分常数。

## 从角点反推配平方

记 $0\le s,t\le1$，$q=s+t,\ p=st,\ P(s)=s(1-s^2)$。要给
$$
Z^2=Q(q)P(s)P(t)=Q(q)p(1-q+p)(1+q+p)
$$
选择一个一次式 $Q$。注意 $1-q+p=(1-s)(1-t)$。取 $a,b>0$ 和
$$
G=a q(1-s)(1-t)+b(2-q)st=Fp+a q(1-q),
\qquad F=2b+(a-b)q.
$$
$G$ 在方形内部严格为正，在边界恰好只在四角为零。沿 $G=0$，
$$
\begin{aligned}
Fp&=aq(q-1),& F(1-q+p)&=b(2-q)(1-q),\\
F(1+q+p)&=(2a-b)q^2+bq+2b,&
F(s-t)^2&=q(2-q)\bigl(2a+(b-a)q\bigr).
\end{aligned}
$$
最后一式提示取 $Q=2a+(b-a)q$。要使第三式右端也成为常数乘以平方，令其判别式 $b(9b-16a)$ 为零。取 $(a,b)=(9,16)$，即
$$
Q=18+7q,\qquad F=32-7q,\qquad
G=9q(1-s)(1-t)+16(2-q)st .
$$
于是 $F(1+q+p)=2(q+4)^2$，相乘得到
$$
\boxed{\displaystyle
Z^2=-288\left(\frac{(q-1)(q+4)(s-t)}{32-7q}\right)^2
\quad\text{在 }G=0\text{ 上}.}
\tag{2}
$$

## 由曲线得到权重和常数

记
$$
\mathbf V_f=\frac1Z\bigl(P(s)f(s,t),P(t)f(t,s)\bigr),\qquad
\mathcal D f=2QZ\,\operatorname{div}\mathbf V_f .
$$
取
$$
f_0=\frac1q,\qquad
f_1=\frac{(s-3t)(15s+3t+7qt)}{qG}.
$$
有两条有理恒等式
$$
\mathcal D f_0=-7-18q-21p,\qquad
\mathcal D f_1=12+23q+42p.
\tag{3}
$$
它们可由下式清分母核对，其中求和表示加上交换 $s,t$ 后的项。
$$
\mathcal D f=\sum_{s\leftrightarrow t}
\left[(QP'(s)-7P(s))f+2QP(s)\partial_s f\right].
$$
也可以从 (2) 重建 $f_1$。让分母为 $qG$，分子用二次与三次单项式的线性组合，使 $f_1$ 在原点有界。要求 $\mathcal D f_1$ 属于 $\operatorname{span}\{1,q,p\}$，清分母比较系数，解空间为一维，取整数系数即得 (3)。

设 $\Phi(f)=\iint_{[0,1]^2}\operatorname{div}\mathbf V_f\,ds\,dt$。各角点对 $\Phi(f)/\pi$ 的贡献如下。

| $f$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
|---|---:|---:|---:|---:|
| $f_0$ | $-1/\sqrt{18}$ | $0$ | $0$ | $0$ |
| $f_1$ | $0$ | $1/(2\sqrt2)$ | $1/(2\sqrt2)$ | $-1/(2\sqrt2)$ |

具体地，用角点 $(i,j)$ 的内向距离 $u=|s-i|,\ v=|t-j|$，去掉 $u+v<\varepsilon$。原有边上的法向分量为零。若 $f=N/H$，在该角点
$$
H=\alpha u+\beta v+O((u+v)^2),\qquad
K=(1-2i)(1+i)N(i,j)=(1-2j)(1+j)N(j,i),
$$
且 $\alpha,\beta>0$，则新边的通量趋于
$$
-\frac{K}{\sqrt{Q(i+j)(1+i)(1+j)}}
\int_0^1\frac{dr}{[\alpha r+\beta(1-r)]\sqrt{r(1-r)}}
=-\frac{\pi K}{\sqrt{\alpha\beta Q(i+j)(1+i)(1+j)}} .
\tag{4}
$$
这里用 $P(s)=(1+i)u+O(u^2)$ 以及 $u=\varepsilon r$，最后的积分可令 $r=\sin^2\theta$ 求出。由 (3) 散度可积。固定截角大小后可先把四条边内移再取极限，随后令 $\varepsilon\to0$。

对 $f_0$ 在原点取 $(\alpha,\beta,K)=(1,1,1)$。对 $f_1$ 在 $(1,0)$ 和 $(1,1)$ 分别取 $(9,16,-30)$ 和 $(32,32,128)$，在 $(0,1)$ 用对称性。在原点 $qG=9q^2+O(q^3)$，分子为 $O(q^2)$，通量趋于零。因此
$$
\Phi(f_1-3f_0)=\pi\left(\frac1{2\sqrt2}+\frac3{\sqrt{18}}\right)
=\frac{3\sqrt2\,\pi}{4}.
\tag{5}
$$

## 从一次式 $Q$ 读出组合数级数

令 $X=\cos u,\ Y=\cos v$，尖括号表示 $[0,\pi]^2$ 上的平均。置
$$
s=\frac{1+X}{3-X},\quad t=\frac{1+Y}{3-Y},\qquad
H=\frac{4Q}{(1+s)(1+t)}=51-10(X+Y)+XY.
$$
有 $|du|=\sqrt2\,ds/\sqrt{(1+s)P(s)}$。因此对任意常数 $c,d$，
$$
\left\langle\frac{c+dH}{H^{3/2}}\right\rangle
=\frac1{\pi^2}\iint_{[0,1]^2}
\frac{(c/4)(1+q+p)+dQ}{QZ}\,ds\,dt .
\tag{6}
$$

取展开中心为 $50$，使 $W=50-H$ 可以分成两项
$$
W=\frac{9(1+X)(1+Y)-11(1-X)(1-Y)}2.
$$
直接作贝塔积分得到
$$
\left\langle (1+X)^k(1-X)^j\right\rangle
=\frac{S(k,j)}{2^{k+j}} .
$$
故 $\langle W^n\rangle=8^{-n}\sum_{k=0}^n\binom nk9^k(-11)^{n-k}S(k,n-k)^2=A_n/8^n$。由 $-22\le W\le18$，可以逐项积分。对任意一次权重 $\alpha+\beta n$，二项展开给出
$$
\sum_{n\ge0}\frac{\binom{2n}{n} A_n}{(2^{6}\cdot 5^{2})^n}(\alpha+\beta n)
=\sqrt{50}\left\langle
\frac{25\beta+(\alpha-\beta/2)H}{H^{3/2}}
\right\rangle.
\tag{7}
$$
$|W|$ 的最大值 $22$ 只在 $W=-22$ 处取得，故 $\langle W^{n+1}\rangle/\langle W^n\rangle\to-22$。具体地，对 $-W$ 的正部，其矩比由对数凸性趋于 $22$，负部的绝对矩至多为 $18^n$。这给出 (1) 的收敛比。

现在将 (7) 与 (6) 代入。要求分子是 (3) 两式的线性组合，比较 $1,q,p$ 的系数，得到
$$
\frac{25\beta}{4}(1+q+p)+(\alpha-\beta/2)Q
=\frac52\mathcal D(f_1-3f_0),
\qquad (\alpha,\beta)=(11,42).
$$
因而 (7) 的右边等于
$$
\frac{5\sqrt{50}}{\pi^2}\Phi(f_1-3f_0)
=\frac{75}{2\pi}.
\qquad\square
$$

[精确核验脚本](two_angle_corner_series.py) 可重建两个分子、验证散度恒等式和角点通量，并解出一次权重。加上 `--sum` 还会直接按原级数计算前 216 项。这条公式是由上述配平方推得的本地例子，未作首创性认定。

同一构造对[孙智伟 VII2](sun_vii2_square_zh.md)也适用。
