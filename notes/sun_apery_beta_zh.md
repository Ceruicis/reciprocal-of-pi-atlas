# Apéry 数与孙智伟猜想 8.1 的前两部分

[孙智伟《New series for powers of π and related congruences》](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=59)第 1331 页的猜想 8.1 用到 $\zeta(2)$ 对应的 Apéry 数和广义中心三项式系数。记
$$
 \beta_n=\sum_{k=0}^n\binom nk^2\binom{n+k}k,\qquad
 T_n=[X^n](X^2+52X+1)^n,\qquad R_n=\frac{T_n}{900^n},
$$
$$
 S_n=\sum_{k=0}^{n-1}(145k+9)\beta_kR_k.
$$

**定理。** 对每个正整数 $n$ 和每个素数 $p>5$，有
$$
 \boxed{\displaystyle\sum_{k=0}^\infty
 (145k+9)\frac{\beta_k T_k}{900^k}=\frac{285}{\pi}.}\tag{8.1}
$$
$$
 \frac{900^{n-1}}{n}S_n\in\mathbb Z_{>0},\tag{8.2}
$$
$$
 S_p\equiv \frac p5\left(133\left(\frac{-1}{p}\right)-88\right)
 \pmod {p^2},\tag{8.3}
$$
$$
 \frac{S_{pn}-p S_n}{(pn)^2}\in\mathbb Z_p
 \qquad\text{若 }p\equiv1\pmod4.\tag{8.4}
$$

四式共用一个有理函数。沿闭路积分时，它的一个极点穿过积分圆，给出 $285$。在原点取系数时，同一个函数把有限和化成两个边界项。把边界项再分成两组，便能读出 (8.3) 的两个常数。

**变成角平均。** 令 $F(u)=\sum_{n\ge0}\beta_nu^n$。用 $\operatorname{CT}$ 表示常数项，则
$$
 \beta_n=\operatorname{CT}_{X,Z}
 \left(\frac{(1+X)(1+Z)(1+X+Z)}{XZ}\right)^n.
$$
把 $(1+X+Z)^n$ 展为 $\sum_k\binom nk(1+X)^k Z^{n-k}$，先取 $Z$ 再取 $X$ 的常数项即得。所有系数非负，故在 $X=Z=1$ 处取值可得 $\beta_n\le12^n$。令
$$
 a=\frac{50}{900}=\frac1{18},\qquad b=\frac{54}{900}=\frac3{50},
 \qquad D=(u-a)(u-b).
$$
由于 $R_n$ 是 $((52+2\cos\theta)/900)^n$ 在 $[0,\pi]$ 上的平均值，且 $12b<1$，可以逐项积分。令 $u=(52+2\cos\theta)/900$，则 $d\theta=-du/\sqrt{-D}$，从而
$$
 \pi S_\infty=\int_a^b\frac{9F(u)+145uF'(u)}{\sqrt{-D}}\,du .
 \tag{1}
$$

## 把加权周期写成一个导数

几何级数中关于 $Z$ 的部分可用下式消去
$$
 \operatorname{CT}_Z\frac1{1-t(A+Z+B/Z)}
 =\sum_{m\ge0}\binom{2m}{m}\frac{B^m t^{2m}}{(1-tA)^{2m+1}}
 =\frac1{\sqrt{(1-tA)^2-4t^2B}}.
$$
取 $A=X+2,\ B=X+1,\ t=u(1+X)/X$，得到
$$
 F(u)=\operatorname{CT}_X W^{-1/2},\qquad
 W=\left(1-u\frac{(1+X)(X+2)}X\right)^2-
       4u^2\frac{(1+X)^3}{X^2}.
$$
在 $|X|=1$、$0\le u\le b$ 上，$b(6+4\sqrt2)<1$ 保证 $W$ 不为零。取 $u=0$ 时等于 $1$ 的平方根。令 $z=1/X,\ x=-u(1+z),\ Y=-uz\sqrt W$，则
$$
 Y^2=Q(x,u)=\big((1+u)x+u\big)^2+4x^2(x+u),
 \qquad F(u)=\frac1{2\pi i}\oint_{\Gamma_u}\frac{dx}{Y},\tag{2}
$$
其中 $\Gamma_u$ 沿 $|x+u|=u$ 逆时针一周，$Y(0,u)=u$。若 $x=x(t,u)$ 参数化此圆，则
$$
 \partial_u(f(x,u)x_t)=f_u(x,u)x_t+\partial_t(f(x,u)x_u).
$$
末项环积分为零，故闭路上无极点时，求导只需对被积函数取偏导。

**两条配平方曲线。** 设
$$
 \begin{aligned}
 P&=3125u^3-625u^2+43u-1,\qquad r=-1/16,\qquad s=-P/(18u-1),\\
 K_r&=\frac{15D}{16},\qquad
 K_s=\frac{(50u-3)(49375u^4-13550u^3+1374u^2-61u+1)}{30(18u-1)}.
 \end{aligned}
$$
代入便有 $DQ(r,u)=K_r^2$ 和 $DQ(s,u)=-K_s^2$。因此在 $x=s$ 上，$K_s/(\sqrt{-D}\,Y)$ 只能取 $\pm1$。这正是下面留数为常数的原因。

**微分恒等式。** 令 $H=(18u-1)x+P$，取
$$
 U=\frac{(50u-3)(604u-23)}4+\frac{225K_r}{x-r}-\frac{285K_s}{x-s},
$$
$$
 \begin{aligned}
 V={}&30\big((3u+1)x+3u\big)+\frac{19}{2H}\Big[(28440u^2-3324u+98)x^2\\
 &\quad +(4375u^3+6055u^2-759u+23)x+5u(875u^2-102u+3)\Big].
 \end{aligned}
$$
直接通分可验
$$
 2(U_u+V_x)-\frac{D'}D U-\frac{(U-145u)Q_u+VQ_x}{Q}=18.\tag{3}
$$
它等价于
$$
 \partial_u\frac{U}{\sqrt{-D}\,Y}+\partial_x\frac{V}{\sqrt{-D}\,Y}
 =\frac1{\sqrt{-D}}\left(\frac9Y+145u\,\partial_u\frac1Y\right).
 \tag{4}
$$
附录给出如何从两条曲线求出 $225$ 和 $-285$。

## 极点只穿过积分圆一次

设 $L=16x+1$。将 $U$ 除以 $900D$ 并整理，得到
$$
 J=\frac{U}{900D}=-\frac{60x}L+\frac{19M}{2H},\qquad
 M=1250u^3-150u^2+5u+(23u-1)x.\tag{5}
$$
在 $a<u<b$ 上，除去极点恰落在圆上的时刻，定义
$$
 I(u)=\frac1{2\pi i}\oint_{\Gamma_u}\frac{U\,dx}{\sqrt{-D}\,Y}.
$$
沿圆积分 (4)，$\partial_x$ 项的积分为零，从而
$$
 I'(u)=\frac{9F(u)+145uF'(u)}{\sqrt{-D}}.
$$
圆与实轴交于 $-2u$ 和 $0$，故 $r$ 始终在圆内。因 $H(x,a)=-25/5832$，$H(x,b)=L/200$，式 (5) 的 $J$ 在两端的圆周附近有界。又 $U/\sqrt{-D}=-900\sqrt{-D}\,J$，所以 $I(a+)=I(b-)=0$。

**唯一的跳跃。** 由
$$
 s'(u)=-\frac{25(15u-1)^2(20u-1)}{(18u-1)^2}<0,
 \qquad s(a+)=+\infty,\qquad s(b)=r,
$$
可知 $s$ 从右向左运动，恰在 $P(u_0)=0$ 时经过 $x=0$，此后留在圆内。

在 $x=0$ 的小邻域内，$Y$ 是非零解析函数。把这段圆弧向圆内稍作绕行，使移动极点一直留在改道后的圆外。改道积分连续，过圆后原积分比它多一个留数。因此
$$
 I(u_0+)-I(u_0-)=-285\,\frac{K_s(u_0)}{\sqrt{-D(u_0)}\,u_0}.
$$
由
$$
 150K_s=(18u-1)(2-25u)+\frac{3950u^2-531u+17}{18u-1}P
$$
得 $K_s(u_0)=(18u_0-1)(2-25u_0)/150>0$。又因 $Q(0,u)=u^2$，有 $K_s(u_0)^2=-D(u_0)u_0^2$，故跳跃恰为 $-285$。分段积分便得
$$
 \pi S_\infty=I(u_0-)-I(a+)+I(b-)-I(u_0+)=285 .
$$
这证明了 (8.1)。

## 有限和只剩两个相邻系数

在 $u=0$ 附近把 (2) 的圆改为固定的小圆 $|x|=\delta<1/16$。事实上，当 $u>0$ 充分小时，$Q=(x+u)^2+O(u^3)$ 在 $\Gamma_u$ 上成立，由 Rouché 定理可知圆内有两个零点。固定小圆也只围住这两个零点，且 $r,s$ 都在外面。沿正实轴比较两圆上的分支，得 $Y(x,0)=x\sqrt{1+4x}$。令
$$
 \ell(u)=\sum_{n\ge0}\ell_nu^n=\operatorname{CT}_x\left(J\frac{x}{Y}\right),
 \qquad \ell_{-1}=0.
$$
先按 $u$ 展开，再取 $x$ 的常数项。由 (5) 得 $\ell_0=0$。

**整系数。** 在 $\mathbb Z((x))[[u]]$ 中，
$$
 \frac{x}{Y}=\sum_{m\ge0}(-1)^m\binom{2m}m
 \frac{(x+u)^m}{(1+u+u/x)^{2m+1}}.
$$
对固定的 $u^n$，第 $m$ 项的 $x$ 次数至少为 $m-n$。又 $L$ 与 $H$ 在 $x=u=0$ 的值为 $1,-1$，故 $2J$ 有整系数。模 $2$ 时只有 $m=0$ 保留，且 $M\equiv(1+u)x+u$，所以
$$
 2J\frac{x}{Y}\equiv\frac{x}{x+(1+u)^3}\pmod2 .
$$
右边的 $x$ 常数项为零，因而 $\ell_n\in\mathbb Z$。

**消项。** 在 $u=0$ 附近任选 $\sqrt{-D}$ 的一个解析分支，把 (4) 沿固定圆积分，利用 $U=900DJ$ 得
$$
 9F+145uF'=900\left(D\ell'+\tfrac12D'\ell\right).
$$
比较系数，得到 $\ell_1=3$ 以及
$$
 (145k+9)\beta_k=3(k+1)\ell_{k+1}-52(2k+1)\ell_k+900k\ell_{k-1}.
 \tag{6}
$$
由 $\sum_{k\ge0}T_kz^k=(1-104z+2700z^2)^{-1/2}$ 得
$$
 900(k+1)R_{k+1}=52(2k+1)R_k-3kR_{k-1}\qquad(R_{-1}=0).
$$
将 (6) 乘 $R_k$，用此递推代换中间项，得
$$
 \begin{aligned}
 (145k+9)\beta_kR_k={}&(k+1)(3\ell_{k+1}R_k-900\ell_kR_{k+1})\\
 &-k(3\ell_kR_{k-1}-900\ell_{k-1}R_k).
 \end{aligned}
$$
从 $k=0$ 加到 $n-1$，即得
$$
 \boxed{\displaystyle\frac{S_n}{n}=3\ell_n R_{n-1}-900\ell_{n-1}R_n.}\tag{7}
$$
乘以 $900^{n-1}$，右边为整数 $3\ell_nT_{n-1}-\ell_{n-1}T_n$。左边显然为正，(8.2) 得证。

## 将一次权重拆成两组有限和

要把 $S_{pn}$ 与 $S_n$ 比较，先把 (5) 中的两个分式分开。它们分别对应以下有限和
$$
 \begin{aligned}
 C_n^+&=\sum_{k=0}^{n-1}\beta_k\big(57k R_{k-1}-(776k+88)R_k\big),\\
 C_n^-&=\sum_{k=0}^{n-1}\beta_k\big((79k+7)R_k-3k R_{k-1}\big).
 \end{aligned}
$$
逐项相加即得 $5S_n=C_n^++19C_n^-$。下面将证明对每个素数 $p>5$，这两个和在 $\mathbb Z_p$ 中分别满足
$$
 C_{pn}^+\equiv p C_n^+,\qquad C_{pn}^-\equiv p\left(\frac{-1}p\right) C_n^-
 \pmod{(pn)^2}.\tag{8}
$$

**分别提取边界项。** 取
$$
 J_0^+=-\frac{300x}L,\qquad J_0^-=\frac{5M}{2H},\qquad
 J_1^+=J_0^++19,\qquad J_1^-=J_0^--1 .
$$
对 $j=0,1$ 都有 $J_j^++19J_j^-=5J$。令
$$
 c_{j,n}^\pm=[x^0u^n]\left(u^jJ_j^\pm\frac{x}Y\right),\qquad j=0,1.
$$
则有
$$
 \boxed{\displaystyle\frac{C_n^\pm}{n}
   =3c_{0,n}^\pm R_{n-1}-900c_{1,n}^\pm R_n.}\tag{9}
$$

**证明。** 在 (4) 左边换用 $U^+=900D J_0^+$，$V^+=150((3u+1)x+3u)$。直接通分可验右边相应变为
$$
 \frac1{\sqrt{-D}}\left(\frac{900-17100u}Y+
      (1200-17100u)u\,\partial_u\frac1Y\right).
$$
重复 (6) 到 (7) 的消项，得到
$$
 \sum_{k=0}^{n-1}\big((900+1200k)\beta_k-17100k\beta_{k-1}\big)R_k
 =n\big(3c_{0,n}^+ R_{n-1}-900c_{0,n-1}^+R_n\big),
$$
其中 $\beta_{-1}=0$。两边同减 $17100n\beta_{n-1}R_n$。右边出现 $c_{1,n}^+=c_{0,n-1}^++19\beta_{n-1}$，左边移位后由
$$
 (900+1200k)R_k-17100(k+1)R_{k+1}=57kR_{k-1}-(776k+88)R_k
$$
得到 $C_n^+$。这就证明了正号一式。用 (7) 的五倍减去它，再除以 $19$，即得负号一式。这里的等式在有理数域中成立。后文直接使用 $J_j^-$ 的显式表达式，因此对 $p=19$ 同样适用。

## 对数微分怎样给出同余

下面用对数微分追踪 (9) 在 $n\mapsto pn$ 下的变化。记
$$
 K=\mathbb Q(\sqrt3,i),\qquad
 \chi_3=\left(\frac3p\right),\qquad
 \varepsilon=\left(\frac{-1}p\right),\qquad d\log f=\frac{df}{f}.
$$
下文的 $\bmod\,pn$ 都指模理想 $pn\mathbb Z_p$，包括 $p\mid n$ 的情形。

**系数引理。** 设二阶微分形式 $\omega$ 可写成有限和
$$
 \omega=\lambda\sum_\nu b_\nu\,d\log f_\nu\wedge d\log g_\nu,\qquad
 b_\nu\in\mathbb Q\cap\mathbb Z_p,\qquad
 \lambda\in\{1,\sqrt3,i,\sqrt{-3}\}.
$$
设 $f_\nu,g_\nu$ 在以下展开环中乘以非零常数后均为单位。取
$$
 c_n=[x^0u^n]\frac{\omega}{d\log x\wedge d\log u}\in\mathbb Q .
$$
若 $p$ 次 Frobenius 满足 $\sigma(\lambda)=\chi\lambda$，则
$$
 c_{pn}\equiv\chi c_n\pmod{pn}.\tag{10}
$$
对一元对数微分及相对于 $d\log u$ 的系数同样成立。

**证明。** 因 $p>5$，可把 $K$ 嵌入 $\mathbb Q_p$ 的有限非分歧扩张。令 $\mathcal O$ 为该扩张的整数环，$\sigma$ 为提升 $a\mapsto a^p$ 的自同构。取
$$
 \mathcal R=\varprojlim_m(\mathcal O/p^m)((x))((u)),\qquad
 \phi\colon (x,u)\longmapsto (x^p,u^p),
$$
并令 $\phi$ 在系数上作用为 $\sigma$。此环模 $p$ 为域，故模 $p$ 非零的元素都是单位。对任一单位 $f$，有 $\phi(f)\equiv f^p\bmod p$，所以
$$
 h_f=\frac1p\log\frac{\phi(f)}{f^p}\in\mathcal R,\qquad
 \frac1p\phi^*(d\log f)=d\log f+dh_f.
$$
将 $f,g$ 对应的两式作外积时，新增项组成全微分
$$
 d\big(h_f\,d\log g-h_g\,d\log f+h_f\,dh_g\big).
$$
对任意 $A,B\in\mathcal R$，$d(A\,d\log x+B\,d\log u)$ 的系数函数为 $xB_x-uA_u$，故其 $x^0u^{pn}$ 项属于 $pn\mathcal O$。由于 $\phi^*$ 把 $d\log x,d\log u$ 各乘以 $p$，比较 $p^{-2}\phi^*\omega$ 与 $\chi\omega$ 的这一项，得到
$$
 \sigma(c_n)\equiv\chi c_{pn}\pmod{pn}.
$$
因 $c_n$ 有理且 $\chi^2=1$，即得 (10)。一元时直接比较 $dh_f$ 的系数即可。

**判别对数微分。** 在有理曲线上，只有单极点且极点均为 $K$ 有理点的一阶形式是各留数乘对数微分之和。在有理参数 $t$ 下，对有限极点 $\alpha$ 减去 $\operatorname{res}_\alpha\,d\log(t-\alpha)$，余式在无穷远至多有一个单极点，故为零。

## 在有理曲面上计算留数

在 $Y^2=Q$ 上令
$$
 v=\frac{Y-((1+u)x+u)}{2x},\qquad
 A=(v-1)x+v,\qquad B=x-v-v^2.
$$
代入得 $u=xB/A$，对 $v$ 求导得 $\partial_v u=-Y/A$。考虑
$$
 \omega_j^\pm=J_j^\pm u^{j-1}\frac{dx\wedge du}Y
 =u^jJ_j^\pm\frac{x}Y\,d\log x\wedge d\log u .
$$
所求的 $c_{j,n}^\pm$ 正是这些形式的系数。换元后
$$
 \omega_0^\pm=-\frac{J_0^\pm}{xB}\,dx\wedge dv,\qquad
 \omega_1^\pm=-\frac{J_1^\pm}{A}\,dx\wedge dv .
$$
在 $K(v)$ 上将 $x$ 视为变量，四个系数都是真分式。因 $u=xB/A$，在 $x=0$ 时 $J_0^\pm=0$，而当 $A=0$ 时 $J_1^-$ 也为零。事实上
$$
 J_1^+=\frac{75}{4L}+\frac14,\qquad
 J_1^-=\frac{500u^2+79ux-61u-3x+2}{2H}.
$$

**留数表。** 记 $\widehat H=A^3H(x,xB/A)$。下表列出全部有限极点，均为单极点。留数按 $d\log(\text{极因子})$ 放在外积左侧的约定计算。
$$
\begin{array}{c|c|l|c}
 &\text{极点}&\text{留数}&\lambda\\\hline
 \omega_0^+& B,\ L &\displaystyle \pm\frac{300\,dv}{16v^2+16v+1} &\sqrt3\\
 \omega_1^+& L &\displaystyle -\frac{75\,dv}{4(15v+1)} &1\\
 & A &\displaystyle \frac{(15v-19)\,dv}{(v-1)(15v+1)} &1\\
 \omega_0^-& B &\displaystyle -\frac{5\,dv}{2(v^2+v+1)} &\sqrt{-3}\\
 \omega_0^-& \widehat H &\displaystyle -\frac{du}{12u w}&\sqrt{-3}\\
 \omega_1^-& \widehat H &\displaystyle -\frac{du}{12w}&i
\end{array}
$$
前四行只需代入一次因子的根。如 $\omega_0^+=300\,dx\wedge dv/(LB)$，在 $B=0$ 处代 $x=v+v^2$ 即得第一行的正号。后两行回到 $(x,u)$，由 $U$ 在 $x=s$ 的主部及 $5J=J_j^++19J_j^-$ 得到，其中
$$
 w=\frac{D Y}{K_s},\qquad w^2=-D.
$$
这也给出 $\widehat H=0$ 的函数域 $K(u,w)$。确实，$x=s(u)$ 上的二次方程不可约，因 $-D$ 非平方。换元在 $xA\ne0$ 处可逆，且 $\widehat H$ 不含 $x$ 或 $A$ 因子，故这条曲线不可约，重数为一。

## 从曲线留数到系数同余

**表中最后一列的含义。** 每行的留数都是 $\lambda$ 乘以若干对数微分的有理线性组合，且有理系数的分母仅含 $2,3,5$。例如令 $\xi_\pm=(-2\pm\sqrt3)/4$，则第一行的形式本身即可写成
$$
 \omega_0^+=\frac{25\sqrt3}{2}\,d\log\frac BL\wedge
 d\log\frac{v-\xi_+}{v-\xi_-}.
$$
第二、三行只需分解有理函数的部分分式。第四行的二次式判别式为 $-3$，相应系数为 $\pm5/(2\sqrt{-3})$。

最后两行的二次曲线 $w^2=-D$ 有有理点 $(a,0)$，取 $t=w/(u-a)$，则
$$
 u=\frac{at^2+b}{1+t^2},\qquad
 \frac{du}{uw}=-\frac{2\,dt}{at^2+b},\qquad \frac{du}{w}=-\frac{2\,dt}{1+t^2}.
$$
因此 $du/(uw)$ 仅在 $u=0$ 上方有两个单极点，留数为 $\pm1/\sqrt{-1/300}$。$du/w$ 仅在无穷远处有两个单极点，留数为 $\pm i$。全部极点均在 $K$ 上分裂，故可用一元判别。

**为何这已足够。** 设二阶形式在 $x$ 上是真分式，有限极点皆单。取一个次数最大的首一不可约极因子 $C\in K(v)[x]$。若该处留数含 $c\,d\log g$，则在 $K(v)[x]/(C)$ 中用次数小于 $\deg_x C$ 的多项式 $G$ 表示 $g$，并减去
$$
 c\,d\log C\wedge d\log G.
$$
这样消去了指定的留数项。新增的极点只来自 $G$ 的因子，次数都更小，且其留数是 $-c$ 乘以相应重数再乘 $d\log C$ 在该曲线上的限制。减去的形式在 $x=\infty$ 的系数仍为 $O(1/x)$。若 $G$ 与 $v$ 有关，其系数中的分母在 $K(v)$ 中是单位。按次数递降，最后得到无有限极点的真分式，必为零。因此表中的每个 $\omega_j^\pm$ 都满足系数引理的分解要求。

这里使用的有理函数均属于 $K(x,v)$。由 $v$ 的定义及$x/Y$ 的整系数展开，$v\in\mathcal R$，又 $u=xB/A$，故 $x,v$ 代数无关。任一非零多项式代入后，用常数清掉系数的分母，得到 $\mathcal R$ 的非零元素。取其系数的最小 $p$ 进赋值 $m$，除以 $p^m$ 后模 $p$ 非零，就成为单位。分子、分母分别处理，即验证了引理对单位的要求。

**两个边界系数。** 由 (9) 中 $c_{j,n}^\pm$ 的定义可知，它们就是系数引理中的 $c_n$，均为有理数。表中 $\sqrt3,\sqrt{-3},1,i$ 的 Frobenius 因子依次是 $\chi_3,\chi_3\varepsilon,1,\varepsilon$，从而
$$
 \begin{aligned}
 c_{0,pn}^+&\equiv\chi_3 c_{0,n}^+,&
 c_{0,pn}^-&\equiv\chi_3\varepsilon c_{0,n}^-,\\
 c_{1,pn}^+&\equiv c_{1,n}^+,&
 c_{1,pn}^-&\equiv\varepsilon c_{1,n}^-
 \end{aligned}\qquad\pmod{pn}.\tag{11}
$$

## 两个算术常数与一般素数的修正项

**三项式系数。** 令 $d=52/900,\ e=1/300$。在有理曲线
$$
 Y_0^2=1-2dz+ez^2,\qquad Y_0(0)=1,
$$
上有 $1/Y_0=\sum_{k\ge0}R_kz^k$。一阶形式 $dz/(zY_0)$ 只在 $z=0$ 上方有单极点，留数 $\pm1$。而 $dz/Y_0$ 只在无穷远有单极点，留数 $\pm1/\sqrt e=\pm10\sqrt3$。用 (10) 的一元情形得到
$$
 R_{pn}\equiv R_n,\qquad R_{pn-1}\equiv\chi_3 R_{n-1}\pmod{pn}.\tag{12}
$$

**合并边界项。** 把 (11)、(12) 代入 (9)，因 $\chi_3^2=1$，得到
$$
 \begin{aligned}
 \frac{C_{pn}^+}{pn}&\equiv
  3c_{0,n}^+ R_{n-1}-900c_{1,n}^+ R_n=\frac{C_n^+}{n},\\
 \frac{C_{pn}^-}{pn}&\equiv
  \varepsilon\big(3c_{0,n}^- R_{n-1}-900c_{1,n}^- R_n\big)
 =\varepsilon\frac{C_n^-}{n}
 \end{aligned}\qquad\pmod {pn}.
$$
乘以 $pn$ 就证明了 (8)。这里保留了 $n$ 中的全部 $p$ 因子。由 $5S_n=C_n^++19C_n^-$，得到对所有素数 $p>5$ 都成立的公式
$$
 \boxed{\displaystyle S_{pn}\equiv pS_n+\frac{19p}5(\varepsilon-1)C_n^-
        \pmod{(pn)^2}.}\tag{13}
$$

当 $p\equiv1\pmod4$ 时，$\varepsilon=1$，修正项消失，这就证明了 (8.4)。当 $p\equiv3\pmod4$ 时，修正项显式为
$$
 -\frac{38p}{5}\sum_{k=0}^{n-1}\beta_k\big((79k+7)R_k-3kR_{k-1}\big).
$$

**取 $n=1$。** 两个有限和都只剩首项，$C_1^+=-88$，$C_1^-=7$，因此
$$
 S_p\equiv\frac p5\big(C_1^++19\varepsilon C_1^-\big)
 =\frac p5\left(133\left(\frac{-1}p\right)-88\right)\pmod{p^2}.
$$
这就证明了 (8.3)。可见 $133$ 来自移动极点对应的那一组，正好是 $19\cdot7$。

**同一拆分的解析结果。** 证明 (9) 时使用的 $U^+$ 只在固定的 $r$ 有极点，整个积分过程中没有跳跃，且两端的积分都为零。因此
$$
 0=\sum_{k\ge0}\beta_k\big((900+1200k)R_k-17100(k+1)R_{k+1}\big)
 = C_\infty^+.
$$
这里两项级数都绝对收敛。由 $5S_\infty=19C_\infty^-$ 及 (8.1) 得
$$
 \sum_{k\ge0}\beta_k\big((79k+7)R_k-3kR_{k-1}\big)=\frac{75}{\pi}.
$$

## 附录　怎样找出配平方与微分恒等式

**选曲线。** 希望 $D Q(y(u),u)$ 等于一个有理函数的平方或其相反数，便可使 (4) 中的极点具有常留数。先将两端的三次式分解
$$
 Q(x,a)=\frac{(16x+1)(81x^2+22x+1)}{324},\qquad
 Q(x,b)=\frac{(16x+1)(625x^2+174x+9)}{2500},
$$
得到公共根 $r=-1/16$。再允许 $y$ 在 $a$ 有一个单极点，并让它在 $b$ 经过 $r$。取
$$
 y=r+\frac{50u-3}{18u-1}(c_0+c_1u+c_2u^2).
$$
要求 $-(18u-1)^3Q(y,u)/(50u-3)$ 为四次多项式的平方，比较系数可取
$$
 c_0+c_1u+c_2u^2=-\frac5{16}(200u^2-28u+1).
$$
所得 $y$ 即正文的 $s$。只需验证这个解，无需求出全部解。

**从曲线求权重。** 对 $y=r,s$ 设
$$
 U_y=K_y\left(\alpha+\frac1{x-y}\right),\qquad
 V_y=K_y\left(\gamma x+\delta+\frac{y'}{x-y}\right).
$$
这里下标 $y$ 只标记曲线。取 $\alpha,\gamma,\delta\in\mathbb Q(u)$，使
$$
 (\alpha(x-y)+1)Q_u+\big((\gamma x+\delta)(x-y)+y'\big)Q_x
 \equiv0\pmod{Q}
$$
作为 $x$ 的多项式成立。余式至多二次，所以只需解三个线性方程。考察
$$
 D(\partial_u U_y+\partial_xV_y)-\frac{D'}2U_y
       -D\,\frac{U_yQ_u+V_yQ_x}{2Q}.
$$
在 $Q=0$ 的极点由余式条件消去，在 $x=y$ 的二阶项相消，一阶项由 $2K_y'/K_y=D'/D+(Q_u+y'Q_x)/Q|_{x=y}$ 消去。于是该式等于其在 $x=\infty$ 的值
$$
 h_y=D(K_y\alpha)'-D'K_y\alpha/2-DK_y\gamma/2 .
$$
这里仅需线性方程的前两个分量。依次对 $r,s$，它们给出
$$
 \begin{aligned}
 K_r\alpha_r&=\frac{12u^2+40u-3}{60},&
 K_r\gamma_r&=\frac{2(3u+1)}{15},\\
 K_s\alpha_s&=-\frac{(10u-1)(79u-3)}{30},&
 K_s\gamma_s&=-\frac{14220u^2-1662u+49}{15(18u-1)}.
 \end{aligned}
$$
代入得
$$
 h_r=-\frac{264u^2-67u+3}{3375},\qquad
 h_s=-\frac{315u^2+34u-3}{3375}.
$$
最后比较 $c h_r+d h_s=9D+145(uD'/2-D)$ 的系数，得 $c=225,\ d=-285$。将 $U=145u+cU_r+dU_s$ 和 $V=cV_r+dV_s$ 合并，即为 (3) 中的两个有理函数。

附 [符号核验脚本](sun_apery_beta_verify.py)。
