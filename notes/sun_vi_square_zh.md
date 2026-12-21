# 孙智伟三条三项式立方级数的配平方证明

记
$$
T_n(b,c)=[X^n](X^2+bX+c)^n,\qquad
S=\sum_{n\ge0}(An+B)\frac{T_n(b,d^2)^3}{M^n}.
$$
采用[孙智伟清单第 29 页](https://arxiv.org/pdf/1102.5649v47#page=29)的编号。我们证明
$$
\begin{array}{c|rrr|rr|l}
 &b&d&M&A&B&\pi S\\ \hline
\mathrm{VI1}&10&11&55296&66&17&540\sqrt2/11\\
\mathrm{VI2}&22&21&(-80)^3&126&31&880\sqrt5/21\\
\mathrm{VI3}&62&95&(-288)^3&3990&1147&
432(195\sqrt{14}+94\sqrt2)/95
\end{array}
$$

Khai-Hoan Nguyen-Dang 的预印本 [*Three cubic trinomial series for $1/\pi$*](https://hexagonmath.org/pdf/2610.00644v1) 已给出三条证明。下面沿用该文第 2 节的双积分及第 6、7 节的参数点，并在此重推所需换元。随后把根号下的多项式化为关于一个变量的三次式，寻找使它成为常数乘平方的有理曲线。沿这些曲线构造散度，右端常数就由边界积分给出。全程只需代数运算和实积分。

## 从三个角降到两个变量

取
$$
h=\frac{\varepsilon b}{2d},\qquad w=\frac{(\varepsilon 2d)^3}{M},
\qquad
G(h,w)=\sum_{n\ge0}T_n(h,1/4)^3w^n.
$$
由齐次性，$S=(Aw\partial_w+B)G(h,w)$，其中求导时固定 $h$。用
$$
T_n(h,1/4)=\frac1\pi\int_0^\pi(h+\cos\theta)^n\,d\theta
$$
展开三次方，求几何级数，得
$$
G=\frac1{\pi^3}\int_{[0,\pi]^3}
\frac{d\theta_1\,d\theta_2\,d\theta_3}
{1-w\prod_{j=1}^3(h+\cos\theta_j)}.
$$
三例的 $|w|(1+|h|)^3$ 分别为 $16/27,64/125,343/512$，故求和与求导在所取点附近均可交换。

先积去第三个角。设 $X_1,X_2$ 是其余两个角的余弦，$D_\pm=1-w(h\pm1)(h+X_1)(h+X_2)$，则被积函数变成 $(D_+D_-)^{-1/2}$。为了将两个因子分开，令
$$
w=\frac{z}{(h^2-1)(1+hz)},\qquad
X_1=\frac{z+1-2u}{1+z(1-2u)},\qquad
X_2=\frac{z+1-2v}{1+z(1-2v)}.
$$
写 $J(y)=1+z(1-2y)$，直接展开得
$$
\begin{aligned}
J(u)J(v)D_-&=\frac{(1+z)(1-z^2)}{1+hz}(1-suv),\\
J(u)J(v)D_+&=\frac{(1-z)(1-z^2)}{1+hz}(1-t(1-u)(1-v)),\\
s&=\frac{4z(1+hz)}{(1+h)(1+z)^2},\qquad
t=-\frac{4z(1+hz)}{(1-h)(1-z)^2}.
\end{aligned}
$$
由 $d\theta_1=\sqrt{1-z^2}\,du/(J(u)\sqrt{u(1-u)})$ 及第二个角的相同公式，
$$
G=\frac{R}{\pi^2}\int_0^1\!\!\int_0^1
\frac{dv\,du}
{\sqrt{u(1-u)v(1-v)(1-suv)(1-t(1-u)(1-v))}},
\qquad R=\frac{1+hz}{\sqrt{1-z^2}}.
$$
同时以 $1-u,1-v$ 代替 $u,v$ 可交换 $s,t$。第二例作此交换，包括求导时也按交换后的次序。所用数值为
$$
\begin{array}{c|rrrrr}
 &\varepsilon&z&s&t&R\\\hline
\mathrm{VI1}&1&-1/7&-1/2&3/4&6\sqrt3/11\\
\mathrm{VI2}&1&1/9&-5/4&1/4&10\sqrt5/21\\
\mathrm{VI3}&-1&-7/25&-7/2&9/16&108/95
\end{array}
$$

关键的下一步是把 $v=0$ 送到无穷远。令
$$
x=(1-t+tu)\frac{1-v}{v},\quad
P=u(1-u),\quad L=(1-su)(1-t+tu),\quad
Z=\sqrt{P x(x+1)(x+L)}.
$$
这样 $G=R\pi^{-2}\int_0^1\int_0^\infty dx\,du/Z$。因 $L$ 在整个区间上有正下界，在所取参数的邻域中可以在积分号下求导。令 $\theta=z(1+hz)\partial_z=w\partial_w$，则
$$
S=\frac R{\pi^2}\int_0^1\!\!\int_0^\infty
\left(C+\frac{E}{2(x+L)}\right)\frac{dx\,du}{Z},
\qquad C=B+A\frac{\theta R}{R},\qquad E=-A\theta L.
\tag{1}
$$
代入上表得到
$$
\begin{array}{c|ccc}
 &L&C&E\\ \hline
\mathrm{VI1}&(u+2)(3u+1)/8&14&-3(5u-3)(6u+7)/2\\
\mathrm{VI2}&(u+3)(5u+4)/16&40&-3(6u-1)(10u+19)/2\\
\mathrm{VI3}&(7u+2)(9u+7)/32&1882&-21(65u-9)(126u+67)/8
\end{array}
$$

## 用配平方构造散度

固定 $u$，在三次式 $x(x+1)(x+L)$ 上寻找 $x=r(u)$，使
$$
\boxed{P r(r+1)(r+L)=-\delta(PH)^2}
\qquad(\delta>0\text{ 为常数}).
\tag{2}
$$
三例都可取 $r<0$ 于 $0<u<1$，故分母 $x-r$ 在积分域内部处处为正。为解释这个选择，令
$$
\beta=\frac{PHr'}{r(r+1)},\quad
U_r=\frac{PH}{x-r},\qquad V_r=\frac{\beta x(x+1)}{x-r},
$$
其中撇号表示对 $u$ 求导。计算 $Z[\partial_u(U_r/Z)+\partial_x(V_r/Z)]$。在 $x=r$ 的二阶极点因 $\beta r(r+1)=PHr'$ 抵消，一阶极点的系数为
$$
(PH)'-\frac{PH}{2}\frac{d}{du}\log\left|P r(r+1)(r+L)\right|.
$$
这正是要求 (2) 的原因。$x=0,-1$ 处没有极点，只需取无穷远处的值以及 $x=-L$ 处的留数，便得到
$$
2Z\left[\partial_u\frac{U_r}{Z}+\partial_x\frac{V_r}{Z}\right]
=-\beta+\frac{PH L'+\beta L(L-1)}{(L+r)(x+L)}.
\tag{3}
$$
这是有理函数恒等式，个别因子为零时先约分。

将若干这样的向量相加，再补上一项 $(PK,0)$，即令
$$
U=P\left(K+\sum_j\frac{k_j H_j}{x-r_j}\right),
\qquad V=x(x+1)\sum_j\frac{k_j\beta_j}{x-r_j}.
$$
由 (3)，要使
$$
\partial_u(U/Z)+\partial_x(V/Z)
=\frac1Z\left(C+\frac{E}{2(x+L)}\right),
\tag{4}
$$
只需解关于 $K$ 和 $k_j$ 的两条线性等式
$$
\begin{aligned}
P'K+2PK'-\sum_j k_j\beta_j&=2C,\\
-PK L'+\sum_j k_j\frac{PH_jL'+\beta_j L(L-1)}{L+r_j}&=E .
\end{aligned}
\tag{5}
$$
下面给出完整数据。每一行可代回 (2)，按每组相加可直接核对 (5)。

**VI1** 取 $K=-32$。
$$
\begin{array}{c|c|r|r|c}
r&H&k&\delta&\beta\\\hline
-3u/2&3u-2&45/2&3/32&2(u-1)\\
-(u+2)/2&u+2&15/2&3/32&2(u-1)\\
-(u+1)^2/4&(u+1)(u+3)&1/2&1/128&8u
\end{array}
$$

**VI2** 取 $K=30$。
$$
\begin{array}{c|c|r|r|c}
r&H&k&\delta&\beta\\\hline
-u(u+3)/4&(u+3)(u+4)&-11/2&1/256&4(2u+3)\\
-(u+2)^2/4&(u+2)(u+4)&-2&1/256&8(u-1)
\end{array}
$$
例如第一行有 $r+1=(1-u)(u+4)/4$ 和 $r+L=(u+3)(u+4)/16$，乘以 $Pr$ 就得到所需的负平方。

**VI3** 取 $K=-1320-376/(u+1)$。
$$
\begin{array}{c|c|r|r|c}
r&H&k&\delta&\beta\\\hline
-9u/2&9u-2&4095/2&63/128&2(u-1)\\
-(7u+2)/2&7u+2&1365/2&63/128&2(u-1)\\
r_*&H_*&47/8&1/8192&-32u(3u+5)(5u+1)/(u+1)^2
\end{array}
$$
这里
$$
r_*=\frac{(u-1)(3u+1)^2(9u+7)}{16(u+1)^2},\qquad
H_*=\frac{(3u+1)(5u+1)(9u+7)(9u^2+2u-3)}{(u+1)^3}.
$$
最后一条曲线可以从因子配对找出。设 $F=(u-1)(u+7/9)$，取一次式 $a=u+c$，令 $r=4Fa^2/(F-a^2)^2$。这样 $1+r$ 自动为平方。为使 $r+L$ 含因子 $u$，置 $r(0)+L(0)=0$，得到 $c=\pm1/3,\pm7/3$。其中 $c=1/3$ 给出 $r_*$，并且
$$
1+r_*=\frac{(9u^2+2u-3)^2}{16(u+1)^2},\qquad
L+r_*=\frac{u(5u+1)^2(9u+7)}{32(u+1)^2}.
$$
两个因子中的平方和 $P r_*$ 一起给出 (2)。在 (5) 中给 $K$ 加入 $1/(u+1)$ 项恰能消去这条曲线带来的额外极点。

## 边界积分

对固定的 $0<u<1$，$V/Z$ 在 $x=0$ 与 $x=\infty$ 分别为 $O(\sqrt x)$ 和 $O(x^{-1/2})$。令
$$
\Phi(u)=\frac1\pi\int_0^\infty\frac{U}{Z}\,dx.
$$
先把 (4) 在 $x$ 上积分，再在 $\eta\le u\le1-\eta$ 上积分。该闭区间上 $U/Z$ 及其 $u$ 导数在 $x=0,\infty$ 分别受常数倍的 $x^{-1/2}, x^{-3/2}$ 控制。令 $\eta\downarrow0$，由 (1) 的绝对收敛性，
$$
\pi S=R\big[\Phi(1^-)-\Phi(0^+)\big].
\tag{6}
$$

在端点 $e=0,1$，$PK$ 和 $r_j(e)<0$ 的各项因含 $\sqrt P$ 而趋于零。若 $r_j(e)=0$，表中的零点均为单零点，记 $c_e=|r_j'(e)|$。令 $a=-r_j(u)>0$，代入 $x=ay$，该项对 $\Phi$ 的贡献为
$$
\frac{k_jH_j}{\pi}\sqrt{\frac P a}
\int_0^\infty\frac{dy}{(1+y)\sqrt{y(1+ay)(L+ay)}}
\ \longrightarrow\
\frac{k_j H_j(e)}{\sqrt{c_e L(e)}}.
\tag{7}
$$
这里用到了 $P/a\to1/c_e$ 和 $\int_0^\infty dy/((1+y)\sqrt y)=\pi$。后一积分的被积函数乘一个固定常数也给出支配函数。

每组第一行在 $u=0$ 贡献一次，只有 VI3 的最后一行还在 $u=1$ 贡献一次。逐项代入 (7) 得
$$
\begin{array}{c|cc}
&\Phi(0^+)&\Phi(1^-)\\\hline
\mathrm{VI1}&\dfrac{(45/2)(-2)}{\sqrt{(3/2)(1/4)}}=-30\sqrt6&0\\[6pt]
\mathrm{VI2}&\dfrac{(-11/2)12}{\sqrt{(3/4)(3/4)}}=-88&0\\[6pt]
\mathrm{VI3}&\dfrac{(4095/2)(-2)}{\sqrt{(9/2)(7/16)}}=-780\sqrt{14}
&\dfrac{(47/8)384}{\sqrt{4(9/2)}}=376\sqrt2
\end{array}
$$
最后乘上各自的 $R$，(6) 即给出开头三式。特别地，VI3 右端的两种根式分别来自两个不同的端点。

[附带的 SymPy 脚本](sun_vi_square.py) 对换元、配平方、两条线性等式、原始二元散度以及端点常数做精确核验，末尾另以三项式递推核对数值。
