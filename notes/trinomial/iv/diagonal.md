# 对角情形的 15 条二次无理收敛比公式

[图谱 IVD01–IVD15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivd) · [核验程序](diagonal.py) · [运行记录](diagonal_check.txt) · [非退化公式](proof.md)

取 $s=\sqrt d$，各行都给出

$$
\sum_{n=0}^\infty\binom{2n}{n}^2 T_{2n}(2,1)
\frac{n+a}{(256D)^n}
=\sum_{n=0}^\infty
\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\frac{n+a}{D^n}
=\frac1{\pi\sqrt{K(1-1/D)}} .
$$

由于 $X^2+2X+1=(X+1)^2$，这里 $T_{2n}(2,1)=\binom{4n}{2n}$。这 15 条是 IV 型的退化情形。$D$ 带符号，根收敛因子为 $1/|D|$。P、N 分别指正负底数，编号只在本表内使用。图谱中的 IVD 编号按下表排列。其中 7 条已在 K4 族中收录，沿用 ZW 编号并补入等价的三项式写法。为去掉权重中的分母，图谱把等式两边同时乘以 $a$ 的分母，首行采用下文给出的简化权重。

| 编号 | $d$ | $D$ | $a$ | $K$ | 位／项 |
|---|---:|---|---|---:|---:|
| [IVD01 · ZW489](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW489) · N253 | 11 | $-9827984621125663524-2963248857605181600s$ | $\dfrac{78672187-19913040s}{631027540}$ | 253 | 19.29349 |
| [IVD02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD02) · N193 | 193 | $-17589444146551224-1266115894360200s$ | $\dfrac{268118881-15869442s}{2079810460}$ | 193 | 16.54628 |
| [IVD03 · ZW463](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW463) · P95 | 2 | $12512964619005561+8848002134846160s$ | $\dfrac{50572309-23655969s}{741263320}$ | 190 | 16.39839 |
| [IVD04 · ZW486](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW486) · N177 | 177 | $-2770619114524824-208252485253800s$ | $\dfrac{210206911-7901274s}{4392246740}$ | 177 | 15.74361 |
| [IVD05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD05) · P71 | 2 | $35412020358201+25040079730800s$ | $\dfrac{1949011-1110429s}{14174440}$ | 142 | 13.85018 |
| [IVD06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD06) · N133 | 19 | $-10604391242724-2432814199200s$ | $\dfrac{1940983-341520s}{16388260}$ | 133 | 13.32652 |
| [IVD07 · ZW462](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW462) · P65 | 65 | $7030948735521+872081860320s$ | $\dfrac{128531-10368s}{1609790}$ | 130 | 13.14804 |
| [IVD08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD08) · P51 | 17 | $117558967401+28512237600s$ | $\dfrac{182801-22104s}{2908360}$ | 102 | 11.37129 |
| [IVD09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD09) · N97 | 97 | $-53490756024-5431163400s$ | $\dfrac{905107-68262s}{7203220}$ | 97 | 11.02931 |
| [IVD10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD10) · N93 | 3 | $-28073664324-16208337600s$ | $\dfrac{17551-5088s}{264740}$ | 93 | 10.74933 |
| [IVD11 · ZW490](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW490) · N85 | 17 | $-7407275364-1796528160s$ | $\dfrac{182189-30456s}{1639820}$ | 85 | 10.17069 |
| [IVD12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD12) · P41 | 41 | $4422658401+690703200s$ | $\dfrac{16195-1863s}{121360}$ | 82 | 9.94671 |
| [IVD13 · ZW481](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW481) · P39 | 2 | $2190663801+1549033200s$ | $\dfrac{5983-2097s}{83720}$ | 78 | 9.64161 |
| [IVD14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SIV/IVD14) · N73 | 73 | $-887088024-103825800s$ | $\dfrac{329303-28146s}{2384180}$ | 73 | 9.24900 |
| [IVD15 · ZW482](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW482) · P35 | 10 | $508067721+160665120s$ | $\dfrac{1543-294s}{16120}$ | 70 | 9.00695 |

## N253 的简化式

令 $s=\sqrt{11}$，$D=-4(23541+7098s)^4$。将该行的等式乘以 $1865760s-4407260$ 得

$$
\boxed{\displaystyle
\sum_{n=0}^\infty
\frac{(1/4,1/2,3/4)_n}{(1)_n^3}
\frac{(1865760s-4407260)n+371688s-1197113}
{[-4(23541+7098s)^4]^n}
=\frac{3528(45-4s)}{\pi}.}
$$

此行的收敛因子、权重和右端 $\pi$ 前的系数全都属于 $\mathbb Q(\sqrt{11})$。

## 对角式的证明

以下用前稿的[周期乘积、配平方条件和整周期关系](proof.md)，以及下文的奇数次映射核验。记
$$
F(t)={}_2F_1(1/2,1/2;1;t),\qquad L(t)=t(1-t)F'(t)/F(t).
$$



记 $z=1/D$，表中编号的数字为 $N$。令 $0<t<0.001$，按下表取值，其中 $\delta=t(1-t)\,d\log|z|/dt$。

$$
\begin{array}{c|cccc}
&z&W&\delta&K\\ \hline
\mathrm P&16t^2(1-t)/(2-t)^4&(2-t)/2&(4-4t-t^2)/(2-t)&2N\\
\mathrm N&-16t(1-t)/(1-2t)^4&1-2t&(1+4t-4t^2)/(1-2t)&N
\end{array}
$$

在 IV 型乘积中取 $b=2,c=1,M=256/z$。两支重合后无权和为 $WF(t)^2$。令 $\beta=t(1-t)W'/(\delta W)$，$h=\delta(a+\beta)$。对无权和施加 $a+z\,d/dz$ 得

$$
S_0=\frac{W}{\delta}F(t)^2(2L(t)+h).
$$

N 行取 $(y,v,e)=(t,1,0)$。P 行置 $l=\sqrt{1-t}$，取
$$
y=((1-l)/(1+l))^2,\quad v=(1+l)^2/2,\quad e=l(1-l)/2.
$$
由 Landen 变换 $F(t)=2F(y)/(1+l)$，$L(t)=vL(y)+e$。[diagonal.py](diagonal.py) 在代数数域中逐行核验
$$
\mathcal C(t,y;N,-1/v,(h+e)/v).
$$
具体地，把 $1/z=i+j\sqrt d$ 代入相应有理函数后消根。以端点异号、导数界及 $\sqrt d>0$ 选取 $t$ 或 $l$ 的不可约因子。随后调用前稿的平方分母程序验证两条映射恒等式。由前稿整周期关系可知
$$
\pi F(t)^2(2L(t)+h)\in\sqrt{k/N}\,\mathbb Z,\qquad
k=2\;(\mathrm P),\quad k=1\;(\mathrm N).
$$
由表中有理函数直接得到 $(W/\delta)^2 k/N=1/(K(1-z))$，故 $\pi S_0\sqrt{K(1-z)}$ 为整数。对前 $j$ 项用 Arb 区间求和，尾界取
$$
|z|^j\left(\frac{j+a}{1-|z|}+\frac{|z|}{(1-|z|)^2}\right).
$$
归一化后的和与 1 之差小于 $10^{-150}$，所以这个整数等于 1。

## 平方分母核验

记 $u_t=-(t^2-t+1)/3,\ v_t=-(2-t)(1+t)(1-2t)/27,\ p_t=-(1-2t)/6$。
对 $\mathcal C(x,z_*;d,\ell,h)$，置

$$
D(Z)=Z^3+U Z+V,\quad (U,V)=(u_{z_*},v_{z_*}),\quad
G=(d\ell)^2u_x,\quad K=(d\ell)^3v_x,\quad
\sigma=-2d(\ell p_x-p_{z_*}-h).
$$

以 $\partial=2\sqrt D\,d/dZ$ 表示周期坐标的导数。需要找到首一多项式 $T_0$，次数为 $d-1$，使

$$
f=dZ-\sigma-\tfrac12\partial^2\log T_0,\qquad
D f_Z^2=f^3+Gf+K .
$$

此时 $T_0 f$ 还应是 $d$ 次首一多项式。这里映射的 $d$ 都是奇数。直接设 $T_0=Q^2$，$\deg Q=(d-1)/2$，并记 $g_*=dZ-\sigma$。第一式给出 $f=g_*-\partial^2\log Q$，故 $Q^2 f$ 自动具有要求的形式。将 $\partial^2 f=6f^2+2G$ 乘以 $Q^2$ 并整理得

$$
\begin{aligned}
0={}&Q\,\partial^4Q-4(\partial Q)(\partial^3Q)+3(\partial^2Q)^2\\
&-12g_*\big(Q\,\partial^2Q-(\partial Q)^2\big)
+(6g_*^2+2G-\partial^2g_*)Q^2 .
\end{aligned}
$$

这是 [common.py](../common.py) 中 `odd_map` 核验的双线性恒等式。为确定积分常数，先规定

$$
f=Z+\frac{U-G}{5Z}+\frac{V-K}{7Z^2}+O(Z^{-3}).
$$

具体地，令 $2Q'/Q=\sum_{i\ge0} t_i Z^{-i-1}$，这里撇号为 $d/dZ$。取

$$
t_0=d-1,\quad t_1=\sigma,\quad
t_2=\frac{(U-G)/5-Ut_0}{3},\quad
t_3=\frac{(V-K)/7-3U t_1-2V t_0}{5}.
$$

写 $Q=Z^{(d-1)/2}\sum q_jZ^{-j}$。由 $q_0=1,\ 2j q_j=-\sum_{i=1}^j t_i q_{j-i}$ 确定前三个系数。对 $j\ge4$，双线性式乘 2 后按降幂比较，第 $j$ 个未知系数的乘子是 $8j(j-3)(2j-1)(2j+1)$。程序递推至 $Q$ 的常数项，并核验所有余下系数为零。加速时将 $Q(Z(v+t))Q(Z(v-t))$ 对 $t$ 作二阶和四阶求导，把同次幂的乘积按 $1,(i-j)^2,(i-j)^4$ 分组。坐标缩放 $Z\mapsto cZ$ 同时将 $U,G$ 乘 $c^2$、$V,K$ 乘 $c^3$、$\sigma$ 乘 $c$，恒等式等价。程序在可行时用子域中的坐标计算。

现在 $\partial^2 f=6 f^2+2G$ 保证 $D f_Z^2-f^3-Gf$ 为常数。由上面的无穷远展开，这个常数恰为 $V-7(V-K)/7=K$，从而恢复所需映射。

在本目录执行 `python diagonal.py`。需 Python 3.10 以上、python-flint 和 SymPy，保留上级目录中的 [common.py](../common.py)。
