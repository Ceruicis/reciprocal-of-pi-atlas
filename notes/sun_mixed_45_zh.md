# 两条混合三项式级数的配平方证明

令
$$
T_n(a,c)=[X^n](X^2+aX+c)^n
=\sum_{2j\le n}\binom n{2j}\binom{2j}j a^{n-2j}c^j.
$$
下面两式对应[孙智伟猜想 3.6](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=31) 的 VIII1 和 VIII2，本文分别记为 (4) 和 (5)。我们证明
$$
\boxed{\displaystyle
\sum_{n=0}^{\infty}\frac{40n+13}{(-50)^n}
T_n(4,1)T_n(1,-1)^2=\frac{55\sqrt{15}}{9\pi}}
\tag{4}
$$
以及
$$
\boxed{\displaystyle
\sum_{n=0}^{\infty}\frac{1435n+113}{3240^n}
T_n(7,1)T_n(10,10)^2=\frac{1452\sqrt5}{\pi}.}
\tag{5}
$$

两条公式的共同点在于，先把重复出现的三项式系数求和，再把另一个三项式写成角积分，便得到同一族二重积分。每式用三条曲线配平方。前两条调节分子且积分为零，第三条在边界产生全部常数。

## 先处理平方因子

记 $D=b^2-4c$。所需的生成函数为
$$
\Phi(y)=\sum_{n\ge0}T_n(b,c)^2 y^n
=\frac1{\pi(1-Dy)}
\int_0^\infty\frac{dx}{\sqrt{x(x+1)(x+\ell)}},
\qquad
\ell=1-\frac{16cy}{(1-Dy)^2}.
\tag{6}
$$
先取 $c>0$ 和充分小的实数 $y$。由二项展开，
$$
T_n(b,c)=\frac1\pi\int_0^\pi(b+2\sqrt c\cos\theta)^n\,d\theta.
$$
取两个独立的角，求几何级数，积去一个角。写 $b_\pm=b\pm2\sqrt c$，另一个角令 $p=\tan(\theta/2)$，得到
$$
\Phi(y)=\frac2\pi\int_0^\infty
\frac{dp}{\sqrt{(U+Vp^2)(V+Wp^2)}},
\quad
U=1-b_+^2 y,\quad V=1-Dy,\quad W=1-b_-^2 y .
$$
由于 $UW=V^2-16cy$，令 $p^2=U/(Vx)$ 即得 (6)。

将 (6) 两边在 $y=0$ 展开，各阶系数都是 $b,c$ 的多项式。因此即使取 $c=-1$，等式仍在原点附近成立。以下对 (4) 取 $-3/25\le y\le0$，对 (5) 取 $0\le y\le1/360$。两段上均有 $1-Dy>0$ 和 $\ell>0$，故可沿实轴延拓 (6)。左端在两段的邻域内绝对收敛，因为
$$
|T_n(1,-1)|\le(\sqrt5)^n,\qquad
|T_n(10,10)|\le(10+2\sqrt{10})^n.
$$
第一条界在角积分中取 $\sqrt c=i$ 即得。

## 两式化为同一族积分

设
$$
G(z)=\sum_{n\ge0}T_n(a,1)T_n(b,c)^2z^n,\qquad
\theta=z\frac d{dz},\qquad S=[(A\theta+B)G]_{z=1/M}.
$$
取下表中的参数。$t_0,t_1$ 是 $a-2,a+2$ 的某个排列，第二行反向排列是为了让两式共用同一组曲线。

$$
\begin{array}{c|rrrrrr|rr}
 &a&b&c&M&A&B&t_0&t_1\\\hline
(4)&4&1&-1&-50&40&13&2&6\\
(5)&7&10&10&3240&1435&113&9&5
\end{array}
$$

现在 $G(z)$ 是 $\Phi(zt)$ 对 $t=a+2\cos\theta_0$ 的角平均。作分式线性换元
$$
s_j=\frac{zt_j}{1-Dzt_j},\qquad
\frac{zt}{1-Dzt}=(1-u)s_0+us_1=s,\qquad 0\le u\le1 .
$$
记
$$
P=u(1-u),\quad
R=\frac1{\sqrt{(1-Dzt_0)(1-Dzt_1)}},\quad
L=1-16cs(1+Ds),\quad Z=\sqrt{P\,x(x+1)(x+L)} .
$$
直接求导可得
$$
\frac{|dt|}{(1-Dzt)\sqrt{(t-t_0)(t_1-t)}}
= R\frac{du}{\sqrt P}.
$$
故 $G(z)=R\pi^{-2}\int_0^1\int_0^\infty dx\,du/Z$。固定 $u$ 求导，令
$$
C=B+A\theta\log R,\qquad E=-A\theta L,
$$
并在 $z=1/M$ 取值。于是
$$
\boxed{\displaystyle
S=\frac R{\pi^2}\int_0^1\int_0^\infty
\left(C+\frac{E}{2(x+L)}\right)\frac{dx\,du}{Z}.}
\tag{7}
$$
这里 $L$ 在 $[0,1]$ 上有正下界，积分及其导数在所用参数的邻域内都由常数倍的 $1/(\sqrt P\sqrt x(1+x))$ 控制。

用 $\theta s_j=s_j(1+Ds_j)$ 和 $\theta\log R=D(s_0+s_1)/2$ 可直接计算下表。

$$
\begin{array}{c|ccc}
&R& L & C\\\hline
(4)&5\sqrt3/12&(5u^2-16u+20)/36&13/6\\
(5)&18\sqrt5/35&(21609+21952u-1536u^2)/60025&2308/7
\end{array}
$$
$$
E_4=-\frac{5(5u-8)(11u+16)}{54},\qquad
E_5=\frac{656(343-48u)(2401-1276u)}{420175}.
$$

这两个看似不同的二次式有同一写法
$$
L=1-\frac{4h^2}{(1+h)^2}(1-h^2u)\bigl(1+h(h+2)u\bigr),
\qquad
h=\begin{cases}1/2 &(4),\\-2/7 &(5).\end{cases}
\tag{8}
$$
这一点也可以从 $L(1)=(1-2h^2)^2$ 和 $L(0)=1-4h^2/(1+h)^2$ 看出。

## 一条配平方曲线给出一个散度

寻找 $r=r(u)<0$（$0<u<1$）和有理函数 $H$ 满足
$$
r(r+1)(r+L)=-\delta P H^2,\qquad \delta\ne0.
\tag{9}
$$
在曲线 $x=r$ 上就有 $Z^2=-\delta(PH)^2$。以下撇号表示对 $u$ 求导。取
$$
\beta=\frac{PHr'}{r(r+1)},\qquad
U=P\left(K+\frac H{x-r}\right),\qquad
V=\frac{\beta x(x+1)}{x-r}.
$$
这里 $K=K(u)$ 稍后选取。直接微分给出
$$
\partial_u(U/Z)+\partial_x(V/Z)
=\frac1Z\left(C_r+\frac{E_r}{2(x+L)}\right),
\tag{10}
$$
其中
$$
\begin{aligned}
2C_r&=P'K+2PK'-\beta,\\
E_r&=-PKL'+\frac{PHL'+\beta L(L-1)}{r+L}.
\end{aligned}
\tag{11}
$$
确切地说，把左端乘以 $Z$ 后，在 $x=r$ 的二阶极点由 $\beta r(r+1)=PHr'$ 消去，一阶极点由 (9) 的对数导数消去。余下的常数项及 $x=-L$ 处的留数给出 (11)。所有恒等式都在有理函数中计算，出现可去奇点时先约分。

下文每条曲线的 $K$ 都选到 $C_r=1$。于是只需找三个乘数 $m_j$ 使
$$
m_1+m_2+m_3=C,\qquad
m_1E_{r_1}+m_2E_{r_2}+m_3E_{r_3}=E.
\tag{12}
$$

## 两条共用的曲线

令
$$
V_0=1-h^2u,\quad W_0=1+h(h+2)u,\quad Y=1-2h^2u.
$$
先试 $r=-f^2$，其中 $f$ 为分式线性函数。让 $r+1$ 在 $u=0$ 为零，$r+L$ 在 $u=1$ 为零。再让两者在 $L=1$ 的一个根 $\lambda$ 处同时为零，便可以取
$$
f(0)=1,\quad f(1)=1-2h^2,\quad f(\lambda)=-1.
$$
对 (8) 中 $V_0,W_0$ 的根分别插值，恰得 $Y$ 和 $F/d$，其中
$$
d=1-h+2hu,\qquad F=d-2h^2(1+h)u.
$$
所得两条曲线及证书为
$$
\begin{array}{c|cccc}
j&r_j&H_j&K_j&\delta_j\\\hline
1&-Y^2&4V_0Y&-2&-h^4/(1+h)^2\\[2pt]
2&-F^2/d^2&4W_0(Y-h)F/d^3&-2(1+h)/d&-h^4(1-h)/(1+h)
\end{array}
$$
配平方来自下面四个分解
$$
\begin{aligned}
1+r_1&=4h^2uV_0,&
L+r_1&=-\frac{4h^2(1-u)V_0}{(1+h)^2},\\
1+r_2&=\frac{4h^2(1-h^2)uW_0}{d^2},&
L+r_2&=-\frac{4h^2(1-u)W_0(Y-h)^2}{(1+h)^2d^2}.
\end{aligned}
$$
两组参数下 $Y,d,F$ 在整个闭区间上均为正。因此 $r_1,r_2$ 在两个端点均不为零。

## 第三条曲线

**第 (4) 式。** 令直线经过 $(0,0)$ 和 $(1,-L(1))$，即 $r_3=-u/4$。此时
$$
1+r_3=\frac{4-u}{4},\qquad
L+r_3=\frac{5(4-u)(1-u)}{36}.
$$
故可取
$$
r_3=-u/4,\qquad H_3=u-4,\qquad K_3=-2,\qquad \delta_3=5/576 .
\tag{13}
$$

**第 (5) 式。** 两端的 $L$ 都是有理数的平方，$L(0)=(3/5)^2,\ L(1)=(41/49)^2$。这提示让 $r_3$ 在两端都为零，并把 $1+r_3$ 与 $L+r_3$ 同时配成平方。取
$$
d_\alpha=(u+\alpha)^2+P,\qquad
r_3=-\frac{4P(u+\alpha)^2}{d_\alpha^2},
$$
则 $1+r_3=((u+\alpha)^2-P)^2/d_\alpha^2$。还需
$$
G=Ld_\alpha^2-4P(u+\alpha)^2=g(u)^2
$$
对某个二次多项式 $g$ 成立。取两端异号的平方根
$$
g(0)=-\frac35\alpha^2,\qquad g(1)=\frac{41}{49}(1+\alpha)^2 .
$$
二次式必满足 $g'(0)+g'(1)=2(g(1)-g(0))$。代入 $g'=G'/(2g)$，整理得
$$
-\frac{64}{30135}(8\alpha-7)(176\alpha+301)=0 .
$$
取 $\alpha=7/8$。记
$$
\begin{aligned}
a_0&=8u+7,\qquad d_0=176u+49,\\
F_0&=128u^2+48u+49,\qquad J=30592u^2+22736u-7203.
\end{aligned}
$$
直接展开可验证
$$
r_3=-\frac{256P a_0^2}{d_0^2},\qquad
1+r_3=\frac{F_0^2}{d_0^2},\qquad
L+r_3=\frac{J^2}{245^2d_0^2}.
\tag{14}
$$
这一行取
$$
H_3=\frac{a_0F_0J}{4d_0^3},\qquad
K_3=\frac{1912u-637}{4d_0},\qquad
\delta_3=\left(\frac{64}{245}\right)^2.
$$

## 合成权重

由 (11) 可计算 $K$ 和乘数。具体做法是将 $H_j$ 的常数倍一并作为未知量，让 $K_j$ 取常数或一次式之比，在 $2C_{r_j}=2$ 中通分比较系数。用上面选好的规范，前两条的 $\beta$ 分别为 $4(u-1)$ 和 $4(u-1)(Y-h)/d^2$，第三条在 (4) 中为 $4(u-1)$，在 (5) 中为 $-(22u-7)J/(4d_0^2)$。代回 (11) 都给出 $C_{r_j}=1$。

为便于逐项核对，下面列出 $E_{r_j}$，每列都已乘上表头所示的公分母。
$$
\begin{array}{c|rr}
 j & (4):\ 18E_{r_j}&(5):\ 60025E_{r_j}\\\hline
1&-25u^2+38u-40&12(3392u^2-11564u-7203)\\
2&-20(u-4)(u-1)&-4(1152u^2+38416u+16807)\\
3&-2(17u^2-28u-16)&12(1352u^2-13034u+16807)
\end{array}
$$
比较 (12) 两边的系数，得到
$$
\begin{array}{c|rrr}
 &m_1&m_2&m_3\\\hline
(4)&10/9&-2&55/18\\
(5)&-28/3&-208/7&7744/21
\end{array}
$$
因此 (7) 的被积函数已写成三个散度的线性组合。

## 边界积分

对一条曲线记
$$
\Psi(u)=\frac1\pi\int_0^\infty \frac{U(u,x)}Z\,dx.
$$
先固定 $\varepsilon\le u\le1-\varepsilon$。因 $r<0$，没有内部极点，且 $V/Z$ 在 $x=0,\infty$ 分别为 $O(\sqrt x)$ 和 $O(x^{-1/2})$。对 (10) 积分后令 $\varepsilon\downarrow0$，由 (7) 和 (12) 得
$$
\pi S=R\sum_{j=1}^3m_j\bigl(\Psi_j(1^-)-\Psi_j(0^+)\bigr).
\tag{15}
$$

在端点 $e=0,1$，$K$ 项有因子 $\sqrt P$，贡献为零。若 $r(e)\ne0$，另一项也趋于零。若 $r(e)=0$，本例都有 $\lambda_e=\lim_{u\to e}(-r)/P>0$。令 $a=-r(u)$，代入 $x=ay$，剩余项为
$$
\frac{H}{\pi}\sqrt{\frac P a}
\int_0^\infty\frac{dy}{(1+y)\sqrt{y(1+ay)(L+ay)}}.
$$
因 $L$ 有正下界，积分核被常数倍的 $1/((1+y)\sqrt y)$ 控制，其基本积分为 $\pi$。故
$$
\Psi(e)=\frac{H(e)}{\sqrt{\lambda_e L(e)}} .
\tag{16}
$$
只有第三条曲线有贡献，且在 (5) 中 $\Psi_3$ 的两端异号。由 (13)、(14) 及 (16) 得
$$
\begin{array}{c|c|ccc|c}
 &e&\lambda_e&L(e)&H_3(e)&\Psi_3(e)\\\hline
(4)&0&1/4&5/9&-4&-24/\sqrt5\\
(5)&0&256/49&9/25&-21/4&-245/64\\
(5)&1&256/225&1681/2401&41/12&245/64
\end{array}
$$
最后 (15) 给出
$$
\begin{aligned}
\pi S_4&=\frac{5\sqrt3}{12}\cdot\frac{55}{18}
             \cdot\frac{24}{\sqrt5}=\frac{55\sqrt{15}}9,\\
\pi S_5&=\frac{18\sqrt5}{35}\cdot\frac{7744}{21}
             \cdot\frac{490}{64}=1452\sqrt5.
\end{aligned}
$$
两式得证。

[独立核验程序](sun_mixed_45.py) 只需 Python 3 和 SymPy。运行 `python sun_mixed_45.py` 可核对换元、插值、六个配平方与二元散度恒等式，从系数方程反解乘数，并计算边界值。最后另以三项式递推求原级数的前 1200 项作数值复核。正文的证明只用代数恒等式和实积分。
