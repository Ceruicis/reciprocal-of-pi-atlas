# 用两条有理函数的配平方统一 I–V 型

[总表](sun_public_1pi_index_zh.md) · [四卷中的主式](sun_register_a_zh.md) · [一阶约化](sun_primed_S_zh.md) · [配方与精确核验程序](sun_pairing_I_V_check_zh.md)

对 I–V 型，先把生成函数写成两个椭圆周期的乘积。要算一次权重，只须求出这两个周期与它们的导数之间的两条关系。一条让两个导数合并，另一条把余下的量化成周期格中两个向量的行列式。下面从同一对三次曲线上找两条有理映射，分别给出这两个关系。两次都是把一个三次多项式代入有理函数，再除以另一个三次多项式，配成常数乘平方。

这个证明适用于第 128–178 条以及 I5、II13、II14，共 54 个主式。另有三个辅助点 A、B、C。计算只用[旧稿](sun_periods_zh.md)的乘积展开与自变量换元，省去那里的模方程和分支比较。下文先验证给定的配方。[逆向构造](sun_pairing_recover_zh.md)说明只知道核与分母时，怎样试出两个次数，从配方读出权重和常数。[权重唯一性](sun_weight_uniqueness_zh.md)解释主式和 78 个变体中的选择。

[第 128 条 I1 的短证](sun_I1_seven_zh.md)把两条曲线同时化成 $Y^2=X^3-35X-98$，只须给出一条七次映射。

## 两个周期和它们的导数

记 $d=2,3,4$，$s=1/d$，$g(t)=t(1-t)$，
$$
F(t)={}_2F_1(s,1-s;1;t),\qquad L(t)=g(t)\frac{F'(t)}{F(t)}.
$$
在本稿所用的点都有 $|t|<1$，由 Euler 积分可知 $F(t)$ 实部为正。令 $w=1-2t$，取三次多项式 $D_t(X)=X^3+U_t X+V_t$。

| $d$ | $U_t$ | $V_t$ | $p_t$ | $q$ |
|---|---|---|---|---|
| 2 | $-(t^2-t+1)/3$ | $-(2-t)(1+t)w/27$ | $-w/6$ | $-1/2$ |
| 3 | $(8t-9)/27$ | $(-54+72t-16t^2)/729$ | $-(2w+1)/12$ | $-3/4$ |
| 4 | $-(1+3t)/3$ | $(18t-2)/27$ | $(1-3w)/24$ | $-1/4$ |

三行的判别式 $-4U_t^3-27V_t^2$ 依次为 $t^2(1-t)^2,\ 256t^3(1-t)/19683,\ 4t(1-t)^2$。因此除归一化用的 $t=0$ 外，所用曲线均光滑。

在 $Y^2=D_t(X)$ 上取 $dv=dX/(2Y)$。沿同一个闭路取 $\omega_t=\int dv,\ \eta_t=\int X\,dv$。闭路取从 $t=0$ 的重根附近延续的那支，使 $\omega_0=\pi$。则
$$
\omega_t=\pi F(t),\qquad L(t)=p_t+q\,\eta_t/\omega_t. \tag{1}
$$

为说明归一化，$D_0=(X-2/3)(X+1/3)^2$，围绕 $-1/3$ 的积分由留数给出 $\pm\pi$，取使其为正的方向。对 $j=0,1$ 令 $P=-g X^j(\partial_t D_t)/2$。逐行比较系数有
$$
P=(a+bX+R')D_t-RD_t'/2,\qquad
R=2aX-2bX^2-\tfrac13(2[X^2]P+4bU_t),
$$
两行的 $(a,b)$ 分别为 $(p_t,q)$ 和 $((s(1-s)g-g\,\partial_t p_t-p_t^2)/q,-p_t)$。这里撇号表示 $X$ 微分。积分后 $d(R/(2Y))$ 消失，得到 $g\partial_t\omega=p_t\omega+q\eta$ 和 $\partial_t(g\partial_t\omega)=s(1-s)\omega$。由原点解析解的唯一性得 (1)。

## 一条配方给出一个整数

固定两个自变量 $x,y$。给定正整数 $N$ 和常数 $\ell\ne0,h$，记
$$
r=N\ell,\qquad S=\frac{N}{q}(\ell p_x-p_y-h).
$$
取次数为 $N,N-1$ 的两个首一多项式 $P,T$，令 $f=P/T$。要核验的等式为
$$
\begin{aligned}
D_y(f')^2&=f^3+r^2 U_x f+r^3 V_x,\\
2D_y(T'/T)'+D_y' T'/T&=NX-S-f .
\end{aligned} \tag{2}
$$
其中 $D_y=D_y(X)$。写成 $R=f/r$，第一式正好是
$$
\boxed{D_x(R(X))=\frac1r D_y(X)R'(X)^2.}
$$

**结论。** 若 (2) 成立，则对某个整数 $k$ 和 $\alpha^2=r$ 有
$$
\boxed{\pi F(x)F(y)\big[L(y)-\ell L(x)+h\big]
=\frac{2iq\alpha}{N}k.} \tag{3}
$$

**证明。** 用 $X=\wp_y(v)$，其中 $(\wp_t')^2=4D_t(\wp_t)$。配平方式与无穷远的首项给出 $R(\wp_y(v))=\wp_x(\alpha v)$。这是因为在无穷远处取局部逆积分，两边的积分坐标只差一个符号。故 $\alpha\omega_y$ 是 $\wp_x$ 的周期。记 $\eta_x(\lambda)=\int_v^{v+\lambda}\wp_x(t)\,dt$，路径平移以避开极点。

(2) 第二式左端是周期函数 $\tfrac12\partial_v\log T(\wp_y(v))$ 的导数。沿一个平移后的 $\omega_y$ 周期积分，得到
$$
N\eta_y-S\omega_y=\alpha\eta_x(\alpha\omega_y).
$$
根据 [Legendre 关系](https://dlmf.nist.gov/23.2.E14)，改用整周期及 $\wp$ 的积分时，行列式为 $2\pi i$ 乘一个整数。具体地，
$$
\omega_x\eta_x(\alpha\omega_y)-\alpha\omega_y\eta_x=2\pi i k.
$$
消去 $\eta_x(\alpha\omega_y)$，再用 (1)，即得 (3)。

## 两条配方如何确定级数

令 $\theta=z\partial_z$。沿用[乘积公式 (7)–(9)](sun_periods_zh.md)，把无权和写为 $G=W F(x)F(y)$。设要证明
$$
\mathcal S=(A+B\theta)G=W F(x)F(y)(a+b_x L(x)+b_y L(y))=\frac{C}{\pi}.
$$
这里 $a=A+B\theta W/W,\ b_x=B\theta x/g(x),\ b_y=B\theta y/g(y)$。取两条配方的斜率 $\ell_+=u,\ \ell_-=-u$，并令
$$
\lambda_+=\frac{b_y-b_x/u}{2},\qquad
\lambda_-=\frac{b_y+b_x/u}{2},\qquad
h_-=\frac{a-\lambda_+h_+}{\lambda_-}.
$$
则 $\mathcal S$ 正好是 (3) 的两个左端分别乘以 $W\lambda_\pm/\pi$ 后的和。

第一条给出 $L(y)=uL(x)-h_+$。在实数情形 $u>0$，(3) 左边为实数，右边为纯虚数，所以双方必为零。共轭参数的五行 I1、II10–II12、III5 则直接用级数界检查
$$
\pi^2N_+|F(x)F(y)(L(y)-uL(x)+h_+)|^2<4q^2|u|.
$$
由 (3) 知 $|k_+|<1$。

于是只剩第二条。若对某个正整数 $b_*$ 有
$$
b_*^2 q^2 W^2(b_x+u b_y)^2=N_-C^2 u, \tag{4}
$$
则 (3) 给出 $\pi\mathcal S/C\in b_*^{-1}\mathbb Z$。检查 $|\pi\mathcal S/C-1|<1/(2b_*)$ 即可确定其值为 $1$。实数情形的 $u>0$ 也直接由 (4) 和 $u\ne0$ 得出。

**如何试出次数。** 第一条若给出 $k_+=0$，则 $\alpha_+\omega_y$ 与 $\omega_x$ 在同一个周期格中共线，其比值为有理数 $m$。由 (4) 又可得到另一个有理数。于是可先试分母较小的 $m$ 和 $N_+$，用
$$
u=\frac{m^2}{N_+}\frac{F(x)^2}{F(y)^2},\qquad
\frac{N_-}{b_*^2}=\frac{q^2W^2}{C^2}\frac{(b_x+u b_y)^2}{u}
$$
估计 $N_-,b_*$。这一步只用来找候选，验证时无需假设两个周期共线。

固定 $N_+,N_-$ 和 $b_*$ 后，(4) 就是关于 $u$ 的二次方程。 对每个非零候选根，从 (2) 第一式的无穷远展开恢复第一条映射的分母，从分母的次高项读出 $S$ 及 $h_+$，再用上式算 $h_-$。两条映射最终都按 (2) 清分母检验。具体递推和 57 组三元数见[计算附录](sun_pairing_I_V_check_zh.md)。

## 手算一例，I5

[第 197 条](sun_register_bc_zh.md)为
$$
\boxed{\sum_{n\ge0}(6n+1)\binom{2n}n^2\frac{T_n(8,-2)}{256^n}
=\frac{2\sqrt{8+6\sqrt2}}{\pi}.}
$$
在 Brafman 乘积中取 $z=16/256$，
$$
\delta=z\sqrt{8^2+8},\qquad R=\sqrt{1-16z+\delta^2},\qquad
x=\frac{1-R-\delta}2,\quad y=\frac{1-R+\delta}2.
$$
此处 $\delta=R=3\sqrt2/8$，故 $x=1/2-3\sqrt2/8,\ y=1/2$。直接求导得
$$
\mathcal S=F(x)F(y)\{1+8\sqrt2[L(x)+L(y)]\}.
$$
取 $(N_+,N_-,b_*)=(2,2,1)$。此时 (4) 为 $(u-\sqrt2)(u-1/\sqrt2)=0$，取 $u=\sqrt2$。两条曲线为
$$
D_y=X^3-\tfrac14 X,\qquad
D_x=X^3-\tfrac{11}{32}X-\tfrac{7\sqrt2}{128}.
$$
求二次有理函数 $f=X+c/(X-a)$。在 (2) 第一式比较 $X$ 项和常数项，分别得到
$$
5c=-\tfrac14+\tfrac{11r^2}{32},\qquad
7ca=\tfrac{7\sqrt2\,r^3}{128}.
$$
故 $r_\pm=\pm 2\sqrt2$ 时可取
$$
T_\pm=X\mp\tfrac12,\qquad f_\pm=X+\frac1{2(X\mp1/2)}.
$$
直接代入 (2) 可验两式，此时 $S_\pm=\pm1/2$，故 $h_\pm=\mp1/8$。第一条配方给出 $L(y)=\sqrt2L(x)+1/8$，第二条的系数为 $\lambda_-=4(1+\sqrt2)$，于是 $\pi\mathcal S/(2\sqrt{8+6\sqrt2})$ 为整数。

只用前十项就能选定整数。前十项之和在 $2.58$ 与 $2.59$ 之间，余项绝对值小于 $\sum_{n\ge10}(6n+1)(27/50)^n<1/3$，因为 $\sqrt{72}/16<27/50$。从而 $2<\mathcal S<3$。右端也在这个区间，整数只能是 $1$。

## 一次求值还能带出哪些式子

同一对配方同时给出一次权重与导数消元公式。若 $G$ 还有三项式参数 $b$，记
$$
(w_D,X_D,Y_D)=\left(\frac{DW}W,\frac{Dx}{g(x)},\frac{Dy}{g(y)}\right),
\qquad D=\theta,\partial_b .
$$
代入 $L(y)=uL(x)-h_+$ 就有
$$
\begin{aligned}
\partial_bG&=jG+l\theta G,\\
l&=\frac{X_{\partial_b}+uY_{\partial_b}}{X_\theta+uY_\theta},\qquad
j=w_{\partial_b}-lw_\theta-h_+(Y_{\partial_b}-lY_\theta).
\end{aligned}
$$
这里先对邻域中的乘积公式求导，最后只在给定点使用配方。例如 I5 给出 $j=1/24-\sqrt2/48,\ l=1/4-\sqrt2/8$。

在四卷中，用这两种输出可接到以下 **179 个位置**，包括本来已经有证明的主式。再加上第 466 条的替代式，共有 180 个求值。变体仍需用所链文稿中的换元或权重约化。

| 直接或间接应用 | 数目 | 后续步骤 |
|---|---:|---|
| [I1–V1](sun_periods_zh.md) 和 [I5、II13、II14](sun_primed_S_zh.md) | 54 | 直接用两条配方 |
| [I–V 型带撇及高次式](sun_primed_S_list_zh.md) | 78 | 用有理微分把和归到 $G,\theta G,\partial_b G$ |
| [早期 (3.1)–(3.29) 与九条带撇式](sun_early_franel_zh.md) | 38 | 用 I3、IV 型及辅助点 A、B |
| [另外九条 $W_n$](sun_W_2020_zh.md) | 9 | 用 IV 型及辅助点 C |
| [第 466 条的同核替代式](sun_III13_prime_history_zh.md) | 另计 1 条 | 用 III13 和 $\partial_bG$，保留原式的反证 |
