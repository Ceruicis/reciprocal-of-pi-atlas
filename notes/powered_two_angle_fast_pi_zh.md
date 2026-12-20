# 收敛比为 $-1/640000$ 的二角 $1/\pi$ 公式

令 $(a)_0=1$，$(a)_n=a(a+1)\cdots(a+n-1)$。有

$$
\boxed{\displaystyle
\sum_{n=0}^{\infty}
\frac{(\tfrac16)_n(\tfrac14)_n(\tfrac12)_n(\tfrac34)_n(\tfrac56)_n}
     {(n!)^3(\tfrac43)_n(\tfrac53)_n}
\left(-\frac1{640000}\right)^n P(n)
=\frac{102400}{\pi},}
\tag{1}
$$

$$
P(n)=3177936n^3+3325620n^2+853564n+32595.
$$

与 $1103$ 公式相比，这里保留同一条二角曲线，将两个中央二项式矩从 $\binom{2n}{n}^2$ 换成 $\binom{2n}{n}\binom{6n}{3n}$。这给出五个上参数和三次权重。上下参数之间均无整数差。收敛比 $q=-1/(2^{10}5^4)$ 满足 $5\nmid v_5(|q|)$，每项渐近增加 $\log_{10}640000\approx5.806$ 位十进制精度。

## 两个角给出常数

在 $|x|=|y|=1$ 上，取

$$
\begin{gathered}
G=(1+x)y-x+1,\qquad X=x-x^{-1},\quad Y=y-y^{-1},\\
S=-(x^5+x^{-5})(y^2-y^{-2})^3,\qquad
F=16X+28Y+Y^3,\qquad D=12800 .
\end{gathered}
$$

在 $G=0$ 上有 $XY=-4$ 和 $(x+x^{-1})(y+y^{-1})=2(X^2+4)/X$。因此

$$
S=\frac{512(X^2+4)^2(X^4+3X^2+1)}{X^6},\qquad
F=\frac{16(X^4-7X^2-4)}{X^3}.
$$

配方只用一个多项式恒等式

$$
(X^2+4)^2(X^4+3X^2+1)-(X^4-7X^2-4)^2=25X^6 .
\tag{2}
$$

这给出 $S=D+2F^2$，其中 $D=512\cdot25$。写 $B=D-S$，在双圆上有 $|S|\le16<D$，故可取 $\sqrt B$ 的实部为正。设

$$
T=(1+x)\partial_x+(1-y)\partial_y,\qquad
J=\frac{xy}{G}\bigl(2B\,TF+F\,TS\bigr).
$$

由 $TG=0$ 及式（2），分子在 $G=0$ 上为零，所以 $J$ 是 Laurent 多项式。记 $\operatorname{CT}$ 为 $x,y$ 的常数项，也即双圆上的归一化角平均。直接微分给出

$$
i\sqrt2\,\frac{J}{B^{3/2}}\frac{dx}{x}\wedge\frac{dy}{y}
=2\,d\left(\frac{i\sqrt2 F}{\sqrt B}\frac{dG}{G}\right).
$$

双圆与 $G=0$ 只交于 $(i,i)$ 和 $(-i,-i)$，这是因为 $(x-1)/(x+1)=i\tan(\arg(x)/2)$。在 $(i,i)$ 有 $S=0,\ F=80i$，故 $i\sqrt2F/\sqrt B=-1$。以 $(\arg x,\arg y)$ 为坐标，$G$ 在此处的两个偏导数为 $1-i,-1-i$，实雅可比为 $-2$。在共轭点，分支值和雅可比分别为 $+1,+2$。沿双圆挖去这两点的小圆盘，每个顺时针内边界上的 $dG/G$ 积分为 $-2\pi i$ 乘以雅可比符号。两点在上式右端各贡献 $-4\pi i$。由于左端积分为 $(2\pi i)^2i\sqrt2\,\operatorname{CT}(J/B^{3/2})$，得到

$$
\operatorname{CT}\frac{J}{(1-S/D)^{3/2}}
=\frac{2D^{3/2}}{\sqrt2\,\pi}=\frac{2048000}{\pi}.
\tag{3}
$$

## 三次权重

记 $U=(y^2-y^{-2})^2$。在计算 $\operatorname{CT}(JS^k)$ 时，只需保留 $J$ 中指数为 $(5r,2s)$ 且 $r\equiv s\pmod2$ 的项。把 $J$ 的定义式作 Laurent 除法，留下

$$
665600+6880U+10U^2+226S .
\tag{4}
$$

式（4）可以逐列核对。$x^0$ 列为 $651900+6840(y^4+y^{-4})+10(y^8+y^{-8})$；$x^5$ 和 $x^{-5}$ 两列的系数都是 $-226(y^2-y^{-2})^3$。例如，写 $M=xy(2B\,TF+F\,TS)$，由 $G=1-x+(1+x)y$ 可按 $y$ 次数递推

$$
(1-x)[y^j]J=[y^j]M-(1+x)[y^{j-1}]J,
$$

从 $M$ 的最低次开始即可核对这三列。

由二项式定理，对 $j=0,1,2$ 有

$$
\operatorname{CT}(U^jS^{2n})
=(-1)^{n+j}\binom{2n}{n}\binom{6n+2j}{3n+j},
\qquad \operatorname{CT}(U^jS^{2n+1})=0 .
\tag{5}
$$

令 $b_n=\dfrac{(1/2)_{2n}}{(2n)!D^{2n}}\operatorname{CT}S^{2n}$。把式（3）中展开次数为 $2n-1,2n$ 的贡献合并，$n=0$ 只取常数项。由 $(3/2)_k=(2k+1)(1/2)_k$，式（4）的 $226S$ 项给出 $4D\cdot226n\,b_n$。另外三项由式（5）直接相除。因此这一组为 $b_n$ 乘以下式

$$
\begin{aligned}
&(4n+1)\left[
665600-13760\frac{6n+1}{3n+1}
+40\frac{(6n+1)(6n+3)}{(3n+1)(3n+2)}
\right]+4D\cdot226n\\
&\hspace{25mm}=\frac{40P(n)}{(3n+1)(3n+2)} .
\end{aligned}
$$

最后，由式（5）在 $j=0$ 的值或相邻项之比，

$$
\frac{2b_n}{(3n+1)(3n+2)}
=\frac{(\tfrac16)_n(\tfrac14)_n(\tfrac12)_n(\tfrac34)_n(\tfrac56)_n}
{(n!)^3(\tfrac43)_n(\tfrac53)_n}
\left(-\frac{256}{D^2}\right)^n .
$$

于是 $q=-256/12800^2=-1/640000$。式（3）两端除以 $20$ 即得式（1）。逐项展开由 $|S/D|\le1/800$ 保证一致绝对收敛。

作为独立的数值核对，用 $n=0,\ldots,9$ 的有理部分和 $s_{10}$ 计算，$|102400/s_{10}-\pi|\approx1.3440\times10^{-58}$。

这次也筛查了形如 $(x^a+u x^{-a})^r(y^b+v y^{-b})^s$ 的候选。在上述曲线上，将 $a,b$ 取到 $5$，$r,s$ 取到 $4$，非零整数 $u,v$ 的绝对值取到 $5$。在 $(r,s)\ne(1,1)$ 的已检出配方中，本式的 $|q|$ 最小。该筛查只保留通过有限域筛选且能回代验证的有理配方。

按完整收敛比及多项式系数检索，暂未定位到这条公式的文献出处，发表优先权仍待考证。可对照 [Chan–Cooper 的有理 $1/\pi$ 公式表](https://mrc.sdu.edu.cn/ziliao/67.pdf) 和 [Chu 的 Dougall 型公式](https://arxiv.org/abs/2103.07872)。
