# 配平方与系数提取

[公式索引](../README.md) · [区间核验](../check_sums.py)

## 从最快的二次例子看起

[SQQ01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ01) 中出现的 $3363$ 来自 $(1+\sqrt2)^{10}=3363+2378\sqrt2$。令
$$
u=\frac{\sqrt2-1}{2},\quad U=1-t^2,\quad
P=\frac{1+t}{t(1-t)},\qquad R=\frac{(1-t)^2}{t(1+t)}.
$$
只需展开下面这个平方
$$
\begin{aligned}
H(t,y)&=U(1-uP y^2+uR y^{-3}),\\
H(t,1)&=-\frac{5\sqrt2-7}{2}\left(1-(3+2\sqrt2)t\right)^2.
\end{aligned}
$$
$y$ 的常数项先给出方向 $(3,2)$。由于 $P^3R^2=U/t^5$，两步后才得到关于 $t^2$ 的整数幂，所以取 $(A,B)=(6,4)$。由 $P^6R^4=U^2/t^{10}$ 得 $M=5,X=2$。下文的比值公式给出
$$
q=\frac{5^5}{2^{12}3^3}(\sqrt2-1)^{10}
=\frac{5^5(3363-2378\sqrt2)}{2^{12}3^3}.
$$
利用同一平方求导后提取系数，得到表中的八次权重。

## 在一条曲线上配平方

设 $D$ 是积分环面附近选定的平方根，$F$ 为有理函数。在曲线 $G=0$ 上若有
$$
D^2=-hF^2,\qquad h>0,
$$
则每个交点上 $F/D=\pm i/\sqrt h$。考虑
$$
T=\frac1{(2\pi i)^2}\iint d\left(\frac{2F}{D}\frac{dG}{G}\right).
\tag{1}
$$
下文的分子都会约去 $G$，故被积二形式在交点处正则。挖去交点附近的小圆盘，令 $\varepsilon$ 是 $G$ 沿局部正向小圆的绕数。由 Stokes 公式和内边界的取向，
$$
T=-\frac{2}{2\pi i}\sum_{G=0}\varepsilon\,\frac FD,\qquad
\pi\sqrt h\,T\in\mathbb Z .
\tag{2}
$$
若在有限覆盖上积分，取所有层的和。曲线相切时可在保持下述严格不等式的范围内扰动闭路使其横截。积分随扰动连续，(2) 的整数结论仍成立。下文以有限阶部分和及严格余项界确定整数。

**闭路的选择。** 记
$$
g(r,i)=\frac{r^r}{i^i(r-i)^{r-i}},\qquad i>0,\qquad 0^0=1.
$$
在割面 $\mathbb C\setminus[1,\infty)$ 上，给定 $\epsilon>0$，可选正向绕零一周的简单闭路，使
$$
\max\left|\frac{(1-x)^r}{x^i}\right|<|g(r,i)|+\epsilon .
\tag{3}
$$
当 $r<0$ 时取半径 $i/(i-r)$ 的圆，$r=0$ 时让半径从下趋于 1。$r\ge i$ 时，代换 $x\mapsto x/(x-1)$ 将指数变成 $i-r$。剩下 $0<r<i$，取 $z=x/(1-x)^{r/i}$ 在零点的逆支，将 $|z|=s$ 拉回，令 $s$ 从下趋于 $|g(r,i)|^{-1/i}$。割线两岸的 $|z|$ 最小值恰为这个临界半径，且无穷远处 $|z|\to\infty$。开圆盘内逆支不会逃出割面，唯一可能的临界点 $i/(i-r)$ 在割线上。故零点的逆支在圆盘内单值解析，得到所需闭路。

## 共同的角矩

令 $x=t^N$，$U=1-x$，$A,B>0$，$\ell=\gcd(A,B)$，$A_0=A/\ell,\ B_0=B/\ell$，$L=A+B$。设
$$
H=U^\epsilon(1-uP(t)y^{B_0}-vR(t)y^{-A_0}),\quad
D=\sqrt H,\qquad P^A R^B=x^{-M}U^X .
$$
这里 $M>0$，$\epsilon$ 取 $0$ 或 $1$。函数 $P,R$ 在积分闭路上处处有限且非零。让 $t$ 走 (3) 中 $x$ 闭路的全逆像，取
$$
|y|^{A_0+B_0}=\frac{A|vR|}{B|uP|}.
$$
两项 $|uPy^{B_0}|$ 与 $|vRy^{-A_0}|$ 之和的 $L$ 次方为
$$
\frac{L^L|u^Av^B|}{A^AB^B}\left|\frac{U^X}{x^M}\right|.
$$
故只要
$$
q=(-1)^M\frac{L^Lu^Av^B}{A^AB^B}g(X,M),\qquad |q|<1,
\tag{4}
$$
就可令此和严格小于 1。$D$ 取 $U^{\epsilon/2}$ 乘以二项展开的解析支。

在 $G=0$ 上配出 $H=-hF^2$，其中 $h>0$。对 (1) 中的原函数求导，得到
$$
T=\operatorname{CT}\frac{J}{H^{3/2}},\qquad
J=\frac{ty}{G}\big[2H(F_tG_y-F_yG_t)-F(H_tG_y-H_yG_t)\big].
\tag{5}
$$
取向为先 $t$ 后 $y$。由配平方，分子沿 $G=0$ 消失。程序把 $G$ 约尽，再提取系数。$H^{-3/2}$ 的两项展开用指标 $i,j$，若 $J$ 的一项含 $y^r$，则 $B_0i-A_0j=-r$。按模 $(A,B)$ 的各方向，所有贡献可写成 $(An+i,Bn+j)$。

具体地，把 $[y^r]J$ 乘以 $P^iR^j$，拆成若干 $c\,t^p U^s$。对每个固定的 $i,j$，可以将 $t$ 闭路缩小后在零点提取系数。这里先按一致绝对收敛的二项式展开，剩下的因子只在 $t=0$ 或 $t^N=1$ 可能有极点，后者位于割线上。只有 $N\mid p$ 有贡献。置 $z=-p/N,\ g_0=s-\epsilon$，所得角矩为
$$
c\,u^{An+i}v^{Bn+j}
\frac{(3/2)_{Ln+i+j}}{(An+i)!(Bn+j)!}
\frac{(\epsilon/2-Xn-g_0)_{Mn+z}}{(Mn+z)!}.
\tag{6}
$$
若 $An+i,Bn+j,Mn+z$ 有负数，原始角矩为零。$t$ 走全逆像时采用 $dt/t$，故此处没有额外的 $N$。

## 二次组与两条四重覆盖

[quadratic.json](quadratic.json) 以数对 $[a,b]$ 表示 $a+b\sqrt d$，其中 $d$ 为 radicand，degree 给出 $N$。写 $D_1=1-t$，$E=(1-t^N)/(1-t)$。exponents 的两行各给出形如 $t^aD_1^bE^c$ 的 $P,R$，F_powers 的三元组给出同形单项式，再乘以 $1+F_{\rm linear}t+F_{\rm quadratic}t^2$ 即得 $F$。取 $G=y-1$。以 $\theta=t\partial_t$ 记导数，令
$$
\mathcal J(W)=2W\theta F-F\theta W .
$$
由 $J(H(t,1))=0$ 可直接相除得到
$$
J=\mathcal J(-uU^\epsilon P)\sum_{r=1}^{B_0}y^r-
\mathcal J(-vU^\epsilon R)\sum_{r=1-A_0}^0y^r .
$$
对每个 $r$，在 $[-1,A_0+B_0-2]$ 内取唯一满足 $A_0w_0\equiv r\bmod(A_0+B_0)$ 的整数。然后依次取
$$
w=w_0+k(A_0+B_0),\quad 0\le k<\ell,\qquad
i=\frac{A_0w-r}{A_0+B_0},\quad
j=\frac{B_0w+r}{A_0+B_0}.
$$
$w=-1$ 时补入的 $(-1,0)$ 对应零项。这样每个允许的指标恰好出现一次。

[SQR09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR09)、[SQR13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR13) 同样用 $G=y-1$，取 $N=A=B=4,\ X=8,\ \epsilon=0$。共同的 $u=1/12$，$P=t^{-2}(1+t)^2(1+t^2)^2$，$h=1/12$。下面两行分别满足 $1-uP-vR=-F^2/12$。

| 编号 | $M$ | $v$ | $R$ | $F$ |
|---|---:|---:|---|---|
| R09 | 3 | $-1/3$ | $(1-t)^2/t$ | $(t^3+t^2+t-1)/t$ |
| R13 | 1 | $-1$ | $t(1-t)^2$ | $(t^3-5t^2+t+1)/t$ |

## 有理曲线上的配平方

其余五条直接有理式和八条低阶原式使用 $N=1,\epsilon=1,\ell=1$。[rational.json](rational.json) 的 core 依次为
$$
(a,b,c,d,\epsilon,u,v,A,B,M,X),\qquad
P=x^a U^b,\quad R=x^cU^d.
$$
取 $G=V(x)y-W(x)$，其中 $W,V$ 的升幂系数见字段 R、T，低阶原式在 parent 中使用 R、S。把 $y=W/V$ 代入 $H$，对 $-H(x,W/V)$ 的分子与分母做有理多项式分解，即得 $h f^2$。

为消去 $W,V$ 带来的额外极点，令 $l=\lceil A/2\rceil,\ k=\lceil B/2\rceil$，取多项式 $B_1,B_2$ 使 $B_1V^{l+k}+B_2 W^{l+k}=1$，再置
$$
F=fW^l V^k(B_1 y^{-l}+B_2 y^k).
$$
沿 $G=0$ 有 $F=f$。若 $V=1$ 可直接取 $B_1=1,B_2=0$。代码检查 (5) 约分后剩下的分母仅含 $x,y,1-x$。

对 $[y^r]J$ 中的每个 $c\,x^pU^s$，由 $Bi-Aj=-r$ 取一组解，沿 $(A,B)$ 平移到 $i,j,z=-ai-cj-p$ 首次全部非负的位置。此时 (6) 中的 $g_0=bi+dj+s-1$。若 shift 中第 $m$ 条角矩的系数为 $\eta$，就将其写成 $(1-\eta)T_m(n)+\eta T_m(n-1)$。因 $T_m(-1)=0$，总和不变。编号从零开始，具体排序由程序中的 curve 和 mons 给出。

## 从角矩得到权重

令 $\eta=1/2$ 当 $\epsilon=1$，令 $\eta=0$ 当 $\epsilon=0$。本节的 $\epsilon=0$ 各式都有 $X>M$。取基准项
$$
b_n=u^{An}v^{Bn}\frac{(1/2)_{Ln}}{(An)!(Bn)!}
\frac{(\eta-Xn)_{Mn}}{(Mn)!}.
$$
将 $b_{n+1}/b_n$ 分解成首一的一次因子并约分得到 $q$ 及参数。将小于 1 的下参数 $\beta$ 提至 $1+\beta$ 时，由 $(\beta)_n/(1+\beta)_n=\beta/(n+\beta)$，权重需乘 $(n+\beta)/\beta$。三个 $1$ 保持原位。对 $\epsilon=1$，角矩 (6) 除以 $b_n$ 得
$$
2cu^iv^j
\frac{(Ln+1/2)_{i+j+1}}{(An+1)_i(Bn+1)_j}
\frac{((M-X)n+1/2)_{z-g_0}}
{(1/2-Xn)_{-g_0}(Mn+1)_z}.
\tag{7}
$$
对 $\epsilon=0$，用 $(-1)^{Mn+z}\binom{Xn+g_0}{Mn+z}$ 表示 (6) 的最后一商，故 (7) 的最后一商改成
$$
(-1)^z\frac{(Xn+1)_{g_0}}{((X-M)n+1)_{g_0-z}(Mn+1)_z}.
$$
负移位按 $(a)_{-m}=1/(a-m)_m$ 处理。将以上有理函数相加并通分，逐项比较分子系数，再用原始角矩核对所有可能涉及负指标或零分母的初值。这就是 [rational.py](rational.py) 与 [quadratic.py](quadratic.py) 中对多项式的精确核验。

记表中求和式为 $S$。直接有理式和低阶原式给出 $S=\mathrm{scale}\cdot T$，二次式给出 $S=\mathrm{branch}\cdot C_{\rm numerator}T/2$。表示 $T$ 的常数项为实数。对 $S$ 的前 $m$ 项和 $s_m$，记去掉 $P(m)$ 后的第 $m$ 项为 $t_m$。所有上参数均小于 1，下参数至少为 1。若 $r=|q|(1+1/m)^{\deg P}<1$，则
$$
|S-s_m|\le\frac{|t_m|}{1-r}\sum_j|[n^j]P|m^j .
$$
用这个有理区间和 $3<\pi<22/7$，程序验证 $S>0$ 以及 $1<\pi\sqrt h\,|T|<3$。由 (2)，中间的数只能是 2，右端常数随即确定。

## 合并相邻项的八条派生式

设原式的全体上下参数分别为 $\mathcal A,\mathcal D$，其中 $\mathcal D$ 包含三个 1。记原比值为 $q_0$，原权重为 $P$。用倍乘公式
$$
(a)_{2n}=4^n(a/2)_n((a+1)/2)_n
$$
将两组参数各自替换成 $a/2,(a+1)/2$，所得下参数组记作 $\mathcal D'$。保留三个 1 并将小于 1 的下参数都加 1。原式第 $2n,2n+1$ 项相加，新的比值是 $q_0^2$，权重为
$$
\prod_{\substack{b\in\mathcal D'\\b<1}}\frac{n+b}{b}
\left(P(2n)+q_0P(2n+1)
\frac{\prod_{a\in\mathcal A}(2n+a)}{\prod_{b\in\mathcal D}(2n+b)}\right).
$$
前面的乘积消去全部分母。若原阶数为 $r$、原次数为 $r-2$，则次数恰为 $2r-2$，因为最高项含非零因子 $1+q_0$。最后把权重和右端同时除以多项式的有理公因子 content。合并后的参数模 1 具有 $1/2$ 平移对称性，所以这八条与直接配平方式分开列出。
