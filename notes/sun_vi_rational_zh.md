# 有理参数的三项式立方级数

记
$$
T_n(b,c)=[X^n](X^2+bX+c)^n
=\sum_{2j\le n}\binom n{2j}\binom{2j}{j} b^{n-2j}c^j.
$$
沿用[孙智伟 VI1–VI3](https://arxiv.org/pdf/1102.5649v47#page=29) 的三项式立方形式，把一次权重放宽到三次，可以得到五个无穷族。每个例子都可写成
$$
\sum_{n\ge0}P(n)\frac{T_n(b,c)^3}{M^n}=\frac C\pi,
\qquad
b,\sqrt c\in\mathbb Z_{>0},\quad M\in\mathbb Q,\quad P\in\mathbb Z[n].
$$
公式底数为 $1/M$，实际收敛因子为 $\rho=(b+2\sqrt c)^3/|M|<1$，带符号的相邻项比值趋于 $(b+2\sqrt c)^3/M$。五族都含有无穷多个 $C$ 也为有理数的例子。以下记录这次搜索和证明的结果，未核定文献优先权。

## 几个短例子

第一条的右端系数也是整数。
$$
\boxed{\displaystyle
\sum_{n\ge0}(7600n^3-2100n^2+6078n+1577)
\frac{T_n(2,25)^3}{4608^n}=\frac{7416}{\pi}.}
\tag{1}
$$
下两条共用一个三项式，实际收敛因子分别为 $5/27$ 和 $1/9$。
$$
\sum_{n\ge0}(-299008n^3+7360n^2+9926n+3317)
\frac{T_n(1,4)^3}{(-675)^n}=\frac{2125\sqrt3}{8\pi},
\tag{2}
$$
$$
\sum_{n\ge0}(1933312n^3-53888n^2+8548n-1017)
\frac{T_n(1,4)^3}{1125^n}=\frac{16685\sqrt{15}}{2\pi}.
\tag{3}
$$
再列两条，其中后一条的收敛因子是 $4/49$。
$$
\sum_{n\ge0}(397880n^3-54684n^2-43190n-14829)
\frac{T_n(2,49)^3}{(-24)^{3n}}=\frac{4224\sqrt6}{\pi},
\tag{4}
$$
$$
\sum_{n\ge0}(886950n^3-12825n^2-9051n-3413)
\frac{T_n(2,225)^3}{401408^n}=\frac{8428\sqrt2}{5\pi}.
\tag{5}
$$
收敛较快的一例取 $M=(-90)^3$。因为 $4+2\sqrt{49}=18$，故 $\rho=(18/90)^3=1/125$。
$$
\begin{aligned}
P(n)&=8517519017280n^3+8284106355n^2\\
&\quad+13661396091n+1841502161,\\
\sum_{n\ge0}P(n)\frac{T_n(4,49)^3}{(-90)^{3n}}
&=\frac{460621524285\sqrt5}{256\pi}.
\end{aligned}
\tag{6}
$$

[全部 15 个例子及完整系数](sun_vi_rational_examples.txt) · [五族的有理函数权重](sun_vi_rational_weights.txt) · [精确核验和生成程序](sun_vi_rational.py)

## 五个参数族

先用统一的归一化
$$
\sum_{n\ge0}(A_0+A_1n+A_2n^2+A_3n^3)\,T_n(h,1/4)^3 w^n=\frac{C_0}{\pi},
\qquad C_0>0.
\tag{7}
$$
下表中 $v$ 取有理数。权重 $A_j\in\mathbb Q(v)$ 的展开式见[系数表](sun_vi_rational_weights.txt)，也可由下文的线性方程直接算出。各行的 $A_3$ 在规定的有理参数上均非零。
$$
\begin{array}{c|c|c|c}
 &h&w&\text{range of }v\\ \hline
\mathrm N&\dfrac{1+v-v^2}{1+3v+v^2}
 &\dfrac{(1+3v+v^2)^3}{8(1+v)^3(1+2v)^2}
 &v>0,\ v^3<(2v+1)^2\\[5pt]
\mathrm M&\dfrac{v^2-v-1}{v^2-v+1}
 &\dfrac{(v^2-v+1)^3}{8v^3}&1<v<2\\[5pt]
\mathrm T&\dfrac{3-4v^2}{(2v-3)(2v-1)}
 &-\dfrac{(2v-3)^3(2v-1)^3}{32v^2(4v-3)}
 &\substack{3/4<v<1\\16v(1-v)^3<4v-3}\\[5pt]
\mathrm K&\dfrac{8-v}{v+16}
 &\dfrac{v(v+16)^3}{128(v+4)^3}&2<v<16,\ v\ne8\\[5pt]
\mathrm W&\dfrac{1-5v^2}{v(1+3v^2)}
 &\left(\dfrac{v(1+3v^2)}{(v+1)^2(3v+1)}\right)^3&1/3<v<1
\end{array}
$$
下面的 $X,Y$ 分别是 $w(1+h)^3,w(1-h)^3$，故 $\rho=\max(X,Y)$。这些表达式也说明了参数区间的来由。
$$
\begin{array}{c|c|c|c}
 &X&Y&C_0^2\\\hline
\mathrm N&\dfrac{2v+1}{(v+1)^3}&\dfrac{v^3}{(2v+1)^2}
 &\dfrac{(v+1)^2(2v+1)^2}{v(v^2+3v+1)^2}\\[4pt]
\mathrm M&(v-1)^3&v^{-3}&\dfrac{v^3}{(v^2-v+1)^2}\\[4pt]
\mathrm T&\dfrac{(4v-3)^2}{4v^2}&\dfrac{16v(1-v)^3}{4v-3}
 &\dfrac{64v^2(4v-3)}{(2v-3)^2(2v-1)^4}\\[4pt]
\mathrm K&\dfrac{108v}{(v+4)^3}&\dfrac v{16}
 &\dfrac{1024(v+1)^4(v+4)^3}{3v^2(v+16)^2}\\[4pt]
\mathrm W&\left(\dfrac{1-v}{1+v}\right)^6&\left(\dfrac{3v-1}{3v+1}\right)^3
 &\dfrac{(3v+1)^3(v^2+7)^4}{2v^2(v-1)^6(3v^2+1)^2}
\end{array}
$$

要使 $C_0$ 也为有理数，只需分别让 $v,v,4v-3,(v+4)/3,(3v+1)/2$ 成为有理数的平方。又因
$$
T_n(\mu h,\mu^2/4)=\mu^n T_n(h,1/4),
$$
取 $\mu=\operatorname{sgn}(h)\operatorname{lcm}(2,\operatorname{den}(h))$ 便得 $b=\mu h,\ c=\mu^2/4,\ M=\mu^3/w$。最后将权重和右端同乘一个正有理数，使权重成为本原整系数多项式。(1)–(6) 依次来自 $\mathrm N(1),\mathrm T(5/6),\mathrm T(9/10),\mathrm M(3/2),\mathrm T(7/8),\mathrm W(1/2)$。

**收敛较快的一族。** 在 $\mathrm W$ 中，$X$ 严格递减，$Y$ 严格递增。两者相等当且仅当 $h=0$，即 $v=1/\sqrt5$。由有理数的稠密性，
$$
\inf_{v\in\mathbb Q\cap(1/3,1)}\rho(v)=\varphi^{-12}
=0.00310562001514\ldots,\qquad\varphi=\frac{1+\sqrt5}{2}.
$$
这个下确界只针对 $\mathrm W$ 族，有理参数取不到。即使再要求右端系数为有理数，也可令 $v=(2t^2-1)/3$，让有理数 $t$ 趋于 $\sqrt{(1+3/\sqrt5)/2}$。

| $v$ | $\rho$ | $\rho$ 的近似值 | $C_0$ |
|---|---|---:|---|
| $1/2$ | $1/125$ | 0.008 | 有理数乘 $\sqrt5$ |
| $3/7$ | $64/15625$ | 0.004096 | 有理数乘 $\sqrt{14}$ |
| $4/9$ | $(5/13)^6$ | 0.0032371283 | 有理数乘 $\sqrt{42}$ |
| $97/216$ | $(5/13)^6$ | 0.0032371283 | 有理数 |
| $7153/15987$ | $758550528/243087455521$ | 0.0031204841 | 有理数 |

最后两行分别取 $t=13/12,79/73$。收敛因子越小并不保证整系数越短。

## 配平方怎样给出三次权重

沿用 [Nguyen-Dang 的双积分换元](https://hexagonmath.org/pdf/2610.00644v1#page=3)，推导见[三条原式的证明](sun_vi_square_zh.md)。固定 $h$，置
$$
\begin{gathered}
s=w(h^2-1),\quad g=(1-hs)^2-s^2,\qquad
a=\frac{-4s}{(1+h)(1+(1-h)s)^2},\quad
b=\frac{-4s}{(1-h)(1-(1+h)s)^2},\\
p=u(1-u),\quad L=(1+au)(1-b+bu),\quad
Z=\sqrt{p\,x(x+1)(x+L)},\qquad t=\frac{1}{x+L}.
\end{gathered}
$$
本节的 $a,b$ 是积分参数。定义
$$
\mathcal I(F)=\frac1{\pi^2\sqrt g}\int_0^1\int_0^\infty F\,\frac{dx\,du}{Z}.
$$
则 $\mathcal I(1)=\sum_{n\ge0}T_n(h,1/4)^3w^n$。从三角积分出发时，前稿的换元参数为 $z=s/(1-hs)$。由于 $0<\rho<1$ 且 $L$ 在闭区间上有正下界，以下求导与积分可交换。

**第一步，找一条产生边界项的曲线。** 取有理函数 $r,H,k$ 和正常数 $\delta$ 使
$$
r(r+1)(r+L)=-\delta p H^2.
\tag{8}
$$
撇号表示对 $u$ 求导。令
$$
\beta=\frac{pHr'}{r(r+1)},\qquad
F_r=\frac{p'k+2pk'-\beta}{2}
+\frac t2\left(-pkL'+\frac{pHL'+\beta L(L-1)}{L+r}\right).
$$
对 (8) 取对数导数，通分可得
$$
\frac{F_r}{Z}
=\partial_u\left[\frac{p}{Z}\left(k+\frac H{x-r}\right)\right]
 +\partial_x\left[\frac{\beta x(x+1)}{(x-r)Z}\right].
\tag{9}
$$
下表各行的 $F_r$ 均为常数加 $t$ 乘一个至多二次的多项式。$\mathrm U$ 为各族共用的曲线，$\mathrm K$ 行记 $j=3au-a+2$。
$$
\begin{array}{c|c|c|c|c|r}
&r&H&k&\delta&\nu\\\hline
\mathrm U&-1-au&1+au&-1/2&ab&0\\
\mathrm N&-(a+1)u&(a+1)u-1&-1/2&a(a+1)/(2a+1)&1\\
\mathrm M&-u(1-b+bu)&(1+bu)(1-b+bu)&-b&1&-1\\
\mathrm T&(u-1)(u+3)/4&(u+1)(u+3)&4&(a+1)/64&1\\
\mathrm K&-j^2/[4(a+1)^2]&j(j+2a+2)&-4(a+1)^2&3a^2/[64(a+1)^5]&-2
\end{array}
$$
相应的 $(a,b)$ 依次为
$$
\mathrm N:\left(v,\frac{1+v}{1+2v}\right),\qquad
\mathrm M:(v,v-1),\qquad
\mathrm T:\left(\frac{1-v}{v(4v-3)},\frac14\right),\qquad
\mathrm K:\left(v,\frac{3v(v+4)}{4(v+1)^2}\right).
$$

$\mathrm W$ 取 $d=8/(v^2-1)<-9$，于是 $a=(d+9)/(8d),\ b=1/(d+1)^2$。置
$$
p_0=1/b-1,\quad A=(u-1)(u+p_0),\quad B=(u+d)^2,\quad
D=(d-1)u-2d,\quad l=(d+3)u+2d.
$$
取
$$
\begin{aligned}
r&=\frac{4AB}{(A-B)^2},&
H&=\frac{(u+d)(u+p_0)l(A+B)}{D^3},\\
k&=\frac{(d+1)^2(4d^2+4d+l)}{2D},&
\delta&=\frac1{2d(d+1)^5},\qquad \nu=1 .
\end{aligned}
$$
这里 $1+r=(A+B)^2/(A-B)^2$ 自动成平方，$A-B$ 在区间上为负，$D$ 在区间上为正。

在 $r<0$ 处分段积分，(9) 的 $x$ 边界项为零。若 $r\to0$，将含 $H$ 的积分用 $x=-r y$ 换元，再用 (8)，得到
$$
\frac1\pi\int_0^\infty \frac{pH}{(x-r)Z}\,dx
=\frac{H}{\pi}\sqrt{\frac p{-r}}
\int_0^\infty\frac{dy}{(1+y)\sqrt{y(1-ry)(L-ry)}}
\ \longrightarrow\ \frac{\operatorname{sgn} H}{\sqrt\delta}.
$$
取相应的单侧符号。积分核由常数倍的 $1/((1+y)\sqrt y)$ 控制。含 $k$ 的部分在端点为零，在内部连续。因此在 $r=0$ 的位置，终点符号减去起点符号，再减去内点的符号跳跃，就得到 $\nu$。其中 $\mathrm K$ 在 $u=(a-2)/(3a)$ 处由负变正，贡献 $-2$。各行满足
$$
\mathcal I(F_r)=\frac{\nu}{\pi\sqrt{g\delta}},\qquad
\mathcal I(F_{\mathrm U})=0.
\tag{10}
$$

**第二步，把同一条曲线的贡献写成生成函数的前三阶导数。** 仍然固定 $h$。用 $w(1+\epsilon)$ 代换 $w$ 后的 $g,L$ 记作 $g_\epsilon,L_\epsilon$。取
$$
D_j=[\epsilon^j]\left[\frac{g_\epsilon}{g}
\left(1+t(L_\epsilon-L)\right)\right]^{-1/2}.
$$
于是
$$
\mathcal I(D_j)=\sum_{n\ge0}\binom nj T_n(h,1/4)^3w^n.
$$
一次权重只能使用 $D_0,D_1$。这里再引入 $D_2,D_3$，用下列积分为零的项消去多余的系数。
$$
\begin{aligned}
\mathcal U_j(A)&=Z\partial_u(pAt^j/Z)\\
&=(pA'+p'A/2)t^j-(j+1/2)pL'At^{j+1},\\
\mathcal V_j(B)&=Z\partial_x(x(x+1)Bt^j/Z)\\
&=B\left[(1/2-j)t^{j-1}+j(2L-1)t^j-(j+1/2)L(L-1)t^{j+1}\right].
\end{aligned}
$$
其中 $A,B$ 是 $u$ 的多项式，$\mathcal V_j$ 只取 $j\ge1$。边界处 $p/Z$ 随 $\sqrt p$ 消失，而 $x(x+1)t^j/Z$ 在 $0$ 和 $\infty$ 处分别为 $O(\sqrt x)$ 和 $O(x^{1/2-j})$，这里固定另一变量。

对每一族分别比较系数，求解
$$
F_r=\sum_{j=0}^3 q_jD_j
 +\sum_{j=0}^2\mathcal U_j(A_j^*)
 +\sum_{j=1}^2\mathcal V_j(B_j^*)+m F_{\mathrm U},
\quad
\deg A_j^*\le 2j,\quad \deg B_j^*\le j .
\tag{11}
$$
共有 $4+9+5+1=19$ 个未知量。两边的单项式均在 $u^i t^j,\ 0\le j\le3,\ 0\le i\le2j+1$ 这 20 项之内。[程序](sun_vi_rational.py) 在 $\mathbb Q(v)$ 上消元，再代回全部 20 个系数检查恒等式。最后求解中各分母及 $q_3$ 分子的全部有理根，确认表中各区间除列明的退化值外没有有理例外。由 (10) 立即得到 (7)，其中
$$
\boxed{\quad
\sum_{i=0}^3 A_i n^i=\operatorname{sgn}(\nu)\sum_{j=0}^3 q_j\binom nj,\qquad
C_0=\frac{|\nu|}{\sqrt{g\delta}}.\quad}
$$

## 直接核对第一条

取 $\mathrm N$ 族的 $v=1$，则 $h=1/5,\ w=125/576,\ a=1,\ b=2/3,\ g=25/24$。有
$$
L=\frac{(1+u)(1+2u)}3,\qquad
\left.Z^2\right|_{x=-2u}=-\frac23\,[u(1-u)(2u-1)]^2 .
$$
于是 $\mathcal I(F_r)=6/(5\pi)$。具体地，
$$
F_r=\frac14+\frac{4-u-9u^2}{12}t,\qquad
F_{\mathrm U}=\frac14-\frac{2+7u+3u^2}{12}t .
$$
为避免小分母，将 (11) 两边同乘 $92700$。右端各系数如下，括号表示按 $u$ 的升幂给出的系数。
$$
\begin{array}{c|r}
92700(q_0,q_1,q_2,q_3)&(23655,173670,621000,684000)\\
92700 A_0^*&4068\\
92700 A_1^*&(-11908,-130448,-2712)\\
92700 A_2^*&(-40356,-26866,141056,140600,0)\\
92700 B_1^*&(14418,-8136)\\
92700 B_2^*&(-24624,-58482,-34200)\\
92700 m&-30900
\end{array}
$$
第一行给出
$$
\sum_{j=0}^3 q_j\binom nj
=\frac{7600n^3-2100n^2+6078n+1577}{6180}.
$$
用 $\mu=10$ 把 $T_n(1/5,1/4)$ 换成 $T_n(2,25)$，此时 $w/10^3=1/4608$，又有 $6180\cdot6/5=7416$，即得 (1)。

## 一次权重的搜索范围

如果同时要求一次权重和 $\rho<1$，本次筛查找回了 VI1–VI3，尚未找到第四条。另附[有限域筛查程序](sun_vi_linear_sieve.cjs)。它把候选写成 $T_n(b,c)^3 z^n$ 乘一次式，以两个既约有理数 $U,V$ 作参数，取 $0<V<1$。高度为分子绝对值与正分母的较大者。

- 正 $c$ 的网格取 $U\ne0,\pm1$，$b=(1-U)/2,\ c=(1+U)^2/16,\ z=(1-V)/(U(U+V))$，两个高度均不超过 890。
- 负 $c$ 的网格取 $0<|U|<1$，$b=U,\ c=(U^2-1)/4,\ z=V$，两个高度均不超过 700。

筛查在 32 个素数处比对截断和与一阶导数的模素数值，使用了 32 个候选虚二次域的迹条件。这些是启发式选择，网格和筛法都可能漏解。可分别用下方最后两条命令重跑。

若仅要求一次权重而允许条件收敛，则另有一个经典的勒让德多项式求和。对 $-1/2<x<1$，
$$
\sum_{n\ge0}(2n+1)T_n\left(x,\frac{x^2-1}4\right)^3
=\frac{2}{\pi(1-x)\sqrt{1+2x}}.
$$
确实，三项式恰为勒让德多项式 $P_n(x)$。由[加法定理](https://dlmf.nist.gov/14.18#E2)，$P_n(x)^2$ 是密度
$$
f(t)=\frac{\mathbf1_{(2x^2-1,1)}(t)}
{\pi\sqrt{(1-t)(t-2x^2+1)}}
$$
在支撑区间上的 $P_n$ 矩，区间外令 $f=0$。在内点 $t=x$ 作勒让德展开便得 $2f(x)$。具体地，乘入 $r^n$ 后，求和核 $\sum_{n\ge0}(2n+1)r^nP_n(x)P_n(t)$ 由加法定理和生成函数可写为
$$
\frac1\pi\int_0^\pi\frac{1-r^2}{(1-2ry+r^2)^{3/2}}\,d\theta,\qquad
y=xt+\sqrt{(1-x^2)(1-t^2)}\cos\theta .
$$
它为正，对 $t$ 的总积分为 2，且在 $|t-x|\ge\epsilon$ 上一致趋于零，故 Abel 极限为 $2f(x)$。普通收敛由勒让德多项式的内点渐近式和 Dirichlet 判别法给出，因 $\arccos x$ 和 $3\arccos x$ 都不为 $2\pi$ 的整数倍。例如取 $x=1/2$ 得
$$
\sum_{n\ge0}(2n+1)\frac{T_n(2,-3)^3}{64^n}=\frac{2\sqrt2}{\pi}.
$$
这族的绝对值根上极限为 1，未计入前面的五族。

## 复算

使用 Python 3.10 以上版本，安装 SymPy 和 mpmath。默认命令对五族作符号核验，再由
$$
(n+1)T_{n+1}=(2n+1)bT_n-n(b^2-4c)T_{n-1}
$$
独立复算 15 个例子。带参数的命令可以单独生成所需实例。最后两行用 Node.js 重跑一次权重的筛查。

```text
python sun_vi_rational.py
python sun_vi_rational.py N 1 --certificate
python sun_vi_rational.py W 97/216
python sun_vi_rational.py --weights
node sun_vi_linear_sieve.cjs 0 890
node sun_vi_linear_sieve.cjs 1 700
```
