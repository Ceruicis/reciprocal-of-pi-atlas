# 五条带一次权重的三项式 $1/\pi$ 级数

令
$$
T_n(b,c)=[x^n](x^2+bx+c)^n
=\sum_{j=0}^{\lfloor n/2\rfloor}\binom n{2j}\binom{2j}j b^{n-2j}c^j.
$$
以下使用孙智伟 [《Various conjectural series identities》第 4 页](https://arxiv.org/pdf/2603.29973#page=4) 的 Type X 核。第 (1)、(3)、(4)、(5) 式满足原文的整数参数条件，第 (2) 式把底数和权重放宽到 $\mathbb Q(\sqrt{33})$。五式均不同于该文的 X1–X3。这里的编号只用于本文。

## 五条公式

按通项绝对值的 $n$ 次方根上极限 $\rho$ 从小到大排列。记 $v=\sqrt{33}$。

$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{468n+77}{13444^{2n}}
\binom{2n}n T_n(31,-57600)T_{2n}(112,-225)
=\frac{232\sqrt{16805}}{125\pi}}
\tag{1}
$$
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(15+v)n+4}{[-768(11+2v)]^n}
\binom{2n}n T_n(22,-11)T_{2n}(6,-3)
=\frac{\sqrt{95+17v}}{2\pi}}
\tag{2}
$$
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{720n+77}{650^{2n}}
\binom{2n}n T_n(37,36)T_{2n}(19,9)
=\frac{395\sqrt{195}}{12\pi}}
\tag{3}
$$
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{1176n+89}{10336^{2n}}
\binom{2n}n T_n(442,441)T_{2n}(110,441)
=\frac{200\sqrt{1938}}{9\pi}}
\tag{4}
$$
$$
\begin{aligned}
&\sum_{n\ge0}\frac{501787000n-36858737}{40297776^{2n}}
\binom{2n}n T_n(182306,55^4)T_{2n}(31682,55^4)\\
&\hspace{8em}=\frac{32750874\sqrt{2518611}}{55\pi}.
\end{aligned}
\tag{5}
$$

| 公式 | $\rho$ | 近似值 |
|---|---|---|
| (1) | $481/3361$ | $0.14311217$ |
| (2) | $6-\sqrt{33}$ | $0.25543735$ |
| (3) | $(7/13)^2$ | $0.28994083$ |
| (4) | $(11/17)^2$ | $0.41868512$ |
| (5) | $(217/267)^2$ | $0.66053669$ |

五个 $\rho$ 各异，也都区别于 X1–X3 的 $7/19,8/17,21/101$。由于 $T_n(\lambda b,\lambda^2 c)=\lambda^nT_n(b,c)$，这样的参数缩放配合相应的底数调整会保留 $\rho$，因此上面五式互相不能由这种缩放得到。

## 证明的思路

把左端记作 $S$，权重为 $A+Bn$，分母为 $M^n$，右端写作 $W/\pi$，其中 $W>0$。两组三项式给出两个独立的角积分。把第二个偶次矩换成负奇次矩后，积分的根号下出现 $P(s)Q(t)H(s,t)$，其中 $H=t^2-L(s)$ 对 $s$ 为一次式。

寻找曲线 $s=r(t)$，使根号下的多项式限制在曲线上成为常数乘平方。每条这样的曲线产生一个散度恒等式，取线性组合就能得到所需的权重。把两个角积分写成闭路积分后，曲线上的留数把 $\pi S/W$ 限制在 $\tfrac14\mathbb Z$ 中。最后用前 20 项和严格尾界确定它等于 $1$。

## 从两组三项式到积分

若 $s=m+h\cos\theta$，记 $\langle\cdot\rangle$ 为 $\theta\in[0,\pi]$ 的均匀平均。对 $t$ 取独立的同类平均。由二项展开，
$$
\langle s^n\rangle=T_n(m,h^2/4).
$$
这里 $h$ 可以是纯虚数。设 $P(s)=(s-m)^2-h^2$，类似地令 $Q(t)$ 为以 $t$ 所在的线段两端为根的首一二次式。取 $D=Q(0)$。

前两式用竖直线段。令
$$
c=\frac{(k-1)^2(k+1)}{32},\quad
P(x)=Q(x)=(x-k)^2+c,\quad L(s)=2s-2k+1-c,
$$
$$
\begin{array}{c|ccc}
 &k&\lambda&\mu\\\hline
(1)&7/2&256&32\\
(2)&6+v&11-2v&12-2v
\end{array}
$$
后三式用实线段。令
$$
P(s)=(s-u)(s-1),\qquad Q(t)=(t-a)(t-b),\qquad L(s)=s,
$$
$$
\begin{array}{c|ccccc}
 &u&a&b&\lambda&\mu\\\hline
(3)&25/49&13/7&25/7&49&7\\
(4)&100/121&17/11&38/11&484&44\\
(5)&44064/217^2&267/217&9433/5208&4\cdot217^2&4\cdot5208
\end{array}
$$
在两张表中，原式的两个三项式恰为 $\langle(\lambda L(s))^n\rangle$ 与 $\langle(\mu t)^{2n}\rangle$，且 $M=4\lambda\mu^2D^2$。例如第 (2) 式中 $c=23+4v$，故
$$
\big(\lambda(1-c),-\lambda^2c,\mu k,-\mu^2c/4\big)=(22,-11,6,-3).
$$

若 $m_t$ 是 $t$ 的中点，比较
$$
\left\langle\frac1{t-z}\right\rangle
=\frac1{\sqrt{D-2m_tz+z^2}}
=\frac1{\sqrt D}\left\langle\frac1{1-zt/D}\right\rangle
$$
在 $z=0$ 的系数，就有
$\langle t^{2n}\rangle=D^{2n+1/2}\langle t^{-2n-1}\rangle$。
令
$$
H=t^2-L(s)=2\eta(s-s_0),\qquad
Z=\sqrt{P(s)}\sqrt{Q(t)}\sqrt H .
$$
前两式取 $\eta=-1,\ s_0=(t^2+2k+c-1)/2$，后三式取 $\eta=-1/2,\ s_0=t^2$。前两式有 $1+c<k^2$，后三式有 $1<a^2$，从而 $|L(s)/t^2|<1$ 一致成立。按 $\sqrt H=t\sqrt{1-L(s)/t^2}$ 取分支。利用 $\binom{2n}n/4^n=(1/2)_n/n!$ 求和，得到
$$
S=\sqrt D\,\mathcal J\left(A-\frac B2+\frac{Bt^2}{2H}\right),
\qquad
\mathcal J(f)=\left\langle\frac f{\sqrt H}\right\rangle .
\tag{6}
$$

## 配平方与闭路积分

若有实系数有理函数 $r,\tau,K$ 和实常数 $\delta\ne0$ 满足
$$
P(r)H(r,t)=\delta Q(t)\tau^2,\qquad \tau\not\equiv0,
\tag{7}
$$
则 $Z^2|_{s=r}=\delta(Q\tau)^2$。置
$$
\beta=\frac{Q\tau r'}{P(r)},\qquad
U=\frac{P(s)\beta}{s-r},\qquad
V=Q\left(K+\frac{\tau}{s-r}\right),\qquad
\omega=\frac{U\,dt-V\,ds}{Z}.
$$
这里 $Q=Q(t)$，撇号表示对 $t$ 求导。直接微分得
$$
d\omega=\left(C+\frac EH\right)\frac{ds\wedge dt}{Z},
\qquad
\begin{aligned}
C&=QK'+\tfrac12Q'K-\tfrac12\beta,\\
E&=-tQK+\frac{tQ\tau+\eta\beta P(s_0)}{r-s_0}.
\end{aligned}
\tag{8}
$$
事实上，乘回 $Z$ 后，$(s-r)^{-2}$ 项由 $\beta P(r)=Q\tau r'$ 消去，$(s-r)^{-1}$ 项由 (7) 的对数导数消去。剩下的常数项和 $1/H$ 项即为 (8)。下文所选的 $K$ 使 $C$ 为常数，$E$ 为至多二次多项式。

**闭路积分引理。** 在上述条件下，若 $C$ 为实常数且 $E$ 为实系数多项式，则
$$
\mathcal J(C+E/H)
\begin{cases}
=0,&\delta>0,\\[2pt]
\displaystyle\in\frac1{2\pi\sqrt{-\delta}}\mathbb Z,&\delta<0.
\end{cases}
\tag{9}
$$

为证明它，写 $s=m+h(x+x^{-1})/2$，取 $\sqrt{P(s)}=h(x-x^{-1})/2$，便有 $ds/\sqrt{P(s)}=dx/x$。对 $t$ 和另一变量 $y$ 同样处理。把两个单位圆的半径稍微增大，得到两条环绕线段的椭圆。由于 (6) 的一致不等式仍成立，常数项积分给出
$$
\mathcal J(C+E/H)=\frac1{(2\pi i)^2}
\iint_{\mathcal T}\left(C+\frac EH\right)\frac{ds\wedge dt}{Z},
$$
其中 $\mathcal T$ 是两条椭圆的乘积。先选 $t$ 的椭圆避开 $r,\tau,K,\beta$ 的极点，再微调 $s$ 的椭圆，使 $s=r(t)$ 与 $\mathcal T$ 只在有限多个点横截相交。具体地，椭圆由到两个焦点的距离之和给出，取该距离和在 $r(t)$ 上的一个正则值即可。

在每个交点附近，$P,Q,H$ 均非零，而 (7) 给出
$$
\omega=-\frac{Q\tau}{Z(r,t)}\frac{d(s-r)}{s-r}
   +\text{全纯一形式},\qquad
\left(\frac{Q\tau}{Z(r,t)}\right)^2=\frac1\delta .
$$
因此局部留数恒为 $\pm1/\sqrt\delta$。在环面上挖去各交点的小圆盘，用 Stokes 定理并令半径趋于零。每个小圆周的绕数为 $\pm1$，故归一化积分属于 $(2\pi i\sqrt\delta)^{-1}\mathbb Z$。原平均在共轭下不变，因而是实数。这就证明了 (9)。

## 如何找到五组参数

设第 $j$ 条曲线由 (8) 给出 $C_j,E_j$。要求
$$
\sum_j m_j E_j(t)=\frac B2t^2,\qquad
\sum_j m_j C_j=A-\frac B2 .
\tag{10}
$$
先令 $\sum m_jE_j$ 的常数项和一次项同时为零，就可以从二次项读出 $B$，再求 $A$。这解释了为什么通常要三条曲线。若两条曲线的常数项与一次项成比例，两条就够了。

**竖直线段。** 记 $J=(t-1)^2+c$。第 (1)、(2) 式共用下列两组 $(r,\tau,K,\delta)$。
$$
\mathsf U:\quad
\left(k-\frac{(t-k)(t-1)+c}{k-1},\ J,\ 1-k,\ \frac{k+1}{(k-1)^3}\right).
$$
再记
$$
w=\frac{(k-1)(k+3)}4,\quad h=\frac{(k-1)w}4,\quad
d=\left(t-\frac{k+1}2\right)^2-\frac{(k-1)^2(k+5)}{32},
\quad g=d+w\left(\frac{3k+1}4-t\right).
$$
$$
\mathsf N:\quad
\begin{aligned}
r&=s_0+\frac{Jg^2}{(k-1)d^2},&
\tau&=\frac{Jg}{d^3}\left((d+h)^2+\frac{2h^2}{k+1}\right),\\
K&=\frac{2(k-1)(g-2h)}{(k+1)d},&
\delta&=-\frac{(k+1)^2}{2(k-1)^3}.
\end{aligned}
$$
将这两组代入 (8)，得到
$$
\left.(E_{\mathsf U}E'_{\mathsf N}-E'_{\mathsf U}E_{\mathsf N})\right|_{t=0}
=\frac{(k-1)^4(k+3)(k^2-12k+3)(k^2-4k+11)}{128(k+1)}.
$$
于是 $k=6+\sqrt{33}$ 直接给出第 (2) 式的参数。

第 (1) 式取 $k=7/2$，可添入第三条曲线。令 $G=(t+1)^2+c,\ g_1=16t-11,\ d_1=16t+19$，取
$$
\mathsf V:\quad
\begin{aligned}
r&=s_0-\frac{5Gg_1^2}{6d_1^2},&
\tau&=\frac{g_1G(256t^2+128t+241)}{d_1^3},\\
K&=-\frac{3(16t+13)}{d_1},&
\delta&=\frac5{27}.
\end{aligned}
$$

这两条较复杂的曲线 $\mathsf N,\mathsf V$ 可从同一构造找出。令 $\xi^2=-c$，在二次扩张中写
$$
X+\xi Y=(t-k+\xi)(t-\epsilon-\epsilon\xi)(R+\xi T)^2,
\qquad r=k-\frac XY,\qquad \epsilon=\pm1.
$$
取范数给出
$$
P(r)=\frac{Q(t)((t-\epsilon)^2+c)(R^2+cT^2)^2}{Y^2},
\quad
H(r,t)=\frac{(t^2+c-1)Y+2X}{Y}.
$$
只要 $Y$ 和 $((t^2+c-1)Y+2X)/((t-\epsilon)^2+c)$ 各自是常数乘平方，(7) 就成立。取 $\epsilon=1$，用二次式 $R=d+h$ 和常数 $T=-2w/(k+1)$，这两个量正好是 $-2(k-1)d^2/(k+1)$ 与 $4g^2/(k+1)$，给出 $\mathsf N$。

再取 $\epsilon=-1,\ R=t+z,\ T=-1$。令 $k=1/z-2z,\ c=(1-z^2)^2$，这两个量就变为
$$
\frac{1-z}z(t-z^2+z+1)^2,\qquad
\frac{1+z}z(t+z^2+z-1)^2.
$$
与 $\mathsf N$ 所用的 $c=(k-1)^2(k+1)/32$ 联立，清去分母后出现因子 $4z-1$。取 $z=1/4$ 即得 $k=7/2$ 与 $\mathsf V$。

**实线段。** 先试 $r(t)$ 为二次式，让 $r-u,r-1,t^2-r$ 中的根尽量成对出现。下面三条曲线均取 $K=1/\ell,\ \delta=\ell^2(1-\ell)$，每一行的 $\ell$ 由该行定义。
$$
\begin{array}{c|ccc}
 &\ell&r&\tau\\\hline
\mathsf D &4(1-u)/(a-1)^2&u+\ell(t-(a+1)/2)^2&(t-1)(t-(a+1)/2)\\
\mathsf A &(1-p)/(a+1)&u+\ell(t-a)(t-p)&(t+1)(t-p)\\
\mathsf B &-4(1-u)/(b-a)^2&1+\ell(t-g)^2&(t-g)(t+\ell g/(1-\ell))
\end{array}
$$
其中 $\mathsf A$ 取 $p=\sqrt u$，$\mathsf B$ 取 $g=(a+b)/2$。例如对 $\mathsf D$，有 $r-1=\ell(t-1)(t-a)$。再令 $t^2-r=(1-\ell)(t-1)(t-b)$，就得到 $b=(\ell a+1)/(\ell-1)$ 和 (7)。

让 $\mathsf D$ 和 $\mathsf A$ 同时成立，后一条要求 $b=a+1+p$。联立后可取
$$
(p,a,b)=\frac1{z^2-z+2}(1-3z,\ 4-z^2-z,\ 7-5z).
$$
令 $d=(1-u)/(2(b-a))$。当 $z=-1/5$ 时 $2ad-d^2=u$，因此可以加入直线
$$
\mathsf L:\quad(r,\tau,K,\delta)
=\left(2dt-d^2,\ t-d,\ \frac1{4d},\ 4d^2\right).
$$
这给出第 (3) 式。当 $z=-1/2$ 时 $(1-u)((a+b)^2-4)=(b-a)^2$，于是可加入 $\mathsf B$，得到第 (4) 式。

**第 (5) 式中 $217$ 和 $267$ 的来源。** 让 $\mathsf D$ 和 $\mathsf B$ 同时成立，可取
$$
u=\frac{9-a^2}8,\qquad b=\frac{a^2+3a-2}{3-a}.
$$
为了找到第三条曲线，令
$$
N=(t^2-u)(t-a),\qquad
Y=\frac{N-(t-b)(t+x)^2}{1-u},\qquad r=u+\frac{N}{Y}.
$$
这样 $r-1=(t-b)(t+x)^2/Y$ 且 $t^2-r=(t^2-u)(Y-t+a)/Y$。只需让两个二次式 $Y$ 与 $Y-t+a$ 都是常数乘平方。令它们对 $t$ 的判别式为零，取约分后的分子对 $x$ 求结式，略去非零常数因子得
$$
(a-3)^4(a^2-1)^8(7a+43)(217a-267)(1449a^2+714a+1201).
$$
在 $1<a<3$ 中得到 $a=267/217$，回代得 $x=9/31$。具体地，
$$
\ell=\frac{217}{72600},\qquad d=t+\frac{17883}{217},\qquad h=t-\frac{2631}{31},
\qquad Y=\ell d^2,\quad Y-t+a=\ell h^2.
$$
故可取
$$
\mathsf J:\quad
(r,\tau,K,\delta)=
\left(u+\frac{N}{\ell d^2},\
\frac{(t+9/31)(t^2-u)h}{d^3},\
\frac{\ell}2-\frac{27}{55d},\
\frac1{\ell^2}\right).
$$

## 权重与常数

按下表的顺序取曲线及其乘数。将各行代入 (7)、(8) 并通分，即可逐项核对 (10)。

$$
\begin{array}{c|c|rrr}
&\text{曲线}&m_1&m_2&m_3\\\hline
(1)&\mathsf U,\mathsf V,\mathsf N&-468/25&-856/225&-16704/625\\
(2)&\mathsf U,\mathsf N&(23v-135)/64&(59-11v)/64&\\
(3)&\mathsf A,\mathsf L,\mathsf D&63/10&-1&-5530/9\\
(4)&\mathsf A,\mathsf B,\mathsf D&1045/196&18920/1323&-30800/27\\
(5)&\mathsf B,\mathsf J,\mathsf D&1117688695345152/9150625&-35860492800&-3752464139424/625
\end{array}
$$

每行仅最后一条曲线的 $\delta$ 为负，以 $m_*,\delta_*$ 表示这一列的乘数和常数。由 (6)、(9)、(10)，
$$
\pi S\in\frac{|m_*|}2\sqrt{\frac D{-\delta_*}}\,\mathbb Z.
$$
对照开头的右端，直接平方验证
$$
W=\frac{j|m_*|}2\sqrt{\frac D{-\delta_*}},\qquad
j=\begin{cases}4,&(1),(2),\\2,&(3),(4),(5).\end{cases}
$$
例如第 (3) 式有 $D=325/49,\ \delta_*=-320/27$，故
$$
\frac{5530}9\sqrt{\frac{325}{49}\frac{27}{320}}
=\frac{395\sqrt{195}}{12}.
$$
于是五式均有 $\pi S/W\in\tfrac14\mathbb Z$。

剩下的整数倍可以用很粗的有理界确定。从原来的正次矩可知第 $n$ 项绝对值至多为 $(|A|+|B|n)\rho^n$，其中前两式 $\rho=(1+c)/D$，后三式 $\rho=1/a^2$。以 $S_N$ 表示 $0\le n<N$ 的部分和，则
$$
|S-S_N|\le R_N=\rho^N\left(
\frac{|A|+N|B|}{1-\rho}+\frac{|B|\rho}{(1-\rho)^2}\right).
$$
由开头的有限二项式和逐项计算，五行都满足
$$
\frac{318}{1000}<\frac{S_{20}}W<\frac{319}{1000},
\qquad \frac{R_{20}}W<\frac1{100}.
$$
这些不等式可先检查 $S_{20}>0$ 再平方，只需在 $\mathbb Q(\sqrt{33})$ 中比较大小。结合 $3<\pi<22/7$ 可得 $9/10<\pi S/W<11/10$。该区间中只有一个 $1/4$ 的整数倍，故 $\pi S/W=1$。五式得证。

## 收敛因子与复核

实线段上两个变量均为正，正次矩的 $n$ 次方根趋于对应的最大值，故后三式的 $\rho=1/a^2$ 是精确的。前两式有振荡，可以直接从角积分证明上面给出的上界等于上极限。设 $b,c>0$，写 $b+2i\sqrt c=R e^{i\phi}$，$0<\phi<\pi/2$。则
$$
\frac{T_m(b,-c)}{R^m}
=\sqrt{\frac2{\pi m\sin\phi}}
 \cos\left((m+\tfrac12)\phi-\frac\pi4\right)+o(m^{-1/2}).
$$
事实上，归一化后的底数为 $\cos\phi+i\sin\phi\cos\theta$，模平方为 $1-\sin^2\phi\sin^2\theta$。在 $[0,\pi/2]$ 上置 $\theta=x/\sqrt m$ 并除去 $e^{im\phi}$，被积函数趋于 $\exp(-i e^{-i\phi}\sin\phi\,x^2/2)$，且有可积的高斯上界。加上另一半的共轭贡献即得上式。对两个三项式的角 $\phi_1,\phi_2$，用鸽巢原理取 $n\to\infty$ 使 $n\phi_1,2n\phi_2$ 同时趋于 $0\bmod 2\pi$。此时两个余弦均远离零。再用 $\binom{2n}n^{1/n}\to4$，即知前两式的上极限也是所列的 $\rho$。

[核验程序](sun_x_five.py) 用 Python、SymPy 和 mpmath 运行。执行 `python sun_x_five.py` 可复算参数消元、14 个配平方、五组权重、右端常数及前 20 项的精确不等式。最后另用递推
$$
(n+1)T_{n+1}(b,c)=(2n+1)bT_n(b,c)-n(b^2-4c)T_{n-1}(b,c)
$$
独立复算各式的前 720 项，检查公式转录。证明中的整数倍由精确不等式确定。
