# 孙智伟猜想 7.1 的配平方证明

[孙智伟《New series for powers of π and related congruences》](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=53)第 1325 页的猜想 7.1 含有十二条级数。下文沿用原编号，记
$$
 g_n=\sum_{j=0}^n\binom nj^2\binom{2j}j,\qquad
 T_n(m,c)=[X^n](X^2+mX+c)^n .
$$

**定理。** 对表中每一行，都有
$$
\boxed{\displaystyle
 S=\sum_{n=0}^\infty(An+B)\frac{g_nT_n(m,c)}{M^n}=\frac W\pi .}
$$
最后一列为换元后的常数 $C=\sqrt E\,W$，其中 $E=((M-m)^2-4c)/M^2$。
$$
\begin{array}{c|r|r|r|r|r}
 & (m,c)&M&An+B&W&C\\\hline
(7.1)&(7,-8)&-81&8n+3&9\sqrt3/4&3\sqrt2\\
(7.2)&(31,-32)&-1089&4n+1&33/16&3\sqrt2/2\\
(7.3)&(52,1)&540&7n-1&30\sqrt3&21\sqrt5\\
(7.4)&(65,64)&3969&20n+3&63\sqrt3/8&6\sqrt5\\
(7.5)&(178,1)&-1980&280n+93&20\sqrt{33}&56\sqrt5\\
(7.6)&(502,1)&12600&176n+15&25\sqrt{42}&110\sqrt2\\
(7.7)&(970,1)&13068&560n-23&693\sqrt3&420\sqrt7\\
(7.8)&(2158,1)&105840&12880n+1353&4410\sqrt3&1932\sqrt{15}\\
(7.9)&(2252,1)&-101430&299n+59&735\sqrt{115}/64&105\sqrt{23}/4\\
(7.10)&(4048,1)&-53550&385n+118&2415\sqrt{17}/64&253\sqrt7/4\\
(7.11)&(10582,1)&114264&385n-114&15939\sqrt3/16&1617\sqrt{15}/4\\
(7.12)&(17498,1)&510300&16016n+1273&14175\sqrt3/2&780\sqrt{231}
\end{array}
$$

**思路。** $g_n$ 是 Franel 数的二项变换。这个变换能把十二条级数都写成同一个椭圆积分的角平均。它改变了积分中的权重，却保留了用来配平方的曲线。

先以 (7.4) 为例，用实积分直接算出常数。一般情形下，两条曲线在积分中产生留数，一条给出实数，另一条给出纯虚数。取实部后得到
$$
 \frac{\pi S}{W}\in\frac12\mathbb Z.
$$
再用有理数估计把这个数限制在 $(1/2,3/2)$ 内，十二式便同时得证。文末列出它们与 Franel 数级数的对应关系，并用同一方法证明 Wan 与 Zudilin 的一条含 Legendre 多项式的公式。

## 二项变换与边界收敛

设 $X=e^{i\theta},Y=e^{i\eta}$，用 $\langle\cdot\rangle$ 表示对两个角在 $[-\pi,\pi]$ 上的归一化平均。令
$$
 R=|1+X+Y|^2,\qquad R-1=(1+X)(1+Y/X)(1+1/Y).
$$
在 $(1+X+Y)^n$ 中，$X^jY^{k-j}$ 的系数是 $\binom nk\binom kj$。由正交性，$\langle R^n\rangle$ 就是这些系数的平方和。再用 $\sum_j\binom kj^2=\binom{2k}k$，即得 $\langle R^n\rangle=g_n$。右边三个因子展开后，只有选取次数相同的项贡献常数项。因此
$$
 f_n:=\sum_{k=0}^n\binom nk^3=\langle(R-1)^n\rangle,\qquad
 g_n=\sum_{k=0}^n\binom nk f_k .
$$
记 $G(z)=\langle(1-zR)^{-1}\rangle$，$F(u)=\sum_{n\ge0}f_n(u/8)^n$。由 $0\le R\le9$，$G$ 在 $\operatorname{Re}z<1/9$ 上全纯，且在 $|z|<1/9$ 内为 $\sum g_n z^n$。将分母写成
$$
 1-zR=(1-z)\left(1-\frac{z}{1-z}(R-1)\right),
$$
利用 $|R-1|\le8$，得到
$$
 u=\frac{8z}{1-z},\qquad G(z)=\frac{F(u)}{1-z}\quad (|u|<1).
\tag{1}
$$
另一方面，$T_n(m,c)$ 是 $(m+X+c/X)^n$ 的常数项。令 $X=\sqrt c\,e^{i\phi}$ 取角平均，得
$$
 \frac{T_n(m,c)}{M^n}=\frac1\pi\int_0^\pi z(\phi)^n\,d\phi,\qquad
 z(\phi)=\frac{m+2\sqrt c\cos\phi}{M}.
$$
当 $c<0$ 时取 $\sqrt c=i\sqrt{-c}$。除 (7.1) 外，均有 $\max_\phi |9z(\phi)|<1$，故可逐项求和，得到
$$
 S=\frac1\pi\int_0^\pi\big(BG(z)+AzG'(z)\big)\,d\phi .
\tag{2}
$$

**第 (7.1) 式。** 此时 $|9z|^2=1-(32/81)\sin^2\phi$。置 $y=Rz$，则 $|y|\le1$ 且 $\operatorname{Re}y\le0$。有限等比和及其导数给出
$$
 \frac{3}{1-y}+\frac{8y}{(1-y)^2}-\sum_{n=0}^{N-1}(8n+3)y^n
 =y^N\left(\frac{8N+3}{1-y}+\frac{8y}{(1-y)^2}\right).
$$
注意到 $|1-y|\ge1$，以及
$$
 9-R\ge 2(1-\cos\theta)+2(1-\cos\eta)
       \ge\frac4{\pi^2}(\theta^2+\eta^2).
$$
用 $1-v\le e^{-v}$ 和 $[0,\pi/2]$ 上的 $\sin\phi\ge 2\phi/\pi$，与高斯积分比较即得
$$
 \langle(R/9)^N\rangle=O(N^{-1}),\qquad
 \int_0^\pi |9z|^N\,d\phi=O(N^{-1/2}).
$$
由于 $|y|^N=(R/9)^N|9z|^N$，余项的平均绝对值为 $O(N\cdot N^{-1}\cdot N^{-1/2})$。故原级数的普通部分和也趋于 (2)。

## 变换后的权重与椭圆积分

令 $z_\pm=(m\pm2\sqrt c)/M$，$a,b$ 为两端点在 (1) 下的像，实端点按 $a<b$ 排列。直接代入得
$$
 D=(u-a)(u-b)=
 \frac{((M-m)u-8m)^2-4c(u+8)^2}{(M-m)^2-4c}.
\tag{3}
$$
十二行都满足 $\max(|a|,|b|)\le8/9$。取正向圆 $\Gamma:|u|=\rho$，$8/9<\rho<1$，并取 $\sqrt D\sim u$ 于无穷远。对圆内及边界上全纯的 $J$，将路径收缩到割线两侧，得到
$$
 \frac1{2\pi i}\oint_\Gamma J(u)\frac{du}{\sqrt D}
 =\frac1\pi\int_0^\pi J\left(\frac{a+b}2+\frac{b-a}2\cos\phi\right)d\phi .
\tag{4}
$$
仿射换元可将割线化为 $[-1,1]$，故共轭端点也适用。变换 $z=u/(8+u)$ 将 $|u|<1$ 映为 $|z+1/63|<8/63$。于是 $\Gamma$ 的像围住 $z_\pm$，其内部满足 $\operatorname{Re} z<1/9$，可用 (4) 将 (2) 写为围道积分。

**权重的变化。** 令 $\beta=B+Au/8$，$H=Au(1+u/8)$。由 (1) 及链式法则，
$$
 (1-z)\big(BG(z)+AzG'(z)\big)=\beta F(u)+H F'(u).
$$
将 $z=u/(8+u)$ 代入，在圆周最右端取正根后连续延拓。由
$$
 \frac{dz}{(1-z)\sqrt{(z-z_-)(z-z_+)}}
 =\frac{du}{\sqrt E\sqrt D},\qquad E=(1-z_-)(1-z_+),
$$
得到
$$
 \sqrt E\,S=\frac1{2\pi i}\oint_\Gamma
 \big(\beta(u) F(u)+H(u)F'(u)\big)\frac{du}{\sqrt D}.
\tag{5}
$$

**消去一个角。** 令 $L=2+X+X^{-1}$，则 $R-1=L+(1+X^{-1})Y+(1+X)Y^{-1}$。对 $1/(1-u(R-1)/8)$ 先取 $Y$ 的常数项，利用 $\sum_{j\ge0}\binom{2j}j t^j=(1-4t)^{-1/2}$ 得
$$
 F(u)=\operatorname{CT}_X\frac{1}{\sqrt{(1-uL/8)^2-u^2L/16}}.
$$
令 $x=\tan^2(\theta/2)$，则 $L=4/(1+x)$，平均测度变为 $dx/(\pi\sqrt x(1+x))$，于是
$$
 F(u)=\frac1\pi\int_0^\infty\frac{dx}{\sqrt{xQ(x,u)}},\qquad
 Q(x,u)=x^2+(2-u-u^2/4)x+1-u .
\tag{6}
$$
根号取 $u=0$ 时为正的分支。对 $|u|\le\rho$，有
$$
 |Q|\ge (1+x)^2-\rho(1+x)-\rho^2 x/4
       \ge (1-\rho)(1+x)^2.
$$
故被积函数和它对 $u$ 的导数均由常数倍的 $1/(\sqrt x(1+x))$ 控制。

## 先用一个实端点证明 (7.4)

此时 $a=1/10$，$b=1/6$。把 (5) 写成实积分，令 $Z_0=\sqrt{-DxQ}$，则
$$
 \sqrt E\,S=\frac1{\pi^2}\int_a^b\int_0^\infty
 \left(\beta-\frac{H Q_u}{2Q}\right)\frac{dx\,du}{Z_0}.
\tag{7}
$$
下标表示偏导，撇号表示关于 $u$ 的全导数。我们寻找 $x=y(u)$，使 $DyQ(y,u)$ 为常数乘平方。在 $u=b$ 处，$Q(x,b)=(x+8/9)(x+15/16)$。后一根 $s=-15/16$ 也使 $Q(s,a)=0$。对前一根，试取 $r=c_0(1-10u)/u^2$，由 $r(b)=-8/9$ 得 $c_0=1/27$。令
$$
 r=\frac{1-10u}{27u^2},\qquad s=-\frac{15}{16},\qquad
 h_0=\frac{10(21u^2-14u+2)}{27u^3}.
$$
展开恰得
$$
 rQ(r,u)=\frac{D h_0^2}{180},\qquad
 sQ(s,u)=-\frac{225}{1024}D .
\tag{8}
$$
在 $x=r$ 和 $x=s$ 处各引入一个单极点，取
$$
\begin{aligned}
 U&=D\left(\frac{5(3u+16)}{4u}+\frac{h_0}{x-r}-\frac{225}{64(x-s)}\right),\\
 V&=x\left(\frac{15u^3-42u^2+32u-4}{6u^2}+\frac{D h_0 r'}{r(x-r)}\right).
\end{aligned}
$$
将 $\beta=3+5u/2$，$H=20u(1+u/8)$ 代入，求导通分得
$$
 \partial_u\frac U{Z_0}+\partial_x\frac V{Z_0}
 =\frac1{Z_0}\left(\beta-\frac{H Q_u}{2Q}\right).
$$
在 $(a,b)$ 内两条曲线均为负，且 $V/Z_0$ 在 $x=0,\infty$ 处趋于零。先在 $u$ 的内闭区间积分再取极限，得
$$
 \pi\sqrt E\, S=I(b^-)-I(a^+),\qquad
 I(u)=\frac1\pi\int_0^\infty\frac U{Z_0}\,dx .
$$
因 $r(b)<0$，有 $I(b^-)=0$。在 $a$ 处只有 $r(a)=0$ 这一项留下。令 $\lambda=-r$，取 $x=\lambda t$，该项为
$$
 -\frac{h_0}{\pi}\sqrt{\frac{-D}{\lambda}}
 \int_0^\infty\frac{dt}{(1+t)\sqrt{tQ(\lambda t,u)}} .
$$
由 $Q\ge1-b$ 和支配收敛定理，积分趋于 $\pi/\sqrt{1-a}$。而 (8) 给出
$$
 h_0\sqrt{-D/\lambda}=\sqrt{180 Q(r,u)}
 \ \longrightarrow\ \sqrt{180(1-a)}
$$
其中正号由 $h_0(a)>0$ 确定。因此 $I(a^+)=-6\sqrt5$。代入 $E=1280/1323$，就得到
$$
 \boxed{\displaystyle
 \sum_{n\ge0}(20n+3)\frac{g_nT_n(65,64)}{3969^n}
 =\frac{6\sqrt5}{\pi\sqrt E}=\frac{63\sqrt3}{8\pi}.}
$$

## 从一条曲线构造微分恒等式

为同时处理实端点和共轭端点，改取 $Z=\sqrt D\sqrt{xQ}$。在实割线上换用 $Z_0$ 不影响下列微分恒等式，因为两根号只差一个常数。由 (5)、(6)，
$$
 2\pi^2 i\sqrt E\, S=\oint_\Gamma\int_0^\infty
 \left(\beta-\frac{H Q_u}{2Q}\right)\frac{dx\,du}{Z}.
\tag{9}
$$
写 $Q=x^2+2h x+\ell$，即 $h=1-u/2-u^2/8$，$\ell=1-u$。取有理函数 $y=y(u)$，要求
$$
 q=Q(y,u),\qquad f=yq,\qquad D f=\delta_y K_y^2 ,
\tag{10}
$$
其中 $\delta_y$ 为非零实常数，$K_y$ 为非零有理函数。这样沿着 $x=y(u)$，$K_y/Z$ 的平方固定为 $1/\delta_y$。为构造具有这个留数的微分形式，令
$$
 w=\frac{y'}y,\qquad e=\frac{q'}q-2w,\qquad
 \begin{cases}
 2h'j-2h g=e,\\
 \ell'j-2\ell g=(y+2h)e+2hw-2h'.
 \end{cases}
$$
行列式为 $-3u^2/4$。解出 $j,g$ 后，令
$$
\begin{aligned}
 U_y&=K_y\left(j+\frac1{x-y}\right),&
 V_y&=K_y x\left(g+\frac w{x-y}\right),\\
 \Psi_y&=j'+\frac12\left(\frac{f'}f j-g\right),&
 p_y&=D K_y\Psi_y.
\end{aligned}
$$
则有
$$
 \partial_u\frac{U_y}Z+\partial_x\frac{V_y}Z=\frac{p_y}{DZ}.
\tag{11}
$$
**验证。** 两边之差乘以 $2Z(x-y)Q/K_y$，利用 $yw=y'$ 及 $2K_y'/K_y=D'/D+f'/f$，得到
$$
 \left(2g(x-y)+\frac{q'}q\right)Q
 -\big(j(x-y)+1\big)Q_u
 -\big(g(x-y)+w\big)xQ_x .
$$
三次项相消，代入 $x=y$ 也为零。除以 $x-y$ 后的一次式的两个系数为零，恰好就是上面定义 $j,g$ 的两个方程。

**两条曲线合并。** 记 $p_\pm=p_{r_\pm}$，并要求
$$
 p_++p_-=(\beta-H')D+\tfrac12 HD'
 =BD+A(1+u/8)\big(uD'/2-D\big).
\tag{12}
$$
取 $U=H+U_++U_-$，$V=V_++V_-$。由 (11) 及
$$
 \partial_u(H/Z)=\frac1Z\left(H'-\frac{HD'}{2D}-\frac{HQ_u}{2Q}\right)
$$
立刻得到
$$
 \omega=\frac{U\,dx-V\,du}{Z},\qquad
 d\omega=\left(\beta-\frac{H Q_u}{2Q}\right)\frac{du\wedge dx}{Z}.
\tag{13}
$$

## 十二对配平方曲线

为缩短高次分式，对任意有理函数 $s$ 定义两个代换
$$
\begin{aligned}
 \mathcal T_2[s](u)&=\frac{u^2Q(s(v),v)}{16s(v)}, &&v=-\frac8u,\\
 \mathcal T_3[s](u)&=-\frac{(1-u)^2s(v)}{27}
       \left(\frac{s(v)+1-v}{s(v)+1}\right)^2, &&v=\frac{u+8}{u-1}.
\end{aligned}
$$
记 $\mathcal T_6[s]=\mathcal T_3[\mathcal T_2[s]]$，$\mathcal T_1[s]=s$。前两行还用到
$$
 v_1(t)=\frac{t(t+2)}{5t+4},\qquad
 v_2(t)=\frac{(3t+1)(9t^3+9t^2-5t-1)}{t(23t^2+18t+3)} .
$$
表中第 $i$ 行对应原文第 $(7.i)$ 式。取 $r_+=\mathcal T_d[s]$，$r_-$ 由最后一列直接给出。
$$
\begin{array}{r|r|c|c}
 i&d&s(t)&r_-(u)\\\hline
1&1&27v_1(t)^2/4&-3/2\\
2&1&v_2(t)^2/4&-9/8\\
3&3&-\dfrac{(t+48)(t+80)}{3840}&-\dfrac{49u-40}{9(9u-8)}\\
4&1&\dfrac{1-10t}{27t^2}&-15/16\\
5&3&-\dfrac{(9t+40)(16t+65)^2}{80(t+5)^2(5t+22)}&-\dfrac{49u+32}{12(3u+2)}\\
6&1&-\dfrac{8(1081t-352)^2}{27(121t-40)(121t-32)^2}&-\dfrac{121u-40}{48(3u-1)}\\
7&1&\dfrac{16-25t}{8(8t-5)^2}&-\dfrac{(25u-16)(25u-9)^2}{144(14u-9)}\\
8&6&-\dfrac{(49t-40)(81t-65)^2}{240(6t-5)^2(60t-49)}&-\dfrac{529u-88}{96(6u-1)}\\
9&6&\dfrac{3(5t-6)(211t-256)^2}{2(686t^2-1463t+768)^2}&-\dfrac{4(144u+25)}{23(23u+4)}\\
10&6&\dfrac{6(1063t-1792)^2}{7(25t-42)(175t-256)^2}&-\dfrac{4(16u+9)(64u+17)^2}{153(121u+68)}\\
11&1&-\dfrac{49t-40}{16(16t-13)^2}&-\dfrac{(49u-40)(81u-65)^2}{240(6u-5)^2(60u-49)}\\
12&3&-\dfrac{32(121t+1400)}{7(7t+80)^2}&-\dfrac{(169u-48)(169u-25)^2}{1200(88u-25)}
\end{array}
$$

这些代换保持配平方条件。具体地，写 $\mathcal T_d[s](u)=\lambda R(s(v),v)$，对 $d=2,3$ 分别取
$$
 (\lambda,R(y,v))=\left(\frac{u^2}{16},\frac{Q(y,v)}{y}\right),\quad
 \left(-\frac{(1-u)^2}{27},\frac{y(y+1-v)^2}{(y+1)^2}\right).
$$
展开即有 $(\lambda R)Q(\lambda R,u)=\lambda^3yQ(y,v)(\partial_yR)^2$。由于 $v$ 是分式线性变换，$(v(u)-v(a))(v(u)-v(b))/D(u)$ 也是常数乘平方。故在变换后的端点找到的低次解给出原端点的解。

## 与一次权重匹配的多项式

给定上表的 $r_\pm$，用下表的 $p_+$ 和 (12) 确定 $p_-$。按 (11) 之前的定义求 $\Psi_{r_\pm}$，再取 $K_\pm=p_\pm/(D\Psi_{r_\pm})$。逐行代入，得到
$$
 \boxed{\displaystyle
 \frac{D r_+ Q(r_+,u)}{K_+^2}=\frac{k^2}{C^2},\qquad
 \frac{D r_- Q(r_-,u)}{K_-^2}=\delta_-<0 .}
\tag{14}
$$
其中 $C=\sqrt E\,W$，$k$ 为 $1$ 或 $2$。这两个等式约分后都是有理系数的一元多项式恒等式。
$$
\begin{array}{r|l|c|c}
 i&p_+(u)&-\delta_-&k\\\hline
1&2(u^2-1)&1/9&2\\
2&(15u^2-4u-2)/18&4/9&2\\
3&40(21u^2+20u-32)/441&4/441&2\\
4&(35u^2+12u-2)/10&4/225&1\\
5&40(217u^2-63u-136)/147&1/15876&2\\
6&5(2222u^2+1311u-680)/363&1/17424&1\\
7&3(1925u^2+1609u-1824)/50&1/453600&1\\
8&35(56649u^2+21749u-5192)/1058&1/73205136&2\\
9&35(582084u^2-159673u-45320)/423936&64/1718721&2\\
10&161(118052u^2-36671u-57936)/247808&64/2240073&2\\
11&11(16905u^2+15689u-24080)/2240&16/10595025&1\\
12&315(118547u^2+63771u-27680)/14872&1/160617600&1
\end{array}
$$

**如何算出此表。** 对任一曲线 $y$，由 (10) 消去 $K_y$ 得
$$
 D^3 y Q(y,u)\Psi_y^2=\delta_y p_y^2 .
\tag{15}
$$
把左边写成常数乘首一多项式的平方，便求得相差一个常数倍的 $p_y$。对两条曲线分别这样做，再按 (12) 比较二次项、一次项和常数项，即可解出两个倍数。若只知道 $D$，把 $A,B$ 也看成未知数，这三个齐次方程同样可以用来寻找权重。

以 (7.4) 为例，分解并比较系数给出
$$
 p_+=\frac{35u^2+12u-2}{10},\qquad p_-=-\frac{4u^2-15u+2}{24}.
$$
于是 $K_+=D h_0$，$K_-=-225D/64$，两式合并就得到实积分例子中的 $U,V$。

## 用留数把求值化成整数判定

**留数给出的限制。** 在积分柱面 $\Gamma\times(0,\infty)$ 上考虑 (13)。可选 $\rho\in(8/9,1)$ 避开系数的极点、$r_\pm$ 的零点及 $r_+=r_-$ 的点，并使柱面与 $x=r_\pm(u)$ 只有有限个交点。事实上，对非常数实有理函数 $y$，若它在圆上取实值的点无穷多，则 $y(u)=y(\rho^2/u)$ 恒成立。两个不同半径会使 $y$ 在非平凡的正实伸缩下不变，这与它在 $u=0$ 附近的 Laurent 展开矛盾。表中常数曲线均为负。

交点附近令 $y=r_+$ 或 $r_-$。因为 $dx-xw\,du=d(x-y)-w(x-y)\,du$，有
$$
 \omega=c_*\,d\log(x-y)+\text{正则项},\qquad
 c_*=\left.\frac{K_y}{Z}\right|_{x=y},\qquad c_*^2=1/\delta_y .
$$
由 (10)，沿曲线 $K_y/Z$ 局部恒定，故 $K_y/Z-c_*$ 可被 $x-y$ 整除。

先限制 $\varepsilon\le x\le R$，使所有交点位于柱面的内部。在各交点挖去小圆盘，在余下的柱面上用 Stokes 公式。小圆边界上的积分趋于 $2\pi i\,c_*$ 乘一个整数，即 $x-y$ 沿有向边界的绕数。由于 (13) 的右边光滑，删去的小圆盘没有面积余项。又 $V/Z$ 在 $0,\infty$ 处分别为 $O(\sqrt x)$、$O(x^{-1/2})$，两端的边界积分均趋于零。把实部与虚部的绕数分别合并。由 (9)、(13)、(14) 得
$$
 \pi\sqrt E\, S \ \in\ \frac Ck\mathbb Z+
                 \frac{i}{\sqrt{-\delta_-}}\mathbb Z .
$$
左边为实数，故虚部为零。又 $C=\sqrt E\,W$，$k\in\{1,2\}$，于是 $2\pi S/W$ 为整数。

**确定这个整数。** 写 $D=u^2-2d u+e$。记 (4) 中 $J(u)=u^n$ 的平均为 $R_n$。先求几何级数，再取角平均，得
$$
 \sum_{n\ge0}R_n t^n=\frac{1}{\sqrt{(1-at)(1-bt)}}=(1-2dt+et^2)^{-1/2}.
$$
求导并比较系数，有
$$
 R_0=1,\quad R_1=d,\qquad (n+1)R_{n+1}=(2n+1)dR_n-neR_{n-1}.
$$
把 $F$ 展开代入 (5)，得到趋于 $\sqrt E\,S$ 的有理部分和
$$
 L_N=\sum_{n=0}^{N-1}\frac{f_n}{8^n}
 \left((An+B)R_n+\frac{A(n+1)}8R_{n+1}\right).
$$
按上式递推，十二行都满足
$$
 L_{128}>0,\qquad 9C^2/100<L_{128}^2<C^2/9.
$$
这里只需整数与分数运算。由 $|R_n|\le(8/9)^n$，$f_n\le8^n$，$0<A<3C$，$|B|<C$，有
$$
 \left|\frac SW-\frac{L_{128}}C\right|
 \le4\sum_{n=128}^{\infty}(n+1)(8/9)^n
 =36\cdot137(8/9)^{128}<\frac1{100}.
$$
因此 $3/10-1/100<S/W<1/3+1/100$。结合 $3<\pi<4$ 得 $1<2\pi S/W<3$。这个整数只能是 $2$，所以 $S=W/\pi$。

## 与 Franel 数级数的逐条对应

同一对曲线还给出两种级数之间的精确关系。记
$$
 S_f=\sum_{n=0}^\infty(Ln+J)\frac{f_n T_n(b_0,c_0)}{N^n}.
$$
下表每一行都满足 $D=(u-8b_0/N)^2-256c_0/N^2$。因端点都在单位圆盘内，(4) 表明 $S_f$ 的积分只需把 (5) 左边换成 $S_f$，将 $(\beta,H)$ 换为 $(J,Lu)$。设 $\alpha,\gamma$ 为表中两列，直接比较系数可得
$$
 JD+L(uD'/2-D)=\frac{p_+}{\alpha}+\frac{p_-}{\gamma}.
\tag{16}
$$
故用 $K_+/\alpha,K_-/\gamma$ 代替原来的 $K_+,K_-$ 即得 $S_f$ 的微分形式 $\omega_f$。在 $\omega-\alpha\omega_f$ 中，$r_+$ 的极点全部消去。剩下的留数是纯虚数，而两个级数均为实数，故
$$
 \boxed{\displaystyle\sqrt E\, S=\alpha S_f .}
\tag{17}
$$

$$
\begin{array}{c|r|r|r|c|c}
 & (b_0,c_0)&N&Ln+J&\alpha&\gamma\\\hline
(7.1)&(4,-2)&-48&3n+1&9/4&3\\
(7.2)&(8,-2)&-288&99n+23&1/26&1/24\\
(7.3)&(47,1)&441&45n-2&4/23&1/6\\
(7.4)&(8,1)&480&105n+17&9/46&3/16\\
(7.5)&(194,1)&-2352&165n+46&3/2&18/11\\
(7.6)&(482,1)&11616&42n+5&75/17&30/7\\
(7.7)&(898,1)&11200&990n+31&21/34&3/5\\
(7.8)&(2114,1)&101568&90n+11&147&434/3\\
(7.9)&(2302,1)&-105984&94185n+17014&7/2272&19/6048\\
(7.10)&(4354,1)&-61952&5355n+1381&23/352&11/160\\
(7.11)&(9602,1)&94080&2277n-412&3/16&31/168\\
(7.12)&(16898,1)&475904&210n+23&4455/56&1485/19
\end{array}
$$
其中十一行对应孙智伟猜想 6.1 中的级数。余下的 (7.11) 对应端点 $(40/49,49/60)$，它与另一条 Franel 数级数的关系为
$$
 \sum_{n\ge0}\frac{385n-114}{114264^n}g_nT_n(10582,1)
 =\frac{207\sqrt5}{2240}\sum_{n\ge0}\frac{2277n-412}{94080^n}f_nT_n(9602,1).
$$
**复核。** 运行 `python sun_gn_verify.py` 即可核验全部十二行的配平方、微分恒等式、截断界及 (16)。程序只需 SymPy，不读取外部数据。

## 再证 Wan 与 Zudilin 的一条公式

孙智伟在猜想 7.1 之前引用了 [Wan 与 Zudilin 的这条公式](https://archive.mpim-bonn.mpg.de/id/eprint/973/1/preprint_2011_37.pdf#page=17)。令 $t=\sqrt3$，以 $P_n$ 表示 Legendre 多项式，则
$$
 \sum_{n\ge0}(22n+7-3t)g_n
 P_n\left(\frac{\sqrt{14t-15}}3\right)
 \left(\frac{\sqrt{2t-3}}9\right)^n
 =\frac{9(9+4t)}{2\pi}.
\tag{18}
$$
记 $X=\sqrt{14t-15}/3$，$Y=\sqrt{2t-3}/9$。由 Legendre 多项式的生成函数，
$$
 \sum_{n\ge0}P_n(X)Y^n v^n
 =\frac{1}{\sqrt{(1-z_-v)(1-z_+v)}},\qquad
 z_\pm=Y\left(X\pm\sqrt{X^2-1}\right).
$$
这正是 (4) 中以 $z_\pm$ 为端点的各阶矩的生成函数。这里
$$
 z_-=\frac t{27},\qquad z_+=\frac{2-t}3,\qquad
 a=\frac{4+36t}{121},\qquad b=12t-20.
$$
由于 $0<9z_-<9z_+<1$，可直接用 (2) 至 (6)。取 $A=22$，$B=7-3t$，$W=9(9+4t)/2$，$C^2=(1-z_-)(1-z_+)W^2$。

**曲线的来源。** $\mathcal T_6$ 对应的参数变换 $v(u)=8(1-u)/(8+u)$ 给出
$$
 v(b)=3t-5=:a_0,\qquad v(a)=1-t/3=:b_0 .
$$
这恰是 $T_n(2+2\sqrt3,1)/(72+40\sqrt3)^n$ 与 Franel 数相乘时的两个端点，即 $8(2+2t\pm2)/(72+40t)$。令 $D_0=(u-a_0)(u-b_0)$，$s_0=-t/2$，$r_0=(u-1)(u-a_0)/a_0$。直接分解得
$$
\begin{aligned}
 s_0 Q(s_0,u)&=-3D_0/16,\\
 r_0 Q(r_0,u)&=(63+291t/8)D_0 (u-1)^2(u+4-8t/3)^2.
\end{aligned}
$$
由 $D_0(v(u))/D(u)=72^2/((8+a)(8+b)(8+u)^2)$ 可知，端点换元保留了常数因子的符号。曲线代换 $\mathcal T_2$ 的因子为正，$\mathcal T_3$ 的因子为负，所以 $\mathcal T_6$ 使正负号对换。取
$$
 r_+=\mathcal T_6[s_0],\qquad r_-=\mathcal T_6[r_0].
$$
按 (14) 的做法，令
$$
 p_+=\frac{6(13t-12)}{11}
 \left(u^2+\frac{8t-4}{11}u+\frac{128-80t}{11}\right).
$$
由 (12) 定义 $p_-$，代入 (15)，用 $t^2=3$ 约去高次项得
$$
 C^2\delta_+=4,\qquad C^2\delta_-=-81-54t .
$$
仍有 $2\pi S/W\in\mathbb Z$。这里 $0<a<b<8/9$，$A<3C$，$|B|<C$。同一递推在 $\mathbb Q(\sqrt3)$ 中给出 $L_{128}>0$ 和 $9C^2/100<L_{128}^2<C^2/9$，故同样的尾界证明 (18)。附带程序也核验了这一例。
