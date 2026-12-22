# 十八条几何收敛的 IV 型级数

[在图谱中查看这 18 条](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivg) · [独立核验程序](iv_geometric_verify.py) · [I 至 V 型的周期计算](sun_pairing_I_V_zh.md)

记 $T_m(b,c)=[x^m](x^2+bx+c)^m$。下表的编号链接到完整公式。IVG01 至 IVG08 直接使用两条配平方，后十条先证明对应的起始式再作换元。每组按收敛因子从小到大排列。十八个 $b^2/c$ 两两不同。

| 编号 | $(b,c)$ | 收敛因子 | 十进制位数／项 | 起始式 |
|---|---|---:|---:|---|
| [IVG01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG01) | $(8142,-59)$ | 0.0000142399430 | 4.8465 | 直接式 |
| [IVG02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG02) | $(270,-3)$ | 0.000658327847 | 3.1816 | 直接式 |
| [IVG03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG03) | $(90,-3)$ | 0.00591715976 | 2.2279 | 直接式 |
| [IVG04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG04) | $(66,-11)$ | 0.0400000000 | 1.3979 | 直接式 |
| [IVG05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG05) | $(18,-3)$ | 0.142857143 | 0.8451 | 直接式 |
| [IVG06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG06) | $(266266,-11)$ | 0.185700483 | 0.7312 | 直接式 |
| [IVG07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG07) | $(15,-5)$ | 0.326530612 | 0.4861 | 直接式 |
| [IVG08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG08) | $(18,6)$ | 0.559320812 | 0.2523 | 直接式 |
| [IVG09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG09) | $(280,-2)$ | 0.000408204949 | 3.3891 | [IV6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV6) |
| [IVG10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG10) | $(520,-26)$ | 0.00153905508 | 2.8127 | [IV12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV12) |
| [IVG11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG11) | $(12920,-5)$ | 0.00276816642 | 2.5578 | [IV17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV17) |
| [IVG12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG12) | $(4680,-13)$ | 0.0123077223 | 1.9098 | [IV13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV13) |
| [IVG13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG13) | $(112,-14)$ | 0.0179397747 | 1.7462 | [IV8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV8) |
| [IVG14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG14) | $(40,-5)$ | 0.0506917239 | 1.2951 | [IV7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV7) |
| [IVG15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG15) | $(24,-6)$ | 0.176571488 | 0.7531 | [IV4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV4) |
| [IVG16](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG16) | $(720,-5)$ | 0.312523018 | 0.5051 | [IV10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV10) |
| [IVG17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG17) | $(120,-10)$ | 0.402605484 | 0.3951 | [IV5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV5) |
| [IVG18](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG18) | $(504,-21)$ | 0.584067515 | 0.2335 | [IV9](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV9) |

下面用 IVG 编号的数字部分指代对应的公式。把目标写成

$$
S=\sum_{n\ge0}\binom{2n}{n}^{2}T_{2n}(b,c)\frac{A+Bn}{M^n}
=\frac{C}{\pi},\qquad C>0.
$$

证明先把无权和分解为两个椭圆周期的乘积，再用两条有理函数恒等式消去导数。消去后，$\pi S/C$ 落在离散集合中，一个很粗的区间便能确定它。前八条直接用配平方得到，新增十条先验证各自的起始式，再对生成函数换元。

## 从生成函数到两个周期

令 $z=16/M$，$\dot f=z\,df/dz$，$F(t)={}_2F_1(1/2,1/2;1;t)$，$g(t)=t(1-t)$。写

$$
\begin{aligned}
H(z)&=\sum_{n\ge0}\frac{(1/2)_n^2}{(1)_n^2}T_{2n}(b,c)z^n,\\
U&=\sqrt{z}\sqrt{b^2-4c},\qquad J=\sqrt{(1+U^2)^2-4b^2z},\\
V&=\sqrt{\frac{1+U^2+J}{2}},\qquad R=b\sqrt{z}/V,\qquad
X=\frac{V+U}{1+R},\quad Y=\frac{V-U}{1+R}.
\end{aligned}
$$

这里 $V(0)=1$，负实轴上取 $\sqrt z=i\sqrt{|z|}$。利用 $V^2+R^2=1+U^2$ 得

$$
\frac{X-Y}{1+XY}=U,\qquad
\frac{(X+Y)(1-XY)}{(1+XY)^2}=b\sqrt z .
$$

把 $T_m(b,c)=(b^2-4c)^{m/2}P_m(b/\sqrt{b^2-4c})$ 代入 [Wan–Zudilin，定理 3 式 (10)](https://archive.mpim-bonn.mpg.de/id/eprint/973/1/preprint_2011_37.pdf#page=8)，其中 $P_m$ 为 Legendre 多项式，便有

$$
H(z)=\frac{F(1-X^2)F(1-Y^2)}{1+R}=W F(x)F(y).
\tag{1}
$$

为在实区间内计算，依下表取参数。

| 情形 | $x$ | $y$ | $W$ |
|---|---|---|---|
| $M>0,\ c>0$ | $1-X^2$ | $1-Y^2$ | $1/(1+R)$ |
| $M>0,\ c<0$ | $1-X^{-2}$ | $1-Y^2$ | $1/(V+U)$ |
| $M<0$ | $\tfrac12(1-(V-UR)/(1-R^2))$ | $\tfrac12(1-(V+UR)/(1-R^2))$ | $(1-R^2)^{-1/2}$ |

第二行用 Pfaff 变换。第三行中 $X,Y$ 均在单位圆上，Landen 变换再接 Pfaff 变换给出

$$
F(1-X^2)=\frac{2}{1+X}F\left(\frac{(1-X)^2}{(1+X)^2}\right)
=X^{-1/2} F\left(\frac{2-X-X^{-1}}4\right).
$$

从 $z=0$ 沿直线到各目标点，正轴上 $J>0$ 且 $V>U\ge0$，负轴上 $V>0$，$X,Y$ 都避开 $-1$。故这些公式从原点附近延拓到所需的分支。

令 $L(t)=g(t)F'(t)/F(t)$。对 (1) 施加 $A+Bz\partial_z$ 得

$$
\begin{aligned}
S&=WF(x)F(y)\,[a+b_x L(x)+b_y L(y)],\\
a&=A+B\dot W/W,\qquad b_x=B\dot x/g(x),\qquad b_y=B\dot y/g(y).
\end{aligned}
\tag{2}
$$

核验程序中的 `points` 使用 $\dot U=U/2$，$\dot V/V=(U^2-R^2)/(2J)$ 及 $\dot R/R=(V^2-U^2)/(2J)$。

## 如何找负底数的例子

令 $r(t)=F(1-t)/F(t)$。搜索时先选两个小整数 $m,N$，解 $r(x)=\sqrt{mN}$，$r(y)=\sqrt{N/m}$，再逆推 $b^2/c,M/c$。对表中前七条，取

$$
a_1=1-x-y,\quad K=a_1+2xy+2\sqrt{xy(1-x)(1-y)},\quad V=a_1/K.
$$

由 $K=(1-R^2)^{-1}$ 及 $V^2+R^2=1+U^2$，可得

$$
\frac{b^2}{c}=-\frac{4V^2(1-K)}{1-V^2},\qquad
\frac Mc=\frac{64K}{1-V^2}.
$$

例如 $(m,N)=(3,11)$ 给出 $b^2/c=-396,M/c=160000$，取 $(b,c,M)=(66,-11,-1760000)$。下述精确检验直接从整数参数开始，故搜寻时对实数的识别精度不影响证明。

## 一条配平方给出的周期关系

定义

$$
\begin{aligned}
D_t(Z)&=Z^3+U_t Z+V_t,\\
U_t&=-\frac{t^2-t+1}{3},\quad
V_t=-\frac{(2-t)(1+t)(1-2t)}{27},\quad p_t=-\frac{1-2t}{6}.
\end{aligned}
$$

在 $Y_0^2=D_t(Z)$ 上取 $dv=dZ/(2Y_0)$。沿两个较小实根间的闭路记 $\omega_t=\int dv>0$，$\eta_t=\int Z\,dv$。代入 $Z=-(1+t)/3+t\sin^2\theta$ 可得

$$
\omega_t=\pi F(t),\qquad L(t)=p_t-\frac{\eta_t}{2\omega_t}.
\tag{3}
$$

具体地，若 $K_t,E_t$ 是以 $t$ 为参数的第一、第二类完全椭圆积分，则 $\omega_t=2K_t$，$\eta_t/\omega_t=(2-t)/3-E_t/K_t$。用 $2g(t)K_t'=E_t-(1-t)K_t$ 即得 (3)。

固定 $x,y$。给定正整数 $N$ 和实数 $\ell\ne0,h$，写 $r=N\ell$，$s=-2N(\ell p_x-p_y-h)$。取次数为 $N,N-1$ 的两个首一多项式 $P,T$，记 $f=P/T$。需要核验的恒等式是

$$
\begin{aligned}
D_y(f')^2&=f^3+r^2 U_x f+r^3 V_x,\\
2D_y(T'/T)'+D_y'T'/T&=NZ-s-f .
\end{aligned}
\tag{4}
$$

这里撇号对 $Z$ 求导。令 $R_0=f/r$，第一式正是 $D_x(R_0)=D_y(R_0')^2/r$，即把两个三次多项式之商配成常数乘平方。

取 $\alpha^2=r$。用满足 $(\wp_t')^2=4D_t(\wp_t)$ 的 Weierstrass 函数作参数，第一式及无穷远的首项给出 $R_0(\wp_y(v))=\wp_x(\alpha v)$。这是因为两边在 $v=0$ 附近有相同的逆积分坐标。特别地，$\alpha\omega_y$ 是 $\wp_x$ 的周期。

把 (4) 第二式沿平移后避开极点的 $\omega_y$ 周期积分。左端是 $\tfrac12\,d^2\log T(\wp_y(v))/dv^2$，其积分为零。记 $\eta_x(\lambda)$ 为 $\wp_x$ 沿整周期 $\lambda$ 的积分，则

$$
N\eta_y-s\omega_y=\alpha\eta_x(\alpha\omega_y).
$$

由[Legendre 关系](https://dlmf.nist.gov/23.2.E14)，$\omega_x\eta_x(\alpha\omega_y)-\alpha\omega_y\eta_x\in2\pi i\mathbb Z$。用 (3) 消去这两个积分，得到

$$
\pi F(x)F(y)\,[L(y)-\ell L(x)+h]\in
\frac{i\alpha}{N}\mathbb Z .
\tag{5}
$$

## 用两条配平方核对一次权重

第一张表给出前八式的配平方次数。第二张表给出第 9 至 18 式所用的起始式和相应次数。$d$ 控制所需的整数精度。

| 式号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $N_+$ | 3 | 3 | 3 | 3 | 3 | 11 | 3 | 3 |
| $N_-$ | 59 | 31 | 19 | 11 | 7 | 23 | 5 | 1 |
| $d$ | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

| 式号 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 起始式 | IV6 | IV12 | IV17 | IV13 | IV8 | IV7 | IV4 | IV10 | IV5 | IV9 |
| $N_+$ | 3 | 3 | 5 | 5 | 3 | 3 | 3 | 7 | 5 | 7 |
| $N_-$ | 34 | 26 | 38 | 26 | 14 | 10 | 6 | 10 | 6 | 6 |
| $d$ | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

在包含 $x,y$ 和式 (2) 各代数系数的实代数数域内解

$$
d^2 W^2(b_x+u b_y)^2=4N_-C^2u,\qquad u\ne0.
\tag{6}
$$

故 $u>0$。依次核验 (4) 的两组数据 $(N_+,u,h_+)$、$(N_-,-u,h_-)$。先从第一条映射恢复 $h_+$，再取

$$
\lambda_\pm=\tfrac12(b_y\mp b_x/u),\qquad
h_-=(a-\lambda_+h_+)/\lambda_- .
$$

于是 (2) 方括号恰为 (5) 中两个方括号分别乘 $\lambda_+,\lambda_-$ 后的和。第一条的左边为实数，右边是纯虚数的整数倍，故为零。第二条给出

$$
\frac{\pi S}{C}\in
\frac{W\lambda_-}{C}\sqrt{\frac{u}{N_-}}\,\mathbb Z
=\frac1d\mathbb Z .
$$

程序 `periodic_value` 用 Arb 对 (2) 作区间运算，其中 $F'(t)={}_2F_1(3/2,3/2;2;t)/4$。这两张表中的十八个起点都满足 $|\pi S/C-1|<1/(2d)$，所以这个数只能是 $1$。

[iv_geometric_verify.py](iv_geometric_verify.py) 中的 `get_h` 和 `certify_map` 给出上述有限代数检验。具体地，在无穷远写 $f=Z+\sum_{j\ge1}c_j Z^{-j}$。由 (4) 第一式依次解出 $c_j$。先令 $Tf$ 中 $Z^{-1}$ 至 $Z^{-(N-1)}$ 的系数为零来试求 $T$，再用它的次高项 $-s$ 得到 $h_+$。已知 $s$ 后，第二式逐次确定 $T'/T$ 的 Laurent 系数，从而恢复首一的 $T$，取 $Tf$ 的多项式部分为 $P$。最终检验把 (4) 的两式清分母，在有理数的有限扩张内逐项检查余式为零。恢复过程只负责提供候选多项式。

## 新增十式的统一变换

取 [孙智伟的 IV 型清单](https://arxiv.org/pdf/1102.5649v47#page=24) 中 $c=1$、$M>16(b+2)^2$ 的一条。`iv_geometric_verify.py` 的 `sources` 记录所用十个起点的全部整数参数和代数常数，上文的两条配平方逐一证明这些起始式。以下换元给出主表第 9 至 18 式。

| 图谱编号 | 起始式 | $b$ | $\sqrt M$ | $A$ | $B$ | $C$ |
|---|---|---:|---:|---:|---:|---|
| [IVG09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG09) | [IV6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV6) | 198 | 39200 | 899 | 14280 | $1155\sqrt{6}$ |
| [IVG10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG10) | [IV12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV12) | 102 | 10400 | 14 | 195 | $85\sqrt{39}/12$ |
| [IVG11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG11) | [IV17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV17) | 5778 | 439280 | 3967 | 57720 | $2890\sqrt{19}$ |
| [IVG12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG12) | [IV13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV13) | 1298 | 46800 | 263 | 3230 | $675\sqrt{26}/4$ |
| [IVG13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG13) | [IV8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV8) | 30 | 896 | 2 | 21 | $5\sqrt{7}/2$ |
| [IVG14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG14) | [IV7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV7) | 18 | 320 | 13 | 120 | $12\sqrt{15}$ |
| [IVG15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG15) | [IV4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV4) | 10 | 96 | 1 | 8 | $10\sqrt{2}/3$ |
| [IVG16](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG16) | [IV10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV10) | 322 | 2304 | 5 | 56 | $72\sqrt{7}/5$ |
| [IVG17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG17) | [IV5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV5) | 38 | 240 | 1 | 10 | $15\sqrt{6}/4$ |
| [IVG18](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVG18) | [IV9](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IV9) | 110 | 576 | 3 | 56 | $30\sqrt{7}$ |

记 $\Delta=b^2-4$，令 $k$ 为 $\Delta$ 的无平方因子部分，取

$$
h=\Delta z,\quad H_0=V^2=\frac{1+h+J}{2},\qquad
b_1=\sqrt{k\Delta},\quad c_1=-k,\quad
z_1=\frac{z}{kH_0^2},\quad M_1=kM H_0^2 .
$$

这样选 $k$ 使 $b_1,c_1$ 都是整数。以 $(b_1,c_1,z_1)$ 重算 (1) 的中间量，直接代入有

$$
V_1=1/V,\qquad U_1=R/V,\qquad R_1=U/V,\qquad
J_1=(1-h)/H_0>0.
$$

于是 $X_1=1/X,\ Y_1=Y$。由式 (1) 后参数表中 $M>0,c<0$ 的一行，两个椭圆周期的自变量都保持原值，前因子变为 $V/(1+R)$。把参数写在下标，便得到生成函数恒等式

$$
H_{b_1,c_1}(z_1)=V H_{b,1}(z).
\tag{7}
$$

写 $\delta=\dot V/V=(H_0-1)/(2J)$，则 $\dot z_1/z_1=1-4\delta=(1-h)/J$。在 (7) 中把 $H_{b,1}$ 写成左边除以 $V$，施加 $A+Bz\partial_z$，得到新权重和新常数

$$
\widetilde A=A-B\delta,\qquad
\widetilde B=B(1-4\delta),\qquad
\widetilde C=VC.
$$

最后以同一正因子乘这三个量，使 $A_1+B_1 n$ 的整数系数及根式系数互素。化简时只需用

$$
\frac{A_1}{B_1}=\frac14+\frac{(4A-B)J}{4B(1-h)},\qquad
C_1^2=\frac{B_1^2 J^2 H_0}{B^2(1-h)^2} C^2,\quad C_1>0.
$$

例如第 15 式从 IV4 的 $(b,M,A,B,C)=(10,96^2,1,8,10\sqrt2/3)$ 出发。此时 $k=6$，$h=1/6$，$J=\sqrt6/3$，故 $(b_1,c_1)=(24,-6)$，$M_1=28032+10752\sqrt6$，$A_1+B_1 n=5-\sqrt6+20n$，$C_1=10(1+\sqrt6)/3$。

这十式的收敛因子都有一个简洁的表示。由 $R^2 V^2=b^2z$ 及 $0<R<V$ 可知

$$
\rho_1=\frac{16(b_1^2-4c_1)}{M_1}=\frac{R^2}{V^2}
=\frac{1+h-J}{1+h+J}<1.
$$

## 几何收敛与尾项界

对 $c<0$，由二项展开得

$$
T_{2n}(b,c)=\frac1\pi\int_0^\pi
(b+2i\sqrt{-c}\cos\theta)^{2n}\,d\theta .
$$

正 $c$ 时把 $i\sqrt{-c}$ 换为 $\sqrt c$。这给出收敛因子上界

$$
\rho=\frac{16}{|M|}
\begin{cases}
b^2-4c,&c<0,\\
(b+2\sqrt c)^2,&c>0 .
\end{cases}
$$

这个上界恰为根值上极限。事实上 $\sum_{m\ge0}T_m(b,c)t^m=(1-2bt+(b^2-4c)t^2)^{-1/2}$，取偶部时最近的分支点没有抵消。其余系数的根值极限由中央二项式系数直接得到。主表的十八条公式都有 $\rho<1$，从第 $k$ 项起的尾项绝对值不超过

$$
\rho^k\left(\frac{A+Bk}{1-\rho}+\frac{B\rho}{(1-\rho)^2}\right).
$$


## 如何核验

在仓库根目录运行 `python notes/iv_geometric_verify.py`，需 Python 3.10 或以上版本、SymPy 和 python-flint。程序按表中顺序给出两张有理映射的次数，作区间核验并检查级数的尾项界。另可用 `python tests/check_trinomials.py` 直接读取网页数据中的 LaTeX 并求和，核对录入的权重和分母。
