# 孙智伟猜想 9.1 的配平方证明

[孙智伟《New series for powers of π and related congruences》第 9 节](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=62)研究了两个整数序列的乘积。记
$$
 w_n=\sum_{j=0}^{\lfloor n/3\rfloor}(-1)^j3^{n-3j}
       \binom n{3j}\binom{3j}j\binom{2j}j,
 \qquad T_n(m,c)=[X^n](X^2+mX+c)^n .
$$

**定理。** 下表每一行都给出一条恒等式
$$
 \boxed{\displaystyle
 S=\sum_{n=0}^{\infty}(An+B)\frac{w_n T_n(m,c)}{M^n}=\frac{W}{\pi}.}
$$

$$
\begin{array}{c|r|r|r|r}
 & (m,c)&M&An+B&W\\\hline
 (9.1)&(14,-1)&100&13n+3&30\sqrt2\\
 (9.2)&(18,1)&108&14n+5&27\sqrt3\\
 (9.3)&(44,-2)&486&19n+2&81\sqrt3/4\\
 (9.4)&(52,1)&-675&91n+32&45\sqrt3/2\\
 (9.5)&(110,1)&756&182n+37&315\sqrt3\\ \hline
 \mathrm R&(10,-2)&54&2n+1&9\sqrt3/2
\end{array}
$$

前五行是[原文第 1336 页的猜想 9.1](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=64)。第六行回答了[第 1338 页注 9.1](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=66)中的问题。该级数按通常的部分和收敛，且
$$
 \boxed{\displaystyle
 \sum_{n=0}^\infty (2n+1)\frac{w_nT_n(10,-2)}{54^n}
 =\frac{9\sqrt3}{2\pi}.}
$$

原文还引用了 [Wan 与 Zudilin 的一条公式，见其论文第 5.3 节](https://archive.mpim-bonn.mpg.de/id/eprint/973/1/preprint_2011_37.pdf#page=18)。令 $v=\sqrt{21}$，以 $P_n$ 表示 Legendre 多项式，则
$$
 \sum_{n=0}^\infty(14n+7-v)w_n P_n\left(\frac v5\right)
 \left(\frac{7v-27}{90}\right)^n
 =\frac{5\sqrt{7(7v+27)}}{4\sqrt2\,\pi}.
 \tag{WZ}
$$
由于 $T_n(v,-1)=5^n P_n(v/5)$，这就是表中再加一行
$$
 (m,c,M,A,B,W)=
 \left(v,-1,\frac{450}{7v-27},14,7-v,\frac{5\sqrt{7(7v+27)}}{4\sqrt2}\right).
$$
这里的 WZ 指两位作者的姓氏首字母。下文给出七式共同的配平方证明。

**思路。** 先把 $w_n$ 的生成函数写成椭圆积分，再让 $T_n$ 对它作角平均。用两条有理曲线把加权后的积分写成一个导数。每当极点穿过积分圆，原函数就跳跃一个留数。配平方使这个留数与交点的位置无关。最后只要数交点并证明级数为正，就能确定常数。以 (9.1) 为例，两个交点各贡献 $3$，角平均的换元因子是 $5\sqrt2$，于是得到 $30\sqrt2/\pi$。

## 1. 常数项、收敛与角平均

令 $X,Y$ 独立地在单位圆上均匀取值，记
$$
 \sigma=-X-Y-(XY)^{-1},\qquad P=3+\sigma,\qquad
 z=\frac{m+2\sqrt c\cos\phi}{M}.
$$
当 $c<0$ 时取 $\sqrt c=i\sqrt{-c}$。用 $\langle\cdot\rangle$ 表示对所涉及的角作归一化平均，$\phi$ 在 $[0,\pi]$ 上取值。由常数项展开，
$$
 w_n=\langle P^n\rangle,\qquad
 \frac{T_n(m,c)}{M^n}=\langle z^n\rangle .
$$
第一式中，$X,Y,(XY)^{-1}$ 必须各选 $j$ 次。第二式来自 $(m+\sqrt c\,e^{i\phi}+\sqrt c\,e^{-i\phi})^n$ 的常数项。

由 $|1+X+XY|^2=3-2\operatorname{Re}\sigma$，有 $\operatorname{Re}\sigma\le3/2$。把 $X,Y$ 同乘三次单位根，得到另两个半平面。因此 $-\sigma$ 落在以 $3,3\omega,3\omega^2$ 为顶点的三角形中，其中 $\omega=e^{2\pi i/3}$。特别地，
$$
 -3\le\operatorname{Re}\sigma\le3/2,\qquad |P|\le\sqrt{27}.
$$
按表中次序再接上 (WZ)，$27\max_\phi |z|^2$ 依次为
$$
 \frac{27}{50},\quad\frac{25}{27},\quad\frac29,\quad
 \frac{108}{625},\quad\frac{16}{27},\quad 1,\quad
 \frac{293-63v}{50}.
$$
除 R 外均绝对收敛。置 $G(z)=\langle(1-zP)^{-1}\rangle_{X,Y}$，便有
$$
 S=\left\langle BG(z)+AzG'(z)\right\rangle_\phi . \tag{1}
$$

**边界行 R。** 此时 $\operatorname{Re}(1/z-3)\ge2$，故 $|1-zP|$ 一致远离零。又
$$
 27|z|^2=1-\frac2{27}\sin^2\phi,\qquad
 \left\langle|\sqrt{27}\,z|^N\right\rangle_\phi=O(N^{-1/2}).
$$
$|P|$ 只在 $X=Y=\omega$ 或 $X=Y=\omega^2$ 时达到最大值。在第一点附近写 $X=\omega e^{i\alpha},Y=\omega e^{i\beta}$，则
$$
 27-|P|^2=9(\alpha^2+\alpha\beta+\beta^2)
             +O((|\alpha|+|\beta|)^3).
$$
另一点由共轭得到。与高斯积分比较，
$\langle |P/\sqrt{27}|^N\rangle_{X,Y}=O(N^{-1})$。有限几何和给出
$$
 \frac{1+y}{(1-y)^2}-\sum_{n=0}^{N-1}(2n+1)y^n
 =y^N\left(\frac{2N+1}{1-y}+\frac{2y}{(1-y)^2}\right).
$$
取 $y=zP$，右边的平均绝对值是 $O(N^{-1/2})$。这就从普通部分和证明了 R 也满足 (1)。

## 2. 把两次平均化为一个椭圆周期的积分

令
$$
 t=\frac1z-3,\quad F(t)=\left\langle\frac1{t-\sigma}\right\rangle_{X,Y},
 \qquad L=\frac M{\sqrt{m^2-4c}},
$$
$$
 t_\pm=\frac M{m\pm2\sqrt c}-3,\qquad
 D(t)=(t-t_-)(t-t_+)
 =(t+3)^2-\frac{2mM}{m^2-4c}(t+3)+L^2 .
$$
记 $[a,b]$ 为连接 $t_\pm$ 的线段，实线段从左向右，竖直线段从下向上。令 $\xi=\tfrac{a+b}2+\tfrac{b-a}2\cos\phi$。对固定的 $\sigma$ 有
$$
 \left\langle\frac{t+3}{t-\sigma}\right\rangle_\phi
 =L\left\langle\frac1{\xi-\sigma}\right\rangle_\phi .
 \tag{2}
$$
事实上，左边是 $1/(1-(\sigma+3)z)$ 的平均。用半角正切代换得到
$\langle(h+k\cos\phi)^{-1}\rangle^2=1/(h^2-k^2)$，故两边的平方都是 $L^2/D(\sigma)$。在 $\sigma=-3$ 处，两边均为 $1$，这也解释了 (9.4) 中 $L$ 要取负值。由各行参数，(9.4) 的 $t,\xi$ 均满足实部小于 $-3$，其余六行均满足实部大于 $3/2$。因此在带形区域 $-3\le\operatorname{Re}\sigma\le3/2$ 上可连续确定符号。

由 $G(z)=(t+3)F(t)$，对 (2) 及其关于 $\sigma$ 的导数取平均，即可把 (1) 中的变量 $t$ 换成 $\xi$。具体地，
$$
 \frac{BG(z)+AzG'(z)}{t+3}
 =(B-A)F(t)-A(t+3)F'(t)
 =\left\langle\frac B{t-\sigma}+
 \frac{A(\sigma+3)}{(t-\sigma)^2}\right\rangle_{X,Y}.
$$
因而，记 $H=-A(t+3)$，并令 $\epsilon=-1,\tau=1$ 用于实线段，$\epsilon=1,\tau=i$ 用于竖直线段，则
$$
 \boxed{\displaystyle
 \frac{\tau\pi S}{L}
 =\int_a^b\frac{(B-A)F(t)+H F'(t)}{\sqrt{\epsilon D(t)}}\,dt .}
 \tag{3}
$$
根号在线段内部取正值。竖直情形的 $\tau=i$ 来自 $dt=i\,d\operatorname{Im}t$。

**椭圆周期。** 先取 $Y$ 的常数项，再令 $x=1/X$，得到
$$
 F(t)=\frac1{2\pi i}\oint_{|x|=1}\frac{dx}{Y_0},\qquad
 Y_0^2=Q_0(x,t)=(tx+1)^2-4x^3 .
 \tag{4}
$$
这里用到了 $\operatorname{CT}_Y(h+Y+x/Y)^{-1}=(h^2-4x)^{-1/2}$。平方根由大 $|t|$ 时 $Y_0\sim tx$ 确定，分别在上述两个半平面延拓。

**换元从何而来。** 曲线 $Y_0^2=Q_0(x,t)$ 在 $(0,\pm1)$ 处的切线 $Y_0=\pm(tx+1)$ 都有三重接触。将曲线上一点 $(x,Y_0)$ 分别与这两点连线，记两条割线的第三个交点的横坐标为 $x_\pm$。由三次方程的根与系数关系，
$$
 x+x_\pm=\frac14\left(t^2-\frac{(Y_0\mp1)^2}{x^2}\right).
$$
取三个横坐标的和，便得到只含 $x,t$ 的换元
$$
 u=x+x_++x_-=\psi(x,t)=x-\frac t x-\frac1{x^2}.
$$
令 $Q(u,t)=-4u^3+t^2u^2-18tu+4t^3-27$。直接展开有
$$
 \boxed{Q(\psi(x,t),t)=\psi_x(x,t)^2 Q_0(x,t).} \tag{5}
$$
因此在固定 $t$ 的积分中，$du/\sqrt Q=dx/Y_0$，其中 $\sqrt Q=\psi_x Y_0$。在 $|x|=1$ 上，$Q_0=0$ 会给出 $t=-1/x\pm2\sqrt x$，而 $\psi_x=0$ 会给出 $t=-x^2-2/x$。两种表达式都可写成 $\sigma$ 的形式，与线段所在的半平面矛盾。故这两个因子在积分圆上始终不为零。

## 3. 两条曲线给出一个原函数

先看 (9.1)。置 $w=t-4$，则 $D=w^2+1$。取
$$
 r=4w-\frac14,\qquad s=r+\frac{D}{4}(w^2+6w+18).
$$
代回三次式，得到一正一负的两个平方
$$
 \begin{aligned}
 Q(r,t)&=\frac{D}{16}(16t-127)^2,\\
 Q(s,t)&=-\frac{D}{16}(t^2-3t+9)^2(t^3-8t^2+24t-29)^2 .
 \end{aligned}\tag{6}
$$
这正是需要的形式。如果在积分中引入 $1/(u-s)$，它的留数含有 $1/\sqrt{D Q(s,t)}$。由 (6)，乘上适当的有理函数就可以把留数化为常数。剩下的问题是让求导后的系数恰好给出原来的权重。

### 一条曲线的计算规则

下标表示偏导数，撇号表示关于 $t$ 的全导数。对有理函数 $y=y(t)$，记 $q=Q(y,t)$，定义
$$
 \begin{aligned}
 3q\alpha&=2(t^3+27)y'-t^2y-45t-12y^2,\\
 3q\gamma&=2(2t^2y'-ty-6yy'-9),\\
 q\eta&=t^2yy'+2t^2-3ty'-4y^2y'-6y,\\
 \Psi_y&=\alpha'+\frac{q'}{2q}\alpha-\frac{\gamma}{2}.
 \end{aligned}\tag{7}
$$
给定非零多项式 $p_y$，只需检验以下一元有理恒等式，其中 $C_y$ 是非零实常数。
$$
 \boxed{p_y^2=C_y D^3 q\,\Psi_y^2.} \tag{8}
$$
于是 $K_y=p_y/(D\Psi_y)$ 满足 $K_y^2=C_y Dq$。取
$$
 U_y=K_y\left(\alpha+\frac1{u-y}\right),\qquad
 V_y=K_y\left(\gamma u+\eta+\frac{y'}{u-y}\right),\qquad
 Z=\sqrt{\epsilon D}\sqrt Q .
$$
便有
$$
 \partial_t\frac{U_y}{Z}+\partial_u\frac{V_y}{Z}=\frac{p_y}{DZ}.
 \tag{9}
$$

为看出 (7) 的来源，将 (9) 左边乘 $Z$，先消去 $Q=0$ 处的极点。这要求
$$
 \big(\alpha(u-y)+1\big)Q_t+
 \big((\gamma u+\eta)(u-y)+y'\big)Q_u\equiv0\pmod{Q}.
$$
令关于 $u$ 的余式三个系数为零，解出 (7) 中的 $\alpha,\gamma,\eta$。在 $u=y$ 处，二阶极点自动抵消，一阶极点由 $2K_y'/K_y=D'/D+q'/q$ 消去。因此只需取 $u\to\infty$ 的值，得到
$$
 (K_y\alpha)'-\frac{D'}{2D}K_y\alpha-\frac12K_y\gamma
 =K_y\Psi_y=\frac{p_y}{D}.
$$
这就证明了 (9)。

### 两条曲线的组合

在 $u=\psi(x,t)$ 处取值，定义
$$
 J_y(t)=\frac1{2\pi i}\oint_{|x|=1}
 \frac{U_y(\psi(x,t),t)}{\sqrt{\epsilon D}\,Y_0}\,dx .
$$
由 (5)、(9)，在积分圆上没有极点时，
$$
 J_y'(t)=\frac{p_y(t)}{D(t)}\,\frac{F(t)}{\sqrt{\epsilon D(t)}}.
 \tag{10}
$$
确切地说，置 $Z_0=\sqrt{\epsilon D}\,Y_0$，链式法则把 (9) 变为
$$
 \partial_t\frac{U_y(\psi,t)}{Z_0}
 +\partial_x\frac{V_y(\psi,t)-\psi_t U_y(\psi,t)}{\psi_x Z_0}
 =\frac{p_y}{D Z_0}.
$$
沿闭路积分，第二项为零。

取两条曲线 $r,s$，要求
$$
 \boxed{\displaystyle p_r+p_s=BD-\frac{A}{2}(t+3)D',\qquad C_r>0>C_s.}
 \tag{11}
$$
由 $H=-A(t+3)$ 和 (10)，函数
$$
 J(t)=\frac{H F(t)}{\sqrt{\epsilon D}}+J_r(t)+J_s(t)
$$
满足
$$
 J'(t)=\frac{(B-A)F(t)+H F'(t)}{\sqrt{\epsilon D}} .
 \tag{12}
$$
这就是 (3) 的被积函数。

回到 (9.1)，先用 (6) 取 $K_r^0=D(16t-127)/4$ 和
$K_s^0=D(t^2-3t+9)(t^3-8t^2+24t-29)/4$。由 (7)，
$$
 DK_r^0\Psi_r=\frac43(t+1)(2t-9),\qquad
 DK_s^0\Psi_s=\frac43(t^2+8t-45).
$$
让这两个二次式的线性组合等于 $BD-A(t+3)(t-4)$。比较三个系数，两个乘数之比为 $3:4$，同时 $A:B=13:3$。将 $A,B$ 取成互素正整数，两个乘数便是 $-9/4,-3$。相应地，$C_r=81/16,\ C_s=-9$，且
$$
 p_r+p_s=-3(t+1)(2t-9)-4(t^2+8t-45)
 =3D-\frac{13}{2}(t+3)D'.
$$

### 端点与留数

**两个端点的极限均为零。** 在端点处，若 $y$ 有限，则由 $K_y^2=C_yD Q(y,t)$ 知 $Q(y,t)=0$，否则右边只有一阶零点。由 (5)，这样的 $y$ 取不到积分圆上的 $\psi$ 值。若 $y$ 趋于无穷，同样没有碰撞。所以 $\sqrt{\epsilon D}\,J$ 在端点附近亚纯。另一方面，(12) 的右端只有可积的根式奇性，故 $J$ 有有限极限。因 $D$ 在端点处有单零点，$J$ 的局部展开只含指数为 $j-1/2$（$j\in\mathbb Z$）的项，有限极限只能是零。在线段内部，若积分圆上没有移动极点，则系数产生的孤立奇点由 (12) 的全纯性知其可去。

**穿圆一次的贡献。** 当 $\psi(x,t)=y(t)$ 的一个根穿过 $|x|=1$ 时，由 (5) 知 $q\ne0$，所以 $K_y\ne0$。又有 $\psi_x\ne0$，故这是一个单极点。在交点附近把积分圆略微改道，使极点始终在新圆外。改道后的积分连续，极点进入原圆时两积分之差为一个留数，反向穿越时跳跃变号。这个留数的平方为
$$
 \left(\frac{K_y}{\sqrt{\epsilon D}\,Y_0\psi_x}\right)^2
 =\frac{K_y^2}{\epsilon D Q(y,t)}
 =\frac{C_y}{\epsilon}.
 \tag{13}
$$
在实线段上，(3) 取实部，$r$ 的留数为纯虚数。在竖直线段上，(3) 取虚部，$r$ 的留数为实数。因此两种情形都只要数 $s$ 的穿越。也可以在每一点附近为 $J_r$ 另选一个接近单位圆的同心圆来避开极点。这些局部选择之间只差 $r$ 的留数之和，不影响所取的分量。

若 $s$ 恰好横穿 $k$ 次，分段积分 (12) 并用两个端点的极限，得到
$$
 \frac{\pi S}{L}\in
 \sqrt{-C_s}\,\{2j-k: j=0,\ldots,k\}. \tag{14}
$$
本题恰好只有 $k=1,2$ 两种情形。只要 $S>0$，就有
$$
 \boxed{\displaystyle S=\frac{|L|\,k\sqrt{-C_s}}{\pi}.} \tag{15}
$$

## 4. 七组配平方数据

前六行用平移变量 $w=t-d$ 缩短式子。表中 $w$ 只在写多项式时使用，求导仍对 $t$ 进行。

$$
\begin{array}{c|r|c|c}
 &d&D&r\\\hline
 (9.1)&4&w^2+1&4w-1/4\\
 (9.2)&3&(4w-3)(5w+3)/20&
 -\dfrac{(2w-3)(32w^2+54w+225)}{21(5w+3)}\\[3pt]
 (9.3)&8&w^2+1/2&8w-1/8\\
 (9.4)&-16&w^2-1/4&-16w+1/16\\
 (9.5)&4&w(4w+1)/4&(4w^2-1)/w\\
 \mathrm R&2&w^2+2&2w-1/2
\end{array}
$$

$$
\begin{array}{c|l}
 &s\\\hline
 (9.1)&r+D(w^2+6w+18)/4\\[2pt]
 (9.2)&\dfrac{(2w+3)(32w^2+150w-9)}{27(5w+3)}\\[5pt]
 (9.3)&r+\dfrac{D(w^4-14w^3+47w^2+424w+694)}{4(w-1)^2(w+2)^2}\\[6pt]
 (9.4)&\dfrac{w^3-18w^2+75w-49}{2w+1}\\[5pt]
 (9.5)&r+\dfrac{16(4w+1)(w^4-3w^3+4w^2+7w+7)}{7w(5w+3)^2}\\[6pt]
 \mathrm R&r+D/2
\end{array}
$$

下表给出 $p_r$ 和两个留数平方的参数。另一多项式直接用 (11) 作差得到。末列的穿越数将在下一节证明。

$$
\begin{array}{c|l|r|r|c}
 & p_r & C_r & -C_s & k\\\hline
 (9.1)&-3(w+5)(2w-1)&81/16&9&2\\
 (9.2)&-63(10w^2+48w+9)/80&35/3&15&2\\
 (9.3)&-8w^2-65w+10&9/4&81/32&2\\
 (9.4)&-32w^2+511w-20&9&9&1\\
 (9.5)&-13(130w^2+680w+91)/16&1521&1575&2\\
 \mathrm R&-(w-1)(w+5)&9/16&9/16&2
\end{array}
$$

**Wan–Zudilin 公式。** 令
$$
 \kappa=\frac{7v-27}{18},\qquad
 w=\frac{\kappa(t+3)-v}{2},\qquad D=\frac{4(1+w^2)}{\kappa^2},
$$
$$
 \begin{aligned}
 h&=(33+5v)w^2+72w-4(3+v),\\
 j&=(87+25v)w^2+54(3+v)w+60+52v .
 \end{aligned}
$$
可取
$$
 \begin{aligned}
 r&=\frac{3-v}{18}t^2+\frac{3+v}{6}(t-3),\\
 s&=r+\frac{16(1+w^2)(t^2-3t+9)j}{3h^2},\\
 p_r&=-\frac{7(v+3)}{24}
 \left(t^2-\frac{591+81v}{50}t+\frac{27v-153}{25}\right),\\
 C_r&=\frac{49(7v-27)}{3456},\qquad
 -C_s=\frac{175(7v-27)}{3456},\qquad k=2 .
 \end{aligned}
$$

**如何找到这些曲线。** 当 $D=(t-d)^2+4/d$ 时，取 $x=-1/d$，有 $Q_0(-1/d,t)=D/d^2$。由 (5)，常值 $x=-1/d$ 在新坐标中给出直线 $r=\psi(-1/d,t)=d(t-d)-1/d$，且
$$
 Q\left(d(t-d)-\frac1d,t\right)
 =D\left(dt-2d^2+\frac1d\right)^2 .
$$
这给出了 (9.1)、(9.3)、(9.4) 和 R 的第一条曲线。为寻找第二条曲线，可以先试 $s=r+D\,N/H_0$，让它与 $r$ 在两个端点相遇，再要求 $Q(s,t)/D$ 为常数乘平方。在 (9.1) 里，取 $H_0=1$，用二次多项式作 $N$ 就够了。也可允许 $s$ 在一个端点有单极点，如 (9.4)。

更一般地，取 $x=z^2$，令 $tx+1=2z^3$ 使 $Q_0=0$。再用 (5) 即得 $Q=0$ 的参数化
$$
 t=2z-z^{-2},\qquad u=z^2-2z^{-1}.
$$
设 $y=N(t)/H_0(t)$，$\deg H_0\le l,\ \deg N\le l+2$。考察交点多项式
$$
 z^{2l+4}\bigl(N(t)-(z^2-2z^{-1})H_0(t)\bigr),\qquad t=2z-z^{-2}.
$$
它对 $N,H_0$ 的系数是线性的。从 $z^4D(2z-z^{-2})$ 选出对应端点的因子，把交点多项式的剩余部分设为常数乘平方，比较系数求出 $y$。例如 (WZ) 的 $s$ 可取 $l=4$，端点因子为 $1+2z+(17+3v)z^2/2$，剩余部分是常数乘八次多项式的平方。两条曲线确定后，取 $D^3q\Psi_y^2$ 的多项式平方根（略去常数因子），比较 (11) 的三个系数，就能求出一次权重及两条曲线各自的乘数。

**核验 (8) 的简式。** 为避免有理函数反复通分，写 $y=N/H_0$，置
$$
 \begin{aligned}
 w_0&=N'H_0-NH_0',\qquad R_0=H_0^3 Q(N/H_0,t),\\
 a_0&=2(t^3+27)w_0-t^2NH_0-45tH_0^2-12N^2,\\
 g_0&=2(2t^2w_0H_0-tNH_0^2-6w_0N-9H_0^3),\\
 J_0&=(2H_0a_0'-H_0'a_0-g_0)R_0-H_0a_0R_0'.
 \end{aligned}
$$
代入 (7) 得 $\Psi_y=J_0/(6R_0^2)$。这样表中每条曲线都只需核对一个多项式等式
$$
 \boxed{36p_y^2(H_0 R_0)^3=C_yD^3 J_0^2.} \tag{16}
$$

## 5. 数出穿过单位圆的极点

极点方程 $\psi(x,t)=s(t)$ 等价于
$$
 x^3-s(t)x^2-tx-1=0. \tag{17}
$$
写 $s=N/H_0$，取约分后的分子分母。对实系数多项式 $f$，记
$$
 \mathcal B_{a,b}f(z)=(1+z)^{\deg f}
 f\left(\frac{a+bz}{1+z}\right).
$$
它的正根恰好对应 $f$ 在 $(a,b)$ 中的根。以下符号均按**从常数项到最高次项**的顺序列出。由笛卡尔符号法则，忽略零系数后，无变号就没有正根，一次变号就恰有一个正单根。

### 实线段

令 $x=e^{2i\theta}$。将 (17) 除以 $e^{3i\theta}$，得到
$$
 2i\sin3\theta=s(t)e^{i\theta}+te^{-i\theta}. \tag{18}
$$
对实 $t$，实部给出 $(s+t)\cos\theta=0$。若 $s=-t$，则 (17) 分解为
$(x-1)(x^2+(t+1)x+1)=0$。三个实区间均有 $|t+1|>2$，所以此时只有 $x=1$ 在圆上。另一种情况为 $x=-1$，对应 $s=t-2$。

对 $N+tH_0$ 和 $N-(t-2)H_0$ 施行 $\mathcal B_{a,b}$，得到下表。分母的符号按第 4 节的写法选取。

| 编号 | $(a,b)$ | $x=1$ | $x=-1$ |
|---|---|---|---|
| (9.2) | $(12/5,15/4)$ | $-\,0\,{+}{+}$ | $---{+}$ |
| (9.4) | $(-33/2,-31/2)$ | $----$ | $---{+}$ |
| (9.5) | $(15/4,4)$ | $----{+}{+}$ | $-{+}{+}{+}{+}{+}$ |

例如 (9.2) 的 $N+tH_0$ 为 $(t+3)(64t^2-237t+171)$。三行依次有 $2,1,2$ 个单根。因 $\psi_x\ne0$，每个根对应的实极点都以非零速度穿过 $1$ 或 $-1$。

### 竖直线段

写 $t=d+i\lambda$，$-\ell<\lambda<\ell$。对 (9.1)、(9.3)、R、(WZ)，$(d,\ell)$ 依次为
$$
 (4,1),\quad (8,1/\sqrt2),\quad(2,\sqrt2),\quad
 (v/\kappa-3,2/\kappa).
$$
令
$$
 U=\operatorname{Re}(N\overline{H_0})+d|H_0|^2,\qquad
 V=\operatorname{Im}(N\overline{H_0})-\lambda |H_0|^2,\qquad
 E=|N|^2-|tH_0|^2.
$$
此处 $N,H_0$ 均在 $t=d+i\lambda$ 处取值，且线段上 $H_0\ne0$。由 (18) 的实部，
$U\cos\theta=V\sin\theta$。取
$(\cos\theta,\sin\theta)=(V,U)/\sqrt{U^2+V^2}$，整体反号给出同一 $x$。代入虚部，用
$(\operatorname{Re}s-d)U+(\operatorname{Im}s+\lambda)V=E$，得到
$$
 R(z)=2(3V^2-U^2)U-E(U^2+V^2)=0,\qquad z=\lambda^2/\ell^2. \tag{19}
$$
$U,E$ 关于 $\lambda$ 为偶式，$V$ 为奇式，所以 $R$ 是实多项式。对 (19) 展开，$\mathcal B_{0,1}R$ 的系数符号如下。记 $(-)^a(+)^b$ 为先有 $a$ 个负号，再有 $b$ 个正号。

$$
 \begin{array}{c|r|c}
 &\deg R&\text{系数符号}\\\hline
 (9.1)&8&(-)^5(+)^4\\
 (9.3)&16&(-)^{12}(+)^5\\
 \mathrm R&4&(-)^2(+)^3\\
 \mathrm{WZ}&16&(-)^{14}(+)^3
 \end{array}
$$

以 R 行为例，取 $N=t^2-3,H_0=2$。略去正的常数因子后，(19) 是
$$
 -16z^4-232z^2+400z-125,
$$
变换后为 $-125-100z+218z^2+236z^3+27z^4$。其余三行也只需一元多项式运算。

每行 $R(0)R(1)\ne0$，在 $(0,1)$ 恰有一个单根。此时 $U,V$ 不会同时为零，否则 (19) 至少有二重零点。因而每个 $\lambda=\pm\ell\sqrt z$ 都唯一确定圆上一点。实部方程对 $\theta$ 的导数非零，解出 $\theta$ 后虚部方程有单根，故这两次相交均为横穿。四行的 $k$ 全是 $2$。

## 6. 确定符号

最后证明 $S>0$。这一步可以直接在角平均 (1) 内完成。令 $d\nu(y)$ 为 $(0,1)$ 上与 $y^{-1/3}(1-y)^{-2/3}\,dy$ 成比例的概率测度。其 $j$ 次矩为 $(2/3)_j/j!$，其中 $(a)_j=\prod_{k=0}^{j-1}(a+k)$。由二项展开及
$27^j(1/3)_j(2/3)_j/(j!)^2=(3j)!/(j!)^3$，先在原点附近得到
$$
 G(z)=\int_0^1 C^{-1/3}\,d\nu(y),\qquad
 C=(1-3z)^3+27yz^3 .
$$
在本题的各条 $z$ 线段及其到原点的径向线段上均有 $\operatorname{Re}C>0$，如下文的幅角界所示。用从 $z=0$ 延拓的分支求导，
$$
 BG(z)+AzG'(z)=\int_0^1\frac{N_y}{C^{4/3}}\,d\nu(y),\qquad
 N_y=(1-3z)^2\bigl(B+3(A-B)z\bigr)-27(A-B)yz^3 .
 \tag{20}
$$

**实数 $z$。** 这里 $C>0$。在 (9.4) 中 $-2/25\le z<0$，故 $N_y\ge N_0>0$。在 (9.2)、(9.5) 中 $z>0$，故 $N_y\ge N_1$，其中
$$
 N_1=B+3(A-3B)z+9(3B-2A)z^2.
$$
这是凹二次式。两行在各自区间的两个端点取值分别为
$(161/81,35/81)$ 和 $(1027/49,1505/81)$，均为正。

**非实数 $z$。** 由共轭性只看上半段。记 $\theta=\arg z$，$\alpha=-\arg(1-3z)$。由参数表，
$$
 0\le\theta\le\arctan(2/\sqrt{21})<\pi/6,\qquad
 0\le\alpha\le\arctan(\sqrt2/4)<\pi/8.
$$
因此 $C$ 的两项都在右半平面（第二项可为零）。令 $C_1=1-9z+27z^2$ 为 $y=1$ 的值。又有 $-2\alpha\le\arg N_0\le\theta-2\alpha$，故 $\operatorname{Re}N_0>0$。由于二次项系数为负，
$\operatorname{Re}N_1(z)\ge N_1(\operatorname{Re}z)$，后者在 (9.1)、(9.3)、R、(WZ) 中依次为
$$
 \frac{4203}{2500},\quad \frac{20800}{6561},\quad
 \frac{11}{81},\quad \frac{467v-287}{625}.
$$

所以 $N_y$ 也始终在右半平面。随着 $y$ 从 $0$ 到 $1$，$C$ 加上幅角为 $3\theta$ 的向量，$N_y$ 减去同方向的向量，故 $\arg C$ 单调不减，$\arg N_y$ 单调不增。于是
$$
 \arg N_y-\frac43\arg C
 \le\arg N_0+4\alpha\le\theta+2\alpha<\pi/2.
$$
除 R 行外，$\operatorname{Re}z<1/6$，故
$\operatorname{Im}C_1=9(6\operatorname{Re}z-1)\operatorname{Im}z\le0$，
随即得到下界 $-\pi/2<\arg N_y-\frac43\arg C$。

对 R 行，写 $z=5/27+ib$，$0\le b\le\sqrt2/27$。此时
$$
 C_1=7/27-27b^2+ib,\qquad N_1=11/81+9b^2-\frac{19}3 ib.
$$
所以
$$
 \frac43\arg C-\arg N_y
 \le\frac43\arctan\frac{\sqrt2}{5}
        +\arctan\frac{19\sqrt2}{13}<\frac\pi2 .
$$
最后一个不等式可由 $x-x^3/3<\arctan x<x$ 分别用于 $13/(19\sqrt2)$ 和 $\sqrt2/5$ 得到。

因此 (20) 的被积函数处处有正实部，取平均即得 $S>0$。由 (15)，前六行的 $\pi S$ 依次为
$$
 30\sqrt2,\quad27\sqrt3,\quad\frac{81\sqrt3}{4},\quad
 \frac{45\sqrt3}{2},\quad315\sqrt3,\quad\frac{9\sqrt3}{2}.
$$
最后一行用 $(7v-27)(7v+27)=300$，得
$$
 \pi S=\frac{180}{7v-27}\sqrt{\frac{175(7v-27)}{3456}}
      =\frac{5\sqrt{7(7v+27)}}{4\sqrt2}.
$$
七式得证。

## 附录　多项式核验

下面的代码只使用有理数与 $\mathbb Q(\sqrt{21})$ 上的多项式运算。它核验 (5)、(7) 的余式条件、十四条曲线的 (16)、第 5 节的系数符号和 (15) 的常数平方，最后核对 (WZ) 的交点因子。行号 6 和 7 分别指 R 和 (WZ)。

<details>
<summary>展开 Python 代码（SymPy 1.14）</summary>

```python
import sympy as sp
from sympy.polys.rings import ring

t, x, u, y, b = sp.symbols("t x u y b")
v, kappa = sp.sqrt(21), (7*sp.sqrt(21)-27)/18
K = sp.QQ.algebraic_field(v)
R, T = ring("t", K)
pol = R.from_expr
num = lambda a: K.from_sympy(sp.sympify(a))
def Q(u):
    return -4*u**3 + t**2*u**2 - 18*t*u + 4*t**3 - 27

psi = x-t/x-1/x**2
assert sp.expand(Q(psi)-sp.diff(psi,x)**2*((t*x+1)**2-4*x**3)) == 0
a = 2*(t**3+27)*b-t**2*y-45*t-12*y**2
g = 2*(2*t**2*b-t*y-6*b*y-9)
h = 3*(t**2*y*b+2*t**2-3*t*b-4*b*y**2-6*y)
rem = ((a*(u-y)+3*Q(y))*sp.diff(Q(u),t) +
       ((g*u+h)*(u-y)+3*Q(y)*b)*sp.diff(Q(u),u))
assert sp.rem(rem,Q(u),u) == 0

def data(j):
    # m, c, M, A, B, W^2, d, k
    m,c,M,A,B,W2,d,k = map(sp.sympify, [
        (14,-1,100,13,3,1800,4,2),
        (18,1,108,14,5,2187,3,2),
        (44,-2,486,19,2,sp.Rational(19683,16),8,2),
        (52,1,-675,91,32,sp.Rational(6075,4),-16,1),
        (110,1,756,182,37,315**2*3,4,2),
        (10,-2,54,2,1,sp.Rational(243,4),2,2),
        (v,-1,450/(7*v-27),14,7-v,175*(7*v+27)/32,v/kappa-3,2)
    ][j-1])
    D = (t+3)**2-2*m*M*(t+3)/(m*m-4*c)+M*M/(m*m-4*c)
    w = t-d
    if j in (1,3,4,6):
        r = d*w-1/d
        assert not pol(D-w**2-4/d)
    if j == 1:
        s = r+D*(w**2+6*w+18)/4
        p,Cr,C = -3*(w+5)*(2*w-1),sp.Rational(81,16),9
    if j == 2:
        r = -(2*w-3)*(32*w**2+54*w+225)/(21*(5*w+3))
        s = (2*w+3)*(32*w**2+150*w-9)/(27*(5*w+3))
        p,Cr,C = -63*(10*w**2+48*w+9)/80,sp.Rational(35,3),15
    if j == 3:
        s = r+D*(w**4-14*w**3+47*w**2+424*w+694)/(4*(w-1)**2*(w+2)**2)
        p,Cr,C = -8*w**2-65*w+10,sp.Rational(9,4),sp.Rational(81,32)
    if j == 4:
        s = (w**3-18*w**2+75*w-49)/(2*w+1)
        p,Cr,C = -32*w**2+511*w-20,9,9
    if j == 5:
        r = (4*w**2-1)/w
        s = r+16*(4*w+1)*(w**4-3*w**3+4*w**2+7*w+7)/(7*w*(5*w+3)**2)
        p,Cr,C = -13*(130*w**2+680*w+91)/16,1521,1575
    if j == 6:
        s = r+D/2
        p,Cr,C = -(w-1)*(w+5),sp.Rational(9,16),sp.Rational(9,16)
    if j == 7:
        w = (kappa*(t+3)-v)/2
        assert not pol(D-4*(1+w**2)/kappa**2)
        h = (33+5*v)*w**2+72*w-4*(3+v)
        l = (87+25*v)*w**2+54*(3+v)*w+60+52*v
        r = (3-v)*t**2/18+(3+v)*(t-3)/6
        s = r+16*(1+w**2)*(t**2-3*t+9)*l/(3*h**2)
        p = -7*(v+3)/24*(t**2-(591+81*v)*t/50+(27*v-153)/25)
        Cr,C = 49*(7*v-27)/3456,175*(7*v-27)/3456
    assert not num(M**2*k**2*C/(m*m-4*c)-W2)
    assert K.to_sympy(num(Cr))>0 and K.to_sympy(num(C))>0
    return D,r,s,p,B*D-A*(t+3)*D.diff(t)/2-p,Cr,-C,k,m,c,M,d

# 核验多项式恒等式 (16)。
def check(D,y,p,C):
    N,H = map(pol, y.as_numer_denom())
    w = N.diff(0)*H-N*H.diff(0)
    q = -4*N**3+T**2*N**2*H-18*T*N*H**2+(4*T**3-27)*H**3
    a = 2*(T**3+27)*w-T**2*N*H-45*T*H**2-12*N**2
    g = 2*(2*T**2*w*H-T*N*H**2-6*w*N-9*H**3)
    J = (2*H*a.diff(0)-H.diff(0)*a-g)*q-H*a*q.diff(0)
    assert J and 36*pol(p)**2*(H*q)**3 == pol(D)**3*J**2*num(C)
    return N,H

# 用有理数比较 a^2 与 21*b^2，确定 a+b*sqrt(21) 的符号。
def sign(c):
    z = K.to_sympy(c)
    b = z.coeff(v)
    a = z-b*v
    if a == b == 0:
        return "0"
    return "+" if (a if a*a>21*b*b else b)>0 else "-"

def signs(P,a,b):
    x1,x2 = T*num(b)+num(a),T+1
    f = sum((x1**i*x2**(P.degree()-i)*c for (i,),c in P.terms()),R.zero)
    assert f.degree()==P.degree() and f.get((0,),K.zero)
    return "".join(sign(c) for c in reversed(f.to_dense()))

# 在 t = d + i*lambda 处取值，结果写成 f(z) + i*lambda*g(z)，其中 E = lambda^2。
def split(P,d,E):
    f,g = R.zero,R.zero
    for c in P.to_dense():
        f,g = f*d-g*E+c,g*d+f
    return f,g

for j in range(1,8):
    D,r,s,p,q,Cr,Cs,k,m,c,M,d = data(j)
    check(D,r,p,Cr)
    N,H = check(D,s,q,Cs)
    common = N.gcd(H)
    N,H = N.exquo(common),H.exquo(common)
    if c>0:
        # 实线段的两个可能交点为 x = 1 和 x = -1。
        a,b = sorted([M/(m+2)-3,M/(m-2)-3])
        sig = [signs(f,a,b) for f in [N+T*H,N-(T-2)*H]]
    else:
        # 竖直线段使用 (19)，此处 V 对应正文的 V/lambda。
        E = T*num(-4*c*M**2/(m*m-4*c)**2)
        a,b = split(N,num(d),E)
        f,g = split(H,num(d),E)
        h = f*f+E*g*g
        U,V = a*f+E*b*g+h*num(d),b*f-a*g-h
        W = a*a+E*b*b-(E+num(d**2))*h
        P = 2*(3*E*V**2-U**2)*U-W*(U**2+E*V**2)
        sig = [signs(P,0,1)]
    def changes(z):
        z = z.replace("0","")
        return sum(a!=b for a,b in zip(z,z[1:]))
    assert all(changes(z)<=1 for z in sig)
    assert (1 if c>0 else 2)*sum(map(changes,sig))==k
    print(j,"OK",*sig)

# 此时 N,H 是最后一行 s 的分子、分母。以下以 T 表示参数 z。
def lift(P,l):
    return sum((T**(2*l+4-2*i)*(2*T**3-1)**i*c
                for (i,),c in P.terms()),R.zero)

L0 = 1+2*T+T**2*num((17+3*v)/2)
assert not lift(pol(D),0).rem(L0)
P0 = lift(N,4)-T*(T**3-2)*lift(H,3)
G0 = P0.exquo(L0)
J0 = G0.gcd(G0.diff(0))
assert J0.degree()==8 and G0==J0**2*G0.LC
```

</details>
