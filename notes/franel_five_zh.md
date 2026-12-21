# 五条 Franel 数与广义中心三项式系数的级数

设 $f_n$ 为 Franel 数，$T_n(m,1)$ 为广义中心三项式系数，即
$$
f_n=\sum_{j=0}^n\binom nj^3,\qquad
T_n(m,1)=[X^n](X^2+mX+1)^n.
$$
以下五式都在[孙智伟《New series for powers of π and related congruences》猜想 6.1 的十二式](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=47)之外。前两式是原文 (6.9) 和 (6.12) 的伴随式，后三式来自两种配平方条件的交点。

**有理参数。** 分母的两个底数分别是 $94080=2^7\cdot3\cdot5\cdot7^2$ 和 $453600=2^5\cdot3^4\cdot5^2\cdot7$。
$$
\sum_{n\ge0}(2277n-412)\frac{f_nT_n(9602,1)}{94080^n}
=\frac{2156\sqrt{15}}{\pi}.
\tag{1}
$$
$$
\sum_{n\ge0}(12870n-439)\frac{f_nT_n(39202,1)}{453600^n}
=\frac{6930\sqrt{14}}{\pi}.
\tag{2}
$$

**二次无理参数。** 第三式收敛最快，收敛比约为 $0.42265$。
$$
\sum_{n\ge0}(33n+13-4\sqrt3)
\frac{f_nT_n(2+2\sqrt3,1)}{(72+40\sqrt3)^n}
=\frac{\sqrt{576+344\sqrt3}}{\pi}.
\tag{3}
$$
$$
\sum_{n\ge0}(30n+11-4\sqrt6)
\frac{f_nT_n(38+16\sqrt6,1)}{(432+176\sqrt6)^n}
=\frac{\sqrt{3096+1264\sqrt6}}{\pi}.
\tag{4}
$$
$$
\sum_{n\ge0}(18n+5-\sqrt{10})
\frac{f_nT_n(102+32\sqrt{10},1)}{(1680+528\sqrt{10})^n}
=\frac{26\sqrt6+12\sqrt{15}}{5\pi}.
\tag{5}
$$

**统一记号。** 下文将五式写作
$$
 S=\sum_{n\ge0}(An+B)\frac{f_n T_n(m,1)}{M^n}=\frac W\pi.
$$
令
$$
a=\frac{8(m-2)}M,\qquad b=\frac{8(m+2)}M.
$$
五式都满足 $0<a<b<1$，相邻两项之比趋于 $b$，依次为
$$
\frac{49}{60},\qquad\frac{121}{175},\qquad
1-\frac{\sqrt3}{3},\qquad 4-\frac{4\sqrt6}{3},\qquad
\frac{20-4\sqrt{10}}{15}.
$$
下面把级数写成二重积分。两条曲线给出所需的权重，其中一条在积分域内可能产生极点。减去一个对数微分后，五个常数都能从左端点 $a$ 直接读出。

## 两个组合数的积分

由二项式定理，有
$$
f_n=\operatorname{CT}_{X,Y}\left[(1+X)(1+Y/X)(1+1/Y)\right]^n .
$$
令 $H=2+X+X^{-1}$，则方括号内等于 $H+(1+1/X)Y+(1+X)/Y$。设 $P$ 为方括号内的式子。在单位圆上 $|P|\le 8$。对于 $0\le u<1$，先将几何级数求和，再用
$$
 \operatorname{CT}_Y\frac{1}{\alpha-\beta Y-\gamma/Y}
 =\frac1\alpha\sum_{k\ge0}\binom{2k}k
 \left(\frac{\beta\gamma}{\alpha^2}\right)^k
 =\frac{1}{\sqrt{\alpha^2-4\beta\gamma}}
$$
取 $Y$ 的常数项，得
$$
F(u)=\sum_{n\ge0}f_n(u/8)^n
=\operatorname{CT}_X\frac1{\sqrt{(1-uH/8)^2-u^2H/16}}.
$$
将 $X$ 的常数项写成 $X=e^{i\theta}$ 的角平均。令 $x=\tan^2(\theta/2)$，则 $H=4/(1+x)$，平均测度为 $dx/(\pi\sqrt x(1+x))$，故
$$
 F(u)=\frac1\pi\int_0^\infty\frac{dx}{\sqrt{xQ(x,u)}},\qquad
 Q(x,u)=x^2+2h x+L,\quad h=1-\frac u2-\frac{u^2}8,\quad L=1-u .
\tag{6}
$$

又由余弦的偶次矩，
$$
T_n(m,1)=\frac1\pi\int_0^\pi(m+2\cos\phi)^n\,d\phi .
$$
取 $u=8(m+2\cos\phi)/M$，由 $a,b$ 的定义可知 $du/d\phi=-\sqrt{(u-a)(b-u)}$。记
$$
D=(u-a)(u-b),\qquad Z=\sqrt{-D xQ(x,u)}.
$$
因为 $0<a<b<1$，有 $Q(x,u)\ge(1-b)(1+x)^2$。又 $f_n\le 8^n$，故在 $[a,b]$ 上可以逐项求导并交换积分。于是每条级数的左端为
$$
\begin{aligned}
S&=\frac1\pi\int_0^\pi\big(BF(u)+AuF'(u)\big)\,d\phi\\
 &=\frac1{\pi^2}\int_a^b\int_0^\infty
 \left(B-\frac{AuQ_u}{2Q}\right)\frac{dx\,du}{Z}.
\end{aligned}
\tag{7}
$$
**收敛速度。** 固定 $X$，平移 $Y$ 的幅角后，$P$ 可写成 $H+2\sqrt H\cos\psi$，取值在 $[-1,8]$。负值部分对 $f_n$ 的贡献绝对值至多为 $1$。对任意小的 $\varepsilon>0$，取值大于 $8-\varepsilon/2$ 的区域有正测度，相比之下，取值小于 $8-\varepsilon$ 的区域的贡献按指数衰减。因此 $f_{n+1}/f_n\to8$。同理，$T_{n+1}(m,1)/T_n(m,1)\to m+2$。故级数相邻项之比趋于 $b$。

## 一条曲线给出一个微分恒等式

要把 (7) 化成边界积分，可以先将被积函数写成两个偏导数之和。关键在于控制微分形式在曲线 $x=y(u)$ 上的极点。沿这条曲线，若根号 $Z$ 只差一个常数就是有理函数，便可以把极点的系数调成常数。

下标 $x,u$ 表示偏导，撇号表示对 $u$ 的全导数。设非零有理函数 $y=y(u)$ 满足
$$
q=Q(y,u),\qquad F_y=yq,\qquad D F_y=\delta_y K_y^2
\tag{8}
$$
其中 $\delta_y$ 为非零常数，$K_y$ 是非零有理函数。这就是所需的配平方。定义
$$
w=\frac{y'}{y},\quad e=\frac{q'}q-2w,\qquad
\begin{cases}
 2h'j-2h g=e,\\
 L'j-2L g=(y+2h)e+2hw-2h'.
\end{cases}
$$
这个方程组的行列式为 $-3u^2/4$。写 $j_y=j$，$g_y=g$，$w_y=w$，并令
$$
\begin{aligned}
U_y&=K_y\left(j+\frac1{x-y}\right),&
V_y&=K_y x\left(g+\frac{w}{x-y}\right),\\
\Psi_y&=j'+\frac12\left(\frac{F_y'}{F_y}j-g\right),&
p_y&=D K_y\Psi_y .
\end{aligned}
$$
这条曲线给出的微分恒等式为
$$
\boxed{\displaystyle
\partial_u\frac{U_y}{Z}+\partial_x\frac{V_y}{Z}=\frac{p_y}{D Z}.}
\tag{9}
$$

**验证。** 两边之差乘以 $2Z$，利用 $yw=y'$ 及 $2K_y'/K_y=D'/D+F_y'/F_y$，再乘以 $(x-y)Q/K_y$，所得是
$$
 \left(2g(x-y)+\frac{q'}q\right)Q
 -\big(j(x-y)+1\big)Q_u
 -\big(g(x-y)+w\big)x Q_x .
$$
三次项相消，代入 $x=y$ 也为零。除以 $x-y$ 后，令所得一次式的两个系数为零，恰为上面的方程组。

**合并。** 现在取两条曲线 $r,s$，使
$$
 p_r+p_s=(B-A)D+\tfrac12 AuD' .
\tag{10}
$$
取 $U=Au+U_r+U_s$，$V=V_r+V_s$。因为
$$
 \partial_u\frac{Au}{Z}
 =\frac{1}{Z}\left(A-\frac{AuD'}{2D}-\frac{AuQ_u}{2Q}\right),
$$
由 (9)、(10) 得到
$$
 \partial_u\frac UZ+\partial_x\frac VZ
 =\frac1Z\left(B-\frac{AuQ_u}{2Q}\right).
\tag{11}
$$
这就将 (7) 中的线性权重化为两条曲线的贡献。

## 五对曲线与证书

表中行号对应公式编号。为缩短分式，定义
$$
\begin{aligned}
R_1&=-\frac{243(u-a)(a-1)^2}{(a+8)((a+8)u-10a+1)^2},\\
R_2&=\frac{27(u-a)(u-1)}{(a-1)^2(a+8)},\qquad
S_1=-\frac{(b-4)^2(u-a)}{16(u-b)} .
\end{aligned}
$$
选用的两条曲线为
$$
\begin{array}{c|c|c}
 & r & s\\\hline
1&-\dfrac{49u-40}{16(16u-13)^2}
 &-\dfrac{(49u-40)(81u-65)^2}{240(6u-5)^2(60u-49)}\\
2&\dfrac{25(u-1)(81u-56)(2025u-1376)^2}{8(6067u-4192)^2}
 &-\dfrac{(81u-56)(256u-175)^2}{448(10u-7)^2(175u-121)}\\
3&R_2&-\sqrt3/2\\
4&R_2&S_1\\
5&R_1&S_1
\end{array}
$$

给定下表中的 $p_r$，由 (10) 定义 $p_s$，再取 $K_y=p_y/(D\Psi_y)$。在第 3、4、5 行分别用 $t=\sqrt3,\sqrt6,\sqrt{10}$。
$$
\begin{array}{c|l|c}
 &p_r(u)&-\delta_s\\\hline
1&11(16905u^2+15689u-24080)/420&1/4410^2\\
2&11(85302u^2+73775u-91784)/405&1/17955^2\\
3&(5+t)u^2+(28t-36)u/3+(32t-60)/3&(13+4t)/3267\\
4&(4+t)u^2+(29t-54)u/3+(40t-120)/3&(5-2t)/108\\
5&((210+12t)u^2+(133t-240)u+360-160t)/75&(275-50t)/26244
\end{array}
$$
通分并在后三行用 $t^2=3,6,10$ 分别化简，得到
$$
 D rQ(r,u)=K_r^2/W^2,\qquad
 D sQ(s,u)=\delta_s K_s^2 .
\tag{12}
$$
因此 (8) 成立，且 $\delta_r=1/W^2$。另记
$$
 C=Au+K_r j_r+K_s j_s,\qquad
 C_0=\begin{cases}C,&s<0,\\ C-K_s/(1+s),&s>0.\end{cases}
$$
表中 $r/(u-a)$ 在 $[a,b]$ 上严格为负且有限。第 3 行 $s$ 是负常数，其余各行 $s(b-u)/(u-a)$ 在闭区间上严格为正且有限。由上表还可直接核对
$$
 C_0/D,\ K_r/D\ \text{在两端有限},\qquad (K_r/D)(a)>0 .
\tag{13}
$$
这些都是一元有理函数的检验，文末给出复核方法。

## 消去极点，再取实端点的极限

令 $\omega=(U\,dx-V\,du)/Z$。在 $a<u<b$ 内，若 $Q(r,u)$ 为零，由 (12) 它必为偶数阶零点，$K_r$ 至少有一阶零点，故 $K_r j_r,K_r g_r$ 中来自 $q'/q$ 的极点可消。第 3 行 $s<0$，取 $I\,dx-J\,du=\omega$。其余四行 $s>0$，由 (12) 知 $\kappa=K_s/\sqrt{-DsQ(s,u)}$ 是常数，因为它连续且 $\kappa^2=-1/\delta_s$。取
$$
 I\,dx-J\,du=\omega-\kappa\,d\log\left|\frac{\sqrt x-\sqrt s}{\sqrt x+\sqrt s}\right|.
$$
对数微分等于 $\sqrt{s/x}\,(dx-w_s x\,du)/(x-s)$。令 $v(x)=Q(x,u)^{-1/2}$。相减后，$\omega$ 中乘在 $dx-w_s x\,du$ 前的极点项变为
$$
 \frac{K_s}{\sqrt{-Dx}}\frac{v(x)-v(s)}{x-s}.
$$
差商在 $x=s$ 处光滑。对数微分在两侧的外微分为零，故由连续性，(11) 左边处处可换成 $\partial_u I+\partial_x J$。在 $u$ 的任一内闭区间上，$J$ 在 $0$ 和 $\infty$ 处分别为 $O(\sqrt x)$ 和 $O(x^{-1/2})$，均匀成立。先将 $x$ 限制在 $[\varepsilon,R]$，在矩形上积分，令 $\varepsilon\to0$、$R\to\infty$，再让 $u$ 的区间趋于 $[a,b]$。由 (7) 得
$$
 \pi S=\mathcal I(b^-)-\mathcal I(a^+),\qquad
 \mathcal I(u)=\frac1\pi\int_0^\infty I\,dx.
\tag{14}
$$

**只有 $r$ 项留下。** 当 $s>0$，令 $v_1(x)=(1+x)v(x)$，则
$$
 \sqrt{-Dx}\,I=C_0v(x)+\frac{K_rv(x)}{x-r}
 +\frac{K_s}{1+s}\frac{v_1(x)-v_1(s)}{x-s}.
$$
由 (6)，$|v_1'(x)|\le c/(1+x)^2$，故差商绝对值至多为 $c/((1+x)(1+s))$。两端分别有 $s$ 的一阶零点和一阶极点，由 (12) 得 $K_s/(1+s)^2=O(|D|)$。当 $s<0$，末项换为 $K_s v(x)/(x-s)$，此时 $Q(s,u)=-sD/4$，故 $K_s=O(|D|)$。结合 (13)，首末两项对 $\mathcal I$ 的贡献均为 $O(\sqrt{|D|})$。

在 $b$ 处，$r(b)<0$，中间项的贡献也趋于零。在 $a$ 处，令 $\lambda=-r$，换元 $x=\lambda t$，中间项给出
$$
 \frac{K_r}{\pi\sqrt{-D\lambda}}\int_0^\infty
 \frac{dt}{(1+t)\sqrt{tQ(\lambda t,u)}} .
$$
由 $Q\ge1-b$ 和支配收敛，积分趋于 $\pi/\sqrt{1-a}$。又由 (12)、(13) 和 $D<0$，有 $K_r/\sqrt{-D\lambda}\to-W\sqrt{1-a}$。因此 $\mathcal I(a^+)=-W$，$\mathcal I(b^-)=0$。代入 (14) 即证全部五式。

**例 (3) 的常数。** 令 $t=\sqrt3$，则 $a=3t-5$，$b=1-t/3$，$r=(u-1)(u-a)/a$，$s=-t/2$。这里的分式约去公因子后仅为
$$
\begin{aligned}
 \frac{K_r}{D}&=(192+111t)(u-1)(u+4-8t/3),\\
 \frac{K_s}{D}&=\frac94(1-2t),\qquad
 \frac{C_0}D=42+\frac{41t}2 .
\end{aligned}
$$
因此 $(K_r/D)(a)=63+39t>0$。令 $u\to a^+$，由 (12) 得
$$
 W^2=(63+39t)^2\frac{(b-a)a}{(1-a)^2}=576+344\sqrt3 .
$$

## 从配平方反推参数和权重

**选取端点。** 给定 $0<a<b<1$，由端点定义反解得
$$
m=\frac{2(a+b)}{b-a},\qquad M=\frac{32}{b-a}.
$$
对孙智伟原文 (6.9)、(6.12) 的两个端点分别作变换 $v(u)=8(1-u)/(u+8)$，并按从小到大重排，得到
$$
 \left(\frac{88}{529},\frac16\right)\longmapsto
 \left(\frac{40}{49},\frac{49}{60}\right),\qquad
 \left(\frac{48}{169},\frac{25}{88}\right)\longmapsto
 \left(\frac{56}{81},\frac{121}{175}\right).
$$
这给出 (1)、(2) 的 $m,M$。权重和右端常数由新端点处的两条曲线重新算出。

**联立两个配平方条件。** 设 $y=N/E$ 为既约分式。清去 (8) 的分母，要求
$$
NE\big(N^2+(2-u-u^2/4)NE+(1-u)E^2\big)=c\,D(u)P(u)^2
$$
其中 $c$ 为非零常数。将两个一次因子 $u-a,u-b$ 分给左边各因子，余下部分试用低次平方。将曲线表中的式子代入，可见下表各条件都足以使相应曲线配成平方。
$$
\begin{array}{c|c|c|c}
r&\text{条件}&s&\text{条件}\\\hline
 R_1& b=\dfrac{(7a+2)^2}{(a+8)(4a+5)}
 & -\dfrac4{4+a+b}&(a+b)^2=(4+a+b)ab\\
 R_2& b=\dfrac{(a+2)^2}{3(4-a)}
 &S_1&a=\dfrac{8b(2-b)}{(4-b)^2}
\end{array}
$$
按 (3)、(4)、(5) 的组合取左右各一个条件，消元所得多项式分别含有二次因子
$$
 a^2+10a-2,\qquad 3b^2-24b+16,\qquad 15b^2-40b+16.
$$
例如第一式给出 $a=3\sqrt3-5$，由 $R_2$ 的条件求得 $b=1-\sqrt3/3$，进而 $m=2+2\sqrt3$，$M=72+40\sqrt3$。

**恢复权重。** 由 (8) 和 $p_y=DK_y\Psi_y$ 得
$$
 D^3yQ(y,u)\Psi_y^2=\delta_y p_y^2 .
$$
将左边写成常数乘首一二次式 $P_y$ 的平方，令 $p_y=\lambda_yP_y$。(10) 在 $u=a,b$ 处化为
$$
\begin{pmatrix} P_r(a)&P_s(a)\\ P_r(b)&P_s(b)\end{pmatrix}
\binom{\lambda_r}{\lambda_s}
=\frac A2\binom{a(a-b)}{b(b-a)}.
$$
五例的行列式均非零。选定 $A$ 后，解出 $\lambda_r,\lambda_s$，再比较二次项得 $B=\lambda_r+\lambda_s$。这已保证 (10)，因为两边之差至多一次且有两个零点。最后用 (12) 和左端符号求 $W$。

**复核。** 运行 `python franel_five_verify.py`，仅需 SymPy。程序在有理数域或二次域中验证配平方、权重、微分恒等式及端点条件。判断有理函数在闭区间上的符号时，代入 $u=(a+bt)/(1+t)$，清分母后检查各多项式的非零系数同号，且首尾系数非零。
