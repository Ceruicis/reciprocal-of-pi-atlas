# 孙智伟三项式级数的带撇公式与高次权重

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[2020 年稿第 3 节，第 26–30 页](https://arxiv.org/pdf/1911.05456#page=26) 猜想 3.1–3.4 的 **57 条全部成立**。[高次权重稿第 7 节，第 36–42 页](https://arxiv.org/pdf/2110.03651#page=36) 猜想 7.1–7.9 的 **40 条中有 36 条按原文成立**，另四条的原文偏差及可证修正如下。数目包括同一个 S 编号前后另列的无编号公式。

| 型 | 2020 年的带撇式及新增主式 | 高次权重稿，原样成立 / 所列 |
|---|---|---:|
| I | I1′–I5′，I1″–I5″，I5 | 7/7 |
| II | II1′–II7′，II10′–II14′，II13，II14 | 7/8 |
| III | III1′–III10′，III12′ | 2/3 |
| IV | IV1′–IV21′ | 2/2 |
| V | 无 | 2/4 |
| VI | 无 | 3/3 |
| VII | 无 | 7/7 |
| VIII | 另见 [VIII1–2](sun_mixed_45_zh.md) 和 [VIII3–4](sun_viii34_square_zh.md)，不计入本表 57 条 | 4/4 |
| IX | 无 | 2/2 |

[公式表](sun_primed_S_list_zh.md)逐式列出 97 个等式。[计算附录](sun_primed_S_check_zh.md)列出逐式数据和可直接运行的代数核验。I–V 型沿用[前稿](sun_periods_zh.md)已经验证的周期变换，同时对两个参数求导。VI–IX 型直接使用配平方曲线。两部分共用一个只涉及两个有理函数的消元步骤。对 I–V 型，本稿的 78 条变体还能在给定分母和权重形式下证明[权重的唯一性](sun_weight_uniqueness_zh.md)。

## 四处原式偏差

以下指 [arXiv:2110.03651 第 38 页](https://arxiv.org/pdf/2110.03651#page=38)和[第 39 页](https://arxiv.org/pdf/2110.03651#page=39)的实际排印。修正是本次计算所得。最后一列为原文左端减原文右端。

| 位置 | 原文 | 本稿证明的版本 | 偏差 |
|---|---|---|---|
| II12S | $T_n(40,1548)$ | $T_n(40,1458)$ | $(2631501,2631502)$ |
| 猜想 7.3 第二式 | $+1735253n^2$ | $-1735253n^2$ | $(53756,53757)$ |
| 猜想 7.5 第一式 | $+17450401n$ | $-17450401n$ | $(-2353596,-2353595)$ |
| 猜想 7.5 最后一式 | 从 $n=1$ 求和 | 从 $n=0$ 求和 | $-6234077522125$ |

证明下面的修正式后，只要相减就可验证偏差。前三行分别用两个核之差、$3470506n^2$、$34900802n$ 计算。每个无权项的绝对值都不超过 $(3/5)^n$。设相减后所用权重的系数绝对值和为 $C$，从 $n=180$ 起的尾项之和至多
$$
\frac{2C\cdot180^5(3/5)^{180}}{1-(3/5)(181/180)^5}<10^{-16}.
$$
前 180 项只需有理运算。最后一行的差恰为漏掉的常数项取负。该组 Remark 7.3 中右端为零的公式也通过同一消元，不计入 $1/\pi$ 条数。

## I–V 型如何把权重降到一次

写 $T_n(b,c)=[X^n](X^2+bX+c)^n$。取 $s=1/d,\ \sigma=s(1-s)$，$K_2=16,\ K_3=27,\ K_4=64$。三种二项式积依次为
$$
B_2(n)=\binom{2n}n^2,\quad
B_3(n)=\binom{2n}n\binom{3n}n,\quad
B_4(n)=\binom{2n}n\binom{4n}{2n}.
$$
令 $F(w)={}_2F_1(s,1-s;1;w)$，$Y=wF'(w)$。I、II、III、IV、V 分别取 $(d,\ell)=(2,1),(3,1),(4,1),(2,2),(3,3)$。由角平均，
$$
G(z,b)=\sum_{n\ge0} B_d(n)T_{\ell n}(b,c)(z/K_d)^n
=\frac1\pi\int_0^\pi F(w)\,d\phi,\quad
w=zt^\ell,\quad t=b+2\sqrt c\cos\phi.
\tag{1}
$$
所有导数取在 $z=K_d/M$，$\theta=z\partial_z$，$\partial_b$ 固定 $c,z$。所有行都有 $|z|\max_\phi |t|^\ell<1$。把一对有理函数 $(p,q)$ 理解为 $pF+qY$ 的被积式。由高斯方程，
$$
\theta(p,q)=\left(\theta p+\frac{\sigma w q}{1-w},\ \theta q+p+\frac{wq}{1-w}\right),
\qquad \partial_b G\longleftrightarrow(0,\ell/t).
\tag{2}
$$
对只依赖 $w$ 的函数可用 $\theta=(t/\ell)\partial_t$。带撇公式也只需两个函数。下表表示将 (1) 的级数系数乘所列因子后，新的被积式为
$$
\begin{array}{c|l}
1/(n+1)& (1-w)Y/(\sigma w)\\
1/(2n-1)&-(1-w)(F+2Y)\\
1/(2n-1)^2&(1-w)(F+4Y).
\end{array}
\tag{3}
$$
后两行限于 $d=2$。各式逐项比较系数即得。例如 I–III 的单撇式用 $n(An+B)/(n+1)$，IV 的单撇式用 $(An^2+Bn+C)/((n+1)(2n-1))$，作部分分式分解即可。

令 $P=4c-(t-b)^2$。对任意有理函数 $h,k$，定义
$$
\mathcal D(h,k)=\left(
h'-\frac{P'}{2P}h+\frac{\sigma w'}{1-w}k,\quad
k'-\frac{P'}{2P}k+\frac{w'}w h+\frac{w'}{1-w}k\right).
\tag{4}
$$
这样 $\mathcal D(h,k)$ 乘列向量 $(F,Y)^{\mathsf T}$ 再除以 $\sqrt P$，就是 $(hF+kY)/\sqrt P$ 的导数。这里积分路径是 $b\pm2\sqrt c$ 之间的线段，负 $c$ 时也适用，取 $\sqrt P=2\sqrt c\sin\phi$。

**约化步骤。** 设目标被积式是 $(p,q)$，求常数 $\alpha,\beta,\gamma$ 和有理 $h,k$，使
$$
(p,q)=(\alpha,\beta+\gamma\ell/t)+\mathcal D(h,k).
\tag{5}
$$
具体取所有已知分母的最小公倍式 $D$，$D_0=\gcd(D,D')$。令 $h,k$ 各为 $P/D_0$ 乘次数至多 $\deg D_0+3$ 的待定多项式。通分、比较系数是有理线性方程。附录还容许一列 $\theta^2G$，并核对其系数始终为零。可以直接去掉这一列。

端点论证适用于下文的配平方约化。右侧全导数的积分在内点没有奇性，即使分开的有理系数有极点，原函数也只能有可去奇点，因为其导数在该处解析。两端处导数至多按距离的 $-1/2$ 次幂增长，原函数有有限极限。它是亚纯函数除以 $\sqrt P$，局部展开只有半整数次幂，故有限极限必为零。因此 (5) 的积分为 $\alpha G+\beta\theta G+\gamma\partial_bG$。

## 用已有的主式消去第二个参数导数

[成对的配平方证明](sun_pairing_I_V_zh.md)可以直接给出本节所需的主式和导数关系。它在每个点核验两条三次曲线之间的有理映射，得到下式的 $m,h$（该稿作 $u,h_+$）。[配方程序](sun_pairing_I_V_check_zh.md)同时逐项核对了本稿附录的 $j,l$。

前稿将 (1) 写为 $W F(x)F(y)$。设 $L(t)=t(1-t)F'(t)/F(t)$。前稿第一条代数变换及其微分给出 $L(y)=mL(x)-h$。对 $D=\theta,\partial_b$ 写
$$
w_D=D\log W,\quad X_D=\frac{Dx}{x(1-x)},\quad Y_D=\frac{Dy}{y(1-y)}.
$$
消去 $L(x)$ 后得到
$$
\partial_bG=jG+l\theta G,\quad
l=\frac{X_{\partial_b}+mY_{\partial_b}}{X_\theta+mY_\theta},\quad
j=w_{\partial_b}-lw_\theta-h(Y_{\partial_b}-lY_\theta).
\tag{6}
$$
这里只在评价点代入 $L(y)=mL(x)-h$。求导的是邻域中的乘积公式。IV 型和 V 型分别使用[前稿](sun_periods_zh.md)式 (8)、(9)，V 型的两条隐式方程中 $62,3840$ 在微分前分别写成 $b,b^2-4c$。分支沿原路径解析，故参数微分有效。

若主式为 $(A\theta+B)G=\Lambda/\pi$，只需核对
$$
A(\alpha+\gamma j)=B(\beta+\gamma l),\qquad
\Lambda_{\rm new}=\frac{\beta+\gamma l}{A}\Lambda .
\tag{7}
$$
例如 I1′ 的 (5) 给出 $(-49,-146,-3136)$，(6) 给出 $(-1/63,-1/21)$，故结果正好是 I1 的 $1/9$，亦即 $8/(3\pi)$。其余各式的 (5)–(7) 在附录中用精确数验算。

### 还需补出的三条主式

这三条在 [2020 年稿第 26–28 页](https://arxiv.org/pdf/1911.05456#page=26)，统一记作 $(A\theta+B)G=\Lambda/\pi$。

| 式 | $d$ | $(b,c,M)$ | $(A,B)$ | $\Lambda$ |
|---|---:|---|---|---|
| I5 | 2 | $(8,-2,256)$ | $(6,1)$ | $2\sqrt{8+6\sqrt2}$ |
| II13 | 3 | $(15,-5,-675)$ | $(9,2)$ | $7\sqrt{15}/8$ |
| II14 | 3 | $(18,-3,-1944)$ | $(39,7)$ | $9\sqrt3$ |

这里 $\ell=1$。Brafman 乘积公式给出 $W=1$，
$$
R=\sqrt{1-2bz+(b^2-4c)z^2},\quad
x,y=\frac{1-R\mp z\sqrt{b^2-4c}}{2},\qquad
X_\theta=Y_\theta=1/R.
$$
用到的互补周期公式为
$$
L(t)+L(1-t)=\frac{\sin(\pi s)}{\pi F(t)F(1-t)}.
\tag{8}
$$
这是高斯方程的 Wronskian，常数由 $F(1-t)$ 在 $0$ 的对数项确定。

I5 有 $y=1/2$ 且 $x/(x-1)=17-12\sqrt2$。先对 $x$ 作 Pfaff 变换，再用 $y$ 的 Landen 变换。具体地，在 $y=1/2$ 附近沿
$$
x/(x-1)=\left(\frac{1-\sqrt{1-y}}{1+\sqrt{1-y}}\right)^2,\qquad
F(x)=\frac{1+\sqrt{1-y}}{2\sqrt{1-x}}F(y)
$$
微分。代值给出 $F(x)/F(y)=2^{-1/4}$，$(m,h)=(\sqrt2,-1/8)$。于是 $B+Ah/(mR)=0$，用 (8) 求 $L(y)$ 即得 I5。

II13、II14 分别取 $N=5,7$。此时 $x>0>y$，且
$$
(x+y-2xy)^3=27x(1-x)y(1-y).
$$
从 $y=0$ 取 $x\sim y^2/27$ 的分支。二次变换给出 $F(x)^2/F(y)^2=m/2$ 及 $L(y)=mL(x)-h$，其中 $m=y(1-y)x'/[x(1-x)]$。这两个关系可由[前稿式 (5)](sun_periods_zh.md)在正实轴近零处推出，再延拓至负 $y$。在 $y<0$，多项式左减右在 $x=0,1/2$ 处异号，对 $0<x<1/2$ 关于 $x$ 的导数为正，所以分支唯一且无奇点。

再令 $r(t)=F(1-t)/F(t)$，使用前稿已验证的 $d=3$、次数 $N$ 的变换，在 $t=1-x$ 处检查 $r(x)=Nr(1-x)$，得到 $F(1-x)=\sqrt N F(x)$ 和 $L(1-x)=L(x)-k$。这里对代数对应的局部分支求导，取值点满足 $t=1-x$。所用的全部代数量为

| 式 | $x$ | $m$ | $h$ | $k$ |
|---|---|---|---|---|
| II13 | $1/2-11\sqrt5/50$ | $5/2$ | $\sqrt5/15$ | $-4\sqrt5/75$ |
| II14 | $1/2+(\sqrt{21}-13\sqrt3)/36$ | $(4+\sqrt7)/3$ | $(\sqrt3+\sqrt{21})/108$ | $-7\sqrt3/54+5\sqrt{21}/189$ |

代入 (8)，常数项 $B+A((1+m)k/2-h)/R$ 为零，剩余的 $\Lambda$ 为 $A(1+m)\sqrt{3/(2mN)}/(2R)$。这同时给出了 (6) 所需的变换数据。

## VI–IX 型如何复用配平方

写 $P=u(1-u)$，$a=a(u,z), b=b(u,z)>0$。这部分的 $z$ 就是未缩放的级数变量，评价点为 $1/M$。沿用 [VII、IX 型引理](sun_vii_ix_complete_zh.md)的双积分，积去内层 $x$，得到
$$
G(z)=\frac1\pi\int_0^1\frac R{\sqrt{aP}}F(w)\,du,\qquad
w=1-\frac ba,\qquad s=1/2.
\tag{9}
$$
为避免三种核重复计算，VI、VII、VIII 分别把外层 $T_n$ 的参数取为原式的一份、$(2,1)$、未平方的一份。若外层角平均两端为 $t_0,t_1$，内层平方因子为 $T_n(v,c)^2$，则
$$
D=v^2-4c,\quad s_i=\frac{zt_i}{1-Dzt_i},\quad
s_*=(1-u)s_0+us_1,\quad
R^2=(1+Ds_0)(1+Ds_1),\quad
a=1,\quad b=1-16c s_*(1+Ds_*).
$$
这是把[双积分的外层](sun_viii34_square_zh.md)作一次分式线性换元。VI1、VIII2 交换两端，以便直接使用旧配方。IX 型的 $R=1$，$a,b$ 取[引理中](sun_vii_ix_complete_zh.md)的两个一次式。各行的收敛界与主式相同。

**从配方得到可积分的向量。** 若 $r(r+a)(r+b)=-\delta PH^2$，令
$$
D_g=\frac{PH}{r+g}\left(g'-g\frac{r'}r\right),\quad
v_r=\left(\frac{D_a}{2a},\frac{aD_b-bD_a}{a(a-b)}\right).
\tag{10}
$$
在配平方引理式 (6) 中令 $K=c=0$，只取这一条曲线，常数项即为零。对内层积分 $\pi a^{-1/2}F(1-b/a)$ 作变分 $(\delta a,\delta b)=(-D_a,-D_b)$，即得 (10)。故把 $F$ 换成 $v_r\cdot(F,Y)$ 后，(9) 等于 $R\Phi(r,H)/\pi$。曲线取自 [VI](sun_vi_square_zh.md)、[VII、IX](sun_vii_ix_complete_zh.md)、[VIII1–2](sun_mixed_45_zh.md)、[VIII3–4](sun_viii34_square_zh.md)。另外取
$$
\begin{array}{c|l}
\mathrm{VII2}&4u(u-9)/81,\quad 8u(5u-9)/(81(u-2)^2)\\
\mathrm{VII7}&484u(121u-459)/210681 .
\end{array}
$$
VII7 还用[已证的线性主式](sun_vii7_square_zh.md)。其余十五行对线性主式的乘数均可取零。

**生成高次权重。** 将 $z$ 换成 $z(1+v)$，在 (9) 内展开到 $v^5$。令 $F(w+\eta)=\sum f_j\eta^j$，则 $f_0=F,\ f_1=Y/w$，且
$$
(j+1)(j+2)w(1-w)f_{j+2}
=(j^2+j+1/4)f_j+(j+1)^2(2w-1)f_{j+1}.
$$
将 $\eta=w(z(1+v))-w(z)$ 代入，再乘 $R(z(1+v))\sqrt{a(z)}/(R(z)\sqrt{a(z(1+v))})$。用 $\theta^k=\sum_{j=0}^k {k\brace j}z^j\partial_z^j$，其中花括号是第二类 Stirling 数，得到权重 $n^k$ 的两个有理函数。

对于给定五次权重，令目标向量等于若干 $v_r$ 的线性组合加上 (4)，其中导数改对 $u$ 求，(4) 中的 $P$ 改为 $aP$。VII7 再加入主式的向量。按 (5) 的方法比较系数即可。这里试探的 $h,k$ 以前因子 $P/D_0$ 起步，$k$ 再除以 $P$ 与 $w$ 分子的公因式，次数上界取 $\deg D_0+2$。这是给出可验证解的一个选择。$w$ 在区间内部可以为零，$Y/w=F'$ 在那里解析。上述端点论证说明所有引入的全导数均无边界贡献。

例如 VI2 取 $r=-u(u+3)/4,-(u+2)^2/4$，把 (4) 中平方类的常数归一到 $\delta=1$，$H$ 在 $0$ 的右邻域取正。第一条的 $\Phi=-1$，第二条为零。附录求出的两个乘数为
$$
-\frac{63598793902823201}{6174},\qquad
-\frac{3143374508174218}{3087}.
$$
乘上 $R=10\sqrt5/21$ 并取边界，得到 $317993969514116005\sqrt5/(64827\pi)$。全部 16 条均用同一个有理函数消元和边界公式检查。
