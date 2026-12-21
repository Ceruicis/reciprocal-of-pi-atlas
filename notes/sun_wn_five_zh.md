# 由配平方得到的五条含 $w_n$ 的 $1/\pi$ 级数

沿用[孙智伟猜想 9.1 的配平方证明](sun_wn_zh.md)中的记号，
$$
 w_n=\sum_{j=0}^{\lfloor n/3\rfloor}
 (-1)^j3^{n-3j}\binom n{3j}\binom{3j}j\binom{2j}j,
 \qquad T_n(m,c)=[X^n](X^2+mX+c)^n .
$$

前两条的三项式参数、分母底数和权重系数都是整数。

$$
 \boxed{\displaystyle
 \sum_{n=0}^{\infty}(7n+2)\frac{w_nT_n(38,-125)}{270^n}
 =\frac{45\sqrt3}{2\pi}.}
 \tag{1}
$$

$$
 \boxed{\displaystyle
 \sum_{n=0}^{\infty}(26n+5)\frac{w_nT_n(4,-1)}{54^n}
 =\frac{27\sqrt3}{\pi}.}
 \tag{2}
$$

后三条都取 $c=1$。下文各表中的 $v$ 取对应公式所给的值。

当 $v=\sqrt5$ 时，
$$
 \boxed{\displaystyle
 \sum_{n=0}^{\infty}
 \big[(51v-35)n+33v-39\big]
 \frac{w_nT_n(13+5v,1)}{[-10(9+4v)]^n}
 =\frac{45+6v}{2\pi}.}
 \tag{3}
$$

当 $v=\sqrt6$ 时，
$$
 \boxed{\displaystyle
 \sum_{n=0}^{\infty}(12n+6-v)
 \frac{w_nT_n(2v,1)}{[-6(9+4v)]^n}
 =\frac{\sqrt{18+8v}}{\pi}.}
 \tag{4}
$$

当 $v=\sqrt2$ 时，
$$
 \boxed{\displaystyle
 \sum_{n=0}^{\infty}
 \big[14(8-v)n+37-11v\big]
 \frac{w_nT_n(4+2v,1)}{[-54(3+2v)]^n}
 =\frac{27\sqrt3}{\pi}.}
 \tag{5}
$$

五式都绝对收敛。由 $T_n(\lambda m,\lambda^2c)=\lambda^nT_n(m,c)$，可用 $(m/M,c/M^2)$ 辨认等比例改写。这五组参数彼此不同，也都区别于上一篇的七组。

## 配平方怎样给出权重

记左边为 $S$，右边为 $W/\pi$，目标是证明
$$
 S=\sum_{n\ge0}(An+B)\frac{w_nT_n(m,c)}{M^n}
 =\frac W\pi.
$$
三项式系数对应一次角平均。换元后的两个积分端点是二次式 $D$ 的根，其中
$$
 L=\frac M{\sqrt{m^2-4c}},\quad
 \mu=\frac{mM}{m^2-4c}-3,\quad
 D(t)=(t+3)^2-2(\mu+3)(t+3)+L^2=t^2-2\mu t+e .
$$
反过来，找到 $D$ 就确定了级数的两个参数
$$
 \frac mM=\frac{\mu+3}{D(-3)},\qquad
 \frac c{M^2}=\frac{\mu^2-e}{4D(-3)^2}.
 \tag{6}
$$

与 $w_n$ 对应的三次式为
$$
 Q(u,t)=-4u^3+t^2u^2-18tu+4t^3-27 .
$$
要找有理函数 $y=y(t)$，使 $Q(y,t)/D(t)$ 为常数乘有理函数的平方。这样做的好处是可以让积分中的留数保持不变。为了进一步读出权重，记 $q_y=Q(y,t)$，以下撇号表示对 $t$ 求全导数，
$$
 \begin{aligned}
 3q_y\alpha_y&=2(t^3+27)y'-t^2y-45t-12y^2,\\
 3q_y\gamma_y&=2(2t^2y'-ty-6yy'-9),\\
 \Psi_y&=\alpha_y'+\frac{q_y'}{2q_y}\alpha_y-\frac{\gamma_y}{2}.
 \end{aligned}
$$
我们用到的曲线都满足
$$
 \boxed{p_y^2=C_yD^3q_y\Psi_y^2,\qquad \deg p_y\le2.}
 \tag{7}
$$
把 $p_y$ 乘以 $\lambda$ 时，$C_y$ 随之乘以 $\lambda^2$。选取这些倍数，使
$$
 \boxed{\displaystyle
 \sum_y p_y=BD-A(t+3)(t-\mu).}
 \tag{8}
$$
如何选倍数可以直接从 (8) 看出。对 $P=a_2t^2+a_1t+a_0$，定义
$$
 \mathcal L(P)=(\mu+3)(a_0-ea_2)+(e+3\mu)(a_1+2\mu a_2).
$$
将 $P$ 与 (8) 的右边比较系数，消去 $A,B$，恰得 $\mathcal L(P)=0$。反过来，因 $\mu+3\ne0$，一旦此条件成立，权重就是
$$
 A=-\frac{a_1+2\mu a_2}{\mu+3},\qquad B=a_2+A.
$$
因此只有一条曲线时要解 $\mathcal L(p_y)=0$，有两条时只需使它们的 $\mathcal L$ 值抵消。

### 第一条只需一条曲线

在二次多项式中尝试配平方，可以取
$$
 y_h(t)=\frac{t^2+3h(h+1)t+3h^3+9h^2-3}{(h-1)^2(h+2)}.
$$
事实上，
$$
 \begin{aligned}
 Q(y_h,t)&=\frac{(h-2)(t+3)^2\big((h+1)t+(h+1)^3-2\big)^2}
 {(h-1)^6(h+2)^3}\,D(t),\\
 \mu&=-\frac{2h^3-3h^2-6h+4}{h-2},\qquad
 e=-\frac{3(5h^3+6h^2-12h+4)}{h-2}.
 \end{aligned}
$$
由 (7) 取首一的 $p_y=t^2+b_1t+b_0$，此时 $C_y=(h-2)/(4h^2(h-1)^2(h+2))$，且
$$
 b_1=\frac{h^3-6h^2+8}{h(h-2)},\qquad
 b_0=\frac{6(2h^3+3h-2)}{h(h-2)}.
$$
代入上面的线性条件，
$$
 \begin{aligned}
 0&=\mathcal L(p_y)\\
  &=\frac{18(h-1)^5(h+2)(3h+2)}{h(h-2)^2}.
 \end{aligned}
$$
排除使分母为零的值，便得到 $h=-2/3$。此时
$$
 s=\frac{3(3t-1)^2}{100},\qquad
 D=t^2-\frac{41}9t+\frac{89}6,\qquad
 \frac{Q(s,t)}{D}=-\frac9{125000}(t+3)^2(9t-53)^2 .
$$
由 (6) 得 $m/M=19/135,\ c/M^2=-5/2916$。将首一多项式乘以 $-5$ 后，
$$
 p_s=-\frac56(6t^2+17t-93)
 =2D-7(t+3)\left(t-\frac{41}{18}\right),
 \qquad C_s=-\frac{81}{8}.
$$
于是得到 (1) 的参数和权重 $7n+2$。

### 其余四条用两条曲线

第一条曲线 $r$ 取自下表。
$$
\begin{array}{c|c|c}
 &r&D\\ \hline
 \mathrm H&
 \dfrac{d(t-3)-t^2-t+3}{d-4}&
 (t-d+2+2/d)^2+\dfrac{4(d-1)^3}{d^2}\\[6pt]
 \mathrm J&
 d(t-d)-1/d&(t-d)^2+4/d
\end{array}
$$
直接代入，$\mathrm H,\mathrm J$ 两行的 $Q(r,t)/D$ 依次为
$$
 \frac{d(t^2-3t+9)^2}{(d-4)^3},
 \qquad \left(dt-2d^2+\frac1d\right)^2 .
$$
两行在 (7) 中都可取
$$
 p_r=\lambda\left(t^2-\ell t-\frac{18}{d}\right),
 \qquad
 \begin{array}{c|c|c}
 &\ell&C_r/\lambda^2\\\hline
 \mathrm H&d+4-2/d&\dfrac{9d}{4(d-4)(d-1)^2}\\[5pt]
 \mathrm J&d-8/d^2&\dfrac9{4d^2}
 \end{array}
$$

寻找第二条曲线 $s=N/H$ 时，可利用 $Q=0$ 的参数化
$$
 f(z)=2z-z^{-2},\qquad g(z)=z^2-2z^{-1},\qquad Q(g(z),f(z))=0 .
$$
令 $j=\deg H,\ \deg N\le j+2$。交点多项式
$$
 z^{2j+4}\big[N(f(z))-g(z)H(f(z))\big]
$$
对 $N,H$ 的系数是线性的。从 $z^4D(f(z))$ 选出对应端点的因子，令交点多项式等于该因子乘一个平方，允许相差常数倍，再比较系数。第 (2) 式取 $H$ 为一次式的平方，第 (3)–(5) 式让 $H$ 在 $D$ 的一个根处为零。四行选出的因子依次为
$$
 1+2z+10z^2,\quad 1-(1+v)z,\quad 1-(2+v)z,\quad 1-(2+3v)z .
$$

所得数据如下。按 (8) 确定 $p_s=BD-A(t+3)(t-\mu)-p_r$，即可用 (7) 核验两条曲线。
$$
\begin{array}{c|c|r|r|r}
 & & d & \lambda & -C_s\\\hline
 (2)&\mathrm H&10&-3&15/4\\
 (3)&\mathrm J&-6-2v&-12v&9(113v-239)/8\\
 (4)&\mathrm H&-14-6v&-2-2v/3&2(4v-9)/27\\
 (5)&\mathrm H&-26-18v&-30+3v&3(8v-11)
\end{array}
$$

$$
 \begin{aligned}
 (2)\quad s&=r+\frac{5D(20t^2-96t+261)}{54(2t-21)^2},\\[2pt]
 (3)\quad s&=\frac{2t^2+11+5v}{8}-\frac{87+35v}{4t+22+10v},\\[2pt]
 (4)\quad s&=r+\frac{(1+v)(t+12+3v)(t^2-3t+9)}{2(5t+114+39v)},\\[2pt]
 (5)\quad s&=\frac{(2+v)t(2t-15)}{27}+\frac{2(281+199v)}3
             -\frac{729(17+12v)}{t+30+27v}.
 \end{aligned}
$$

例如第 (2) 式取 $H=(2t-21)^2,\ N=sH$，交点多项式恰为
$$
 \frac{1+2z+10z^2}{54}
 \big[(z-2)(z+1)(4z^3+21z^2-6z+4)\big]^2 .
$$
由 (7) 得到两个首一二次式
$$
 h_r=t^2-\frac{69}5t-\frac95,\qquad
 h_s=t^2-\frac3{10}t-\frac{117}2 .
$$
取 $\mu=39/5,\ e=90$，算得 $\mathcal L(h_r)=-6\mathcal L(h_s)\ne0$，故取 $h_r+6h_s$。再乘以 $-3$ 使权重系数成为互素正整数，得到
$$
 \begin{aligned}
 p_r+p_s&=-3h_r-18h_s\\
 &=5D-26(t+3)(t-39/5).
 \end{aligned}
$$
这就给出 $26n+5$。

## 和式为什么是 $1/\pi$ 的倍数

### 角平均与椭圆积分

令 $X,Y$ 独立地在单位圆上均匀取值，$\phi$ 在 $[0,\pi]$ 上均匀取值，尖括号表示相应的平均。置
$$
 \sigma=-X-Y-(XY)^{-1},\qquad
 z=\frac{m+2\sqrt c\cos\phi}{M}.
$$
当 $c<0$ 时取 $\sqrt c=i\sqrt{-c}$。提取常数项便有
$$
 w_n=\langle(3+\sigma)^n\rangle,\qquad
 \frac{T_n(m,c)}{M^n}=\langle z^n\rangle .
$$
由 $|1+X+XY|^2=3-2\operatorname{Re}\sigma$ 及同时把 $X,Y$ 乘以三次单位根得到的两个不等式，$\sigma$ 落在以 $-3,-3e^{\pm2\pi i/3}$ 为顶点的三角形内。因此
$$
 -3\le\operatorname{Re}\sigma\le3/2,\qquad |3+\sigma|\le\sqrt{27}.
$$
五式均满足 $\rho=\sqrt{27}\max_\phi|z|<1$，具体上界见末表。故可以在平均号下对几何级数求和、求导。

写 $t=1/z-3$，将 $D$ 的两个根记为 $a,b$，即 $M/(m\pm2\sqrt c)-3$。实线段从左向右定向，竖直线段从下向上定向。令 $\xi=\frac{a+b}2+\frac{b-a}2\cos\phi$，则
$$
 \left\langle\frac{t+3}{t-\sigma}\right\rangle_\phi
 = L\left\langle\frac1{\xi-\sigma}\right\rangle_\phi .
 \tag{9}
$$
用半角正切代换，等式两边的平方都为 $L^2/D(\sigma)$。在 $\sigma=-3$ 处两边均为 $1$。对 (1)、(2)，$t,\xi$ 的实部至少为 $\mu>3/2$，对 (3)–(5)，两者都小于 $-3$，所以在整个带状区域上符号一致。

将 $B+A(\sigma+3)\partial_\sigma$ 作用于 (9) 再对 $X,Y$ 平均。左边由几何级数得到 $S$。记
$$
 F(t)=\left\langle\frac1{t-\sigma}\right\rangle_{X,Y},
 \qquad
 (\epsilon,\tau)=
 \begin{cases}
 (1,i),&c<0,\\
 (-1,1),&c>0 .
 \end{cases}
$$
右边改用线段积分，就得到
$$
 \frac{\tau\pi S}{L}
 =\int_a^b\frac{(B-A)F(t)-A(t+3)F'(t)}{\sqrt{\epsilon D(t)}}\,dt ,
 \tag{10}
$$
根号在线段内部取正值。

先对 $Y$ 取常数项，再令 $x=1/X$，有
$$
 F(t)=\frac1{2\pi i}\oint_{|x|=1}\frac{dx}{Y_0},
 \qquad Y_0^2=(tx+1)^2-4x^3 .
$$
根号由大 $|t|$ 时的 $Y_0\sim tx$ 确定。换元
$$
 u=\psi(x,t)=x-\frac t x-\frac1{x^2}
 \quad\Longrightarrow\quad Q(\psi,t)=\psi_x^2Y_0^2
 \tag{11}
$$
给出了前面使用的三次式。在单位圆上，若 $Y_0=0$ 或 $\psi_x=0$，则 $t=-1/x\pm2\sqrt x$ 或 $t=-x^2-2/x$。这些值都可写成 $\sigma$，故线段上不会出现这两类零点。

### 配平方把积分化为留数之和

对每条曲线 $y$，下式暂略去下标 $y$。令
$$
 \begin{aligned}
 K&=\frac{p}{D\Psi},\qquad K^2=CDq,\qquad Z=\sqrt{\epsilon D}\sqrt{Q(u,t)},\\
 q\eta&=t^2yy'+2t^2-3ty'-4y^2y'-6y,\\
 U&=K\left(\alpha+\frac1{u-y}\right),\qquad
 V=K\left(\gamma u+\eta+\frac{y'}{u-y}\right).
 \end{aligned}
$$
由 $2K'/K=D'/D+q'/q$ 和 $\alpha,\gamma,\eta$ 的定义，通分即得
$$
 \partial_t\frac UZ+\partial_u\frac VZ=\frac p{DZ}.
 \tag{12}
$$
核对时只需用到下面的多项式恒等式
$$
 \begin{aligned}
 &\big(\alpha(u-y)+1\big)Q_t+
 \big((\gamma u+\eta)(u-y)+y'\big)Q_u\\
 &\qquad=\left(\frac{q'}q+3\gamma(u-y)\right)Q.
 \end{aligned}
$$
它也可用来求出 $\alpha,\gamma,\eta$。将 (12) 左边乘以 $Z$ 并代入此式，含 $(u-y)^{-1}$ 及 $(u-y)^{-2}$ 的项相消，余下 $K\Psi=p/D$。

沿 (11) 令 $\sqrt Q=\psi_xY_0$，并记 $Z_0=\sqrt{\epsilon D}\,Y_0$。由于 $\psi$ 也依赖于 $t$，链式法则将 (12) 化为
$$
 \partial_t\frac{U(\psi,t)}{Z_0}
 +\partial_x\frac{V(\psi,t)-\psi_tU(\psi,t)}{\psi_xZ_0}
 =\frac p{DZ_0}.
$$
关于 $x$ 的全导数沿闭路积分为零，故
$$
 \frac{d}{dt}\left(
 \frac1{2\pi i}\oint
 \frac{U_y(\psi,t)}{\sqrt{\epsilon D}\,Y_0}\,dx\right)
 =\frac{p_y}{D}\frac{F(t)}{\sqrt{\epsilon D}}.
$$
结合 (8)，可知 (10) 的被积函数有局部原函数
$$
 J(t)=\frac1{\sqrt{\epsilon D}}\left[
 -A(t+3)F(t)+
 \frac1{2\pi i}\oint\sum_y U_y(\psi,t)\frac{dx}{Y_0}
 \right].
 \tag{13}
$$

在每个内点附近，可以将积分圆半径略作调整以避开 $\psi=y$ 的根。这样得到的 $J$ 若有孤立的系数奇点，由 $J'$ 全纯可知其可去。在端点处，若 $y$ 有限，则 $K^2=CDq$ 和 $D$ 的单零点迫使 $q=0$，由 (11) 得 $\psi\ne y$。若 $y$ 有极点，同样不会与圆上的 $\psi$ 相遇。因此 $\sqrt{\epsilon D}\,J$ 在端点附近亚纯。又因 (10) 的根式奇性可积，$J$ 有有限极限。其展开中只出现半整数次幂，故两个端点的极限都是零。

相邻局部原函数的差是两个积分圆之间的留数之和。每个来自 $\psi=y$ 的留数都满足
$$
 \left(\frac{K_y}{\sqrt{\epsilon D}\,Y_0\psi_x}\right)^2
 =\frac{C_y}{\epsilon}.
$$
将线段分成有限个这样的区间并相加，只剩这些差。在实线段上取实部，在竖直线段上取虚部，$C_r>0$ 的曲线不贡献，$C_s<0$ 的曲线每次贡献 $\pm\sqrt{-C_s}$。于是
$$
 \boxed{\displaystyle \frac{\pi S}{|L|\sqrt{-C_s}}\in\mathbb Z .}
 \tag{14}
$$
这一结论使我们可以用有限项确定整数，无须逐一追踪极点。

### 确定整数

仍以 $W/\pi$ 表示各式右边。由上面的 $C_s$ 直接算得 $W=k|L|\sqrt{-C_s}$。下表同时给出 $\rho$ 的严格上界 $R$ 和所需的部分和项数 $N$。
$$
 \rho=\frac{\sqrt{27}}{|M|}
 \begin{cases}
 \sqrt{m^2-4c},&c<0,\\
 m+2,&c=1 ,
 \end{cases}
 \qquad
 \begin{array}{c|r|r|r|r}
 &k&\rho\;\text{近似值}&R&N\\\hline
 (1)&2&0.848528&0.85&64\\
 (2)&2&0.430331&0.44&12\\
 (3)&1&0.758108&0.76&48\\
 (4)&1&0.317837&0.32&8\\
 (5)&1&0.145754&0.15&5
 \end{array}
$$
设 $S_N$ 由 $0\le n<N$ 的项组成。由常数项表示和 $A,B>0$ 得
$$
 |S-S_N|\le
 R^N\left(\frac{AN+B}{1-R}+\frac{AR}{(1-R)^2}\right).
$$
用 $w_n$ 的定义及递推
$$
 T_0=1,\quad T_1=m,\qquad
 (n+1)T_{n+1}=(2n+1)mT_n-n(m^2-4c)T_{n-1}
$$
计算即可验证五行均满足
$$
 \frac{31}{100}W<S_N<\frac{33}{100}W,\qquad
 R^N\left(\frac{AN+B}{1-R}+\frac{AR}{(1-R)^2}\right)<\frac W{100}.
 \tag{15}
$$
递推来自生成函数 $\sum_{n\ge0}T_nx^n=(1-2mx+(m^2-4c)x^2)^{-1/2}$。式 (15) 只涉及有理数或二次域中的比较，正数 $W$ 可以平方消去。

因此 $0.30<S/W<0.34$。用 $3<\pi<22/7$ 得
$$
 0.9k<\frac{k\pi S}{W}<1.07k .
$$
由 (14)，中间是整数。对 $k=1,2$，区间内唯一的整数都是 $k$，故 $S=W/\pi$。五式得证。

## 精确核验

下面的 Python 代码用 SymPy 检查交点多项式的分解、(7)、(8)、$\rho<R$ 和 (15)，全程使用有理数与二次域运算。为避免反复对有理函数求导，写 $y=N/H$，置
$$
 \begin{aligned}
 w&=N'H-NH',\qquad Q_* =H^3Q(N/H,t),\\
 U_*&=2(t^3+27)w-t^2NH-45tH^2-12N^2,\\
 V_*&=2(2t^2wH-tNH^2-6wN-9H^3),\\
 J_*&=(2HU_*'-H'U_*-V_*)Q_*-HU_*Q_*'.
 \end{aligned}
$$
由定义有 $\Psi_y=J_*/(6Q_*^2)$，所以 (7) 化为多项式等式
$$
 36p_y^2(HQ_*)^3=C_yD^3J_*^2 .
$$

```python
from math import comb
from sympy import QQ, Poly, Rational as R, Symbol, cancel, sqrt, sympify
from sympy.polys.rings import ring

t = Symbol('t')
a, b, c0 = sqrt(5), sqrt(6), sqrt(2)
# 每行依次为 v, m, c, M, A, B, W², k, 100R, N
rows = [
 (0, 38,-125,270,7,2,R(6075,4),2,85,64),
 (0, 4,-1,54,26,5,2187,2,44,12),
 (a, 13+5*a,1,-10*(9+4*a),51*a-35,33*a-39,(R(45,2)+3*a)**2,1,76,48),
 (b, 2*b,1,-6*(9+4*b),12,6-b,18+8*b,1,32,8),
 (c0,4+2*c0,1,-54*(3+2*c0),112-14*c0,37-11*c0,2187,1,15,5)
]

def contact(y, factor):
    N,H = map(F.from_expr, y.as_numer_denom())
    common = N.gcd(H)
    N,H = N.exquo(common), H.exquo(common)
    j = H.degree()
    assert j == (2 if i == 2 else 1)
    if i > 2:
        assert not D % H
    f, g = 2*z-1/z**2, z**2-2/z
    def at(P):
        return P.as_expr().subs(t,f)
    def poly(e):
        return Poly(cancel(e),z,domain=K)
    assert poly(z**4*at(D)).rem(poly(factor)).is_zero
    P = poly(z**(2*j+4)*(at(N)-g*at(H))).exquo(poly(factor))
    assert all(n%2 == 0 for _,n in P.sqf_list()[1])

def square(y, p, C):
    N,H = map(F.from_expr, y.as_numer_denom())
    w = N.diff(0)*H - N*H.diff(0)
    Q = -4*N**3 + T**2*N**2*H - 18*T*N*H**2 + (4*T**3-27)*H**3
    u = 2*(T**3+27)*w - T**2*N*H - 45*T*H**2 - 12*N**2
    g = 2*(2*T**2*w*H - T*N*H**2 - 6*w*N - 9*H**3)
    J = (2*H*u.diff(0) - H.diff(0)*u - g)*Q - H*u*Q.diff(0)
    assert Q and p and C and 36*p**2*(H*Q)**3 == D**3*J**2*C

def pos(x):
    y = K.to_sympy(x)
    if v == 0:
        return y > 0
    b1 = y.coeff(v)
    a1 = y - b1*v
    if b1 < 0:
        return a1 > 0 and a1**2 > b1**2*v**2
    return a1 > 0 or a1**2 < b1**2*v**2

def w(n):
    return sum((-1)**j * 3**(n-3*j) * comb(n,3*j) * comb(3*j,j) * comb(2*j,j)
               for j in range(n//3+1))

for i,(v,m,c,M,A,B,W2,k,percent,N0) in enumerate(rows,1):
    K = QQ.algebraic_field(v) if v else QQ
    F,T = ring('t',K)
    def q(x):
        return K.from_sympy(sympify(x))
    m,c,M,A,B,W2,R0 = map(q,(m,c,M,A,B,W2,R(percent,100)))
    delta = m*m-4*c
    L2, mu = M*M/delta, m*M/delta-3
    D = (T+3)**2 - (T+3)*(2*(mu+3)) + L2
    P = D*B - (T+3)*(T-mu)*A
    if i > 1:
        d = [10,-6-2*v,-14-6*v,-26-18*v][i-2]
        lam = [-3,-12*v,-2-2*v/3,-30+3*v][i-2]
        d,lam = map(sympify,(d,lam))
        if i == 3:
            r = d*(t-d)-1/d
            ell,Cr = d-8/d**2, 9*lam**2/(4*d**2)
            D0 = (t-d)**2+4/d
        else:
            r = (d*(t-3)-t**2-t+3)/(d-4)
            ell,Cr = d+4-2/d, 9*d*lam**2/(4*(d-4)*(d-1)**2)
            D0 = (t-d+2+2/d)**2+4*(d-1)**3/d**2
        assert D == F.from_expr(D0)
        pr = (T**2-T*q(ell)-q(18/d))*q(lam)
        assert pos(q(Cr))
        square(r,pr,q(Cr))
        P = P - pr
    if i == 1:
        s = 3*(3*t-1)**2/100
    elif i == 2:
        s = r + 5*D.as_expr()*(20*t**2-96*t+261)/(54*(2*t-21)**2)
    elif i == 3:
        s = (2*t**2+11+5*v)/8 - (87+35*v)/(4*t+22+10*v)
    elif i == 4:
        s = r + (1+v)*(t+12+3*v)*(t**2-3*t+9)/(2*(5*t+114+39*v))
    else:
        s = (2+v)*t*(2*t-15)/27 + 2*(281+199*v)/3 - 729*(17+12*v)/(t+30+27*v)
    if i > 1:
        z = Symbol('z')
        contact(s, [1+2*z+10*z**2,1-(1+v)*z,1-(2+v)*z,1-(2+3*v)*z][i-2])
    Cs = -q([R(81,8),R(15,4),9*(113*a-239)/8,2*(4*b-9)/27,3*(8*c0-11)][i-1])
    assert pos(-Cs) and -k*k*L2*Cs == W2
    square(s,P,Cs)
    assert pos(A) and pos(B) and pos(delta)
    if i <= 2:
        assert pos(mu-q(R(3,2))) and pos(R0**2*M**2-27*delta)
    else:
        assert pos(m-2) and pos(-M) and pos(R0**2*M**2-27*(m+2)**2)
    S, T0, T1 = K.zero, K.zero, K.one
    for n in range(N0):
        S += (A*n+B)*w(n)*T1/M**n
        T0,T1 = T1, ((2*n+1)*m*T1-n*delta*T0)/q(n+1)
    U = R0**N0*((A*N0+B)/(1-R0)+A*R0/(1-R0)**2)
    assert pos(S) and pos(10000*S*S-31**2*W2) and pos(33**2*W2-10000*S*S)
    assert pos(W2-10000*U**2)
    print(i, "OK")
```
