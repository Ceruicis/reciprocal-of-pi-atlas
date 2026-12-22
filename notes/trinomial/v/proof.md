# V01–V20 的配平方证明

[图谱中的 VG01–VG20](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/vg) 与本表 V01–V20 按序对应。

[公式表](README.md) · [参数及证书](data.txt) · [程序](verify.py) · [逐条记录](check.txt)

把每个和写成 $C/\pi$，左边的分母写成 $M^n$，权重为 $A+Bn$。设

$$
c_0=\frac{c}{b^2},\quad z=\frac{27b^3}{M},\quad a_0=\frac AB,\quad Q=\frac{C^2}{B^2},\quad
\theta=z\frac{d}{dz}.
$$

因 $\binom{2n}n\binom{3n}n=27^n(1/3,2/3)_n/(n!)^2$，目标等价于

$$
\mathcal S=(a_0+\theta)G(z)=\frac{\sqrt Q}{\pi},\qquad
G(z)=\sum_{n\ge0}\frac{(1/3,2/3)_n}{(n!)^2}T_{3n}(1,c_0)z^n.
\tag{1}
$$

下面用两次椭圆曲线配平方证明 $\pi\mathcal S/\sqrt Q$ 落在一个离散集合中。尾界只用于确定它在这个集合中的位置。

## 三倍下标的乘积公式

令 $F(x)={}_2F_1(1/3,2/3;1;x)$。取实数 $a,b'$，写

$$
S=a+b',\quad p=ab',\quad D=1+4pS,\quad x=a^3,\quad y=(b')^3,
\qquad t=\sqrt[3]{z}.
$$

换元为

$$
S-2p^2=tD,\qquad S^2-4p=(1-4c_0)t^2D.
\tag{2}
$$

由 [Wan–Zudilin，Theorem 3，式 (11)](https://archive.mpim-bonn.mpg.de/id/eprint/973/1/preprint_2011_37.pdf#page=8) 得到

$$
G(z)=\sqrt D\,F(x)F(y).
\tag{3}
$$

具体地，在原式代入 $X=(1-a)/(1+2a),\ Y=(1-b')/(1+2b')$，用 $T_m(1,c_0)=(1-4c_0)^{m/2}P_m(1/\sqrt{1-4c_0})$ 和三次变换 $F(1-X^3)=(1+2a)F(a^3)$ 及其 $Y$ 版本。三次变换可由高斯方程和原点处的初值验证。这里先取原点附近的解析函数。

为说明延拓，记 $K=c_0t^2=p(1-x)(1-y)/D^2$。由三项式的常数项积分可将左端写为

$$
\frac1\pi\int_0^\pi F\big((t+2\sqrt K\cos v)^3\big)\,dv .
$$

沿 $(a,b')\mapsto(\lambda a,\lambda b')$，$0\le\lambda\le1$，由 (2) 重新计算 $t,K$。程序检查 $|a|,|b'|<1,\ D>0,\ S+2p<1$。表中若 $p>0$，两根均正，且

$$
D_\lambda\big((1-t_\lambda)^2-4K_\lambda\big)=(1-\lambda S-2\lambda^2p)^2>0 .
$$

故 $t_\lambda+2\sqrt{K_\lambda}<1$，且 $t_\lambda\ge0$。若 $p<0$，积分内三次方的底的模平方至多为

$$
\frac{\lambda^2(a-b')^2}{1+4\lambda^3pS}.
$$

它随 $\lambda$ 增加，因为 $pS\le1/4$。终点处此上界为 $\rho^{2/3}<1$，其中 $\rho$ 见下文。由此 (3) 延拓到表中指定的根及其邻域。最后只在固定 $c_0$ 下求导。

## 配平方证书

记 $g(v)=v(1-v),\ L(v)=g(v)F'(v)/F(v)$，取

$$
w=\frac{\theta D}{2D},\qquad X=\frac{\theta x}{g(x)},\qquad Y=\frac{\theta y}{g(y)}.
$$

式 (2) 隐微分给出这三个数，于是

$$
\mathcal S=\sqrt D\,F(x)F(y)\big[a_0+w+XL(x)+YL(y)\big].
$$

使用三次多项式

$$
D_v(Z)=Z^3+U_v Z+V_v,\qquad
U_v=\frac{8v-9}{27},\quad V_v=\frac{-54+72v-16v^2}{729},\quad
p_v=\frac{4v-3}{12},\quad q=-\frac34.
$$

给定 $(N,\ell,h)$，置 $r=N\ell,\ \sigma=N(\ell p_x-p_y-h)/q$。寻找首一多项式 $P,T$，次数为 $N,N-1$，使 $f=P/T$ 满足

$$
\begin{aligned}
 D_y(f')^2&=f^3+r^2 U_x f+r^3 V_x,\\
 2D_y(T'/T)'+D_y'T'/T&=NZ-\sigma-f .
\end{aligned}\tag{4}
$$

第一式就是 $D_x(f/r)=D_y((f/r)')^2/r$。这两式蕴涵

$$
\pi F(x)F(y)\big[L(y)-\ell L(x)+h\big]
=\frac{2iq\sqrt r}{N}\,k,\qquad k\in\mathbb Z .
\tag{5}
$$

简述理由。在 $W^2=D_v(Z)$ 上取 $d\xi=dZ/(2W)$。从 $v=0$ 时围绕重根 $-1/3$ 的闭路延拓，令 $\omega_v=\oint d\xi,\ \eta_v=\oint Z\,d\xi$。取方向使 $\omega_0=\pi$。微分约化给出

$$
g(v)\partial_v\omega_v=p_v\omega_v+q\eta_v,\qquad
\partial_v(g(v)\partial_v\omega_v)=\tfrac29\omega_v.
$$

具体地，对 $j=0,1$，把 $H=-g(v)Z^j\partial_v D_v/2$ 写成
$H=(a_1+b_1 Z+R')D_v-RD_v'/2$，其中
$R=2a_1Z-2b_1Z^2-([Z^2]H\cdot2+4b_1U_v)/3$。分别代入 $(a_1,b_1)=(p_v,q)$ 和 $((2g(v)/9-g(v)\partial_v p_v-p_v^2)/q,-p_v)$ 即可逐项核对。积分后全导数消失。故 $\omega_v=\pi F(v),\ L(v)=p_v+q\eta_v/\omega_v$。另见[本地配平方引理](../../sun_pairing_I_V_zh.md)。

由首项和 (4)，$f(\wp_y(\xi))=r\wp_x(\sqrt r\,\xi)$，所以 $\sqrt r\,\omega_y$ 是 $x$ 曲线的周期。第二式左边等于 $\tfrac12\partial_\xi^2\log T(\wp_y(\xi))$。沿平移避开极点的整周期积分，得到 $N\eta_y-\sigma\omega_y=\sqrt r\,\eta_x(\sqrt r\,\omega_y)$。再用整周期的 Legendre 行列式 $\omega_x\eta_x(\sqrt r\,\omega_y)-\sqrt r\,\omega_y\eta_x=2\pi i k$ 即得 (5)。

取表中给定的 $(N_+,N_-,j)$，求正根 $u$ 满足

$$
9j^2 D(X+uY)^2=16N_-Q u .\tag{6}
$$

对 $\ell_+=u$，用第一式在无穷远的 Laurent 展开作有理函数重构，读出 $T$ 的次高项 $-\sigma$，从而得到 $h_+$。再取

$$
\ell_-=-u,\qquad h_-=h_++\frac{2u(a_0+w-Yh_+)}{X+uY}.
$$

两次都核验 (4)。第一次的 (5) 左边为实数，右边为纯虚数，故 $L(y)=u L(x)-h_+$。代回 (1)，得到

$$
\mathcal S=\sqrt D\,F(x)F(y)\frac{X+uY}{2u}\big[L(y)+uL(x)+h_-\big].
$$

第二次用 (5) 和 (6) 就有 $\pi\mathcal S/\sqrt Q\in j^{-1}\mathbb Z$。

## 怎么复核

保留上级目录中的 [common.py](../common.py)，在本目录中运行以下命令。只需 Python 3.10 以上和 python-flint，全程使用有理多项式与 Arb 区间。

```powershell
py -3 verify.py
py -3 verify.py V01 V09
py -3 render.py
```

[数据文件](data.txt) 每行的编号后是

$$
(d,b,c,M,A,B,R,g_0,e,N_+,N_-,j,P_0,\epsilon,\delta).
$$

从 $b$ 到 $R$ 的二元组 $(u_0,v_0)$ 表示 $u_0+v_0\sqrt d$，且 $C=g_0\sqrt R/e$。$P_0$ 仅用于选根。具体地，令 $P_*=p/t^2,\ H=S/t$，则 (2) 化为

$$
H=\frac{1+2zP_*^2}{1-4zP_*},\qquad
(1+2zP_*^2)^2-4P_*(1-4zP_*)^2
=(1-4c_0)(1-4zP_*)(1+8z^2P_*^3).
$$

取 $P_0$ 附近的根，用 $\epsilon=\operatorname{sgn}((a-b')/t)$ 排列 $a/t,b'/t$。$\delta$ 取正或负，分别指定 (6) 较大或较小的根。程序每次扩域都将多项式在有理数域上分解，用端点异号和导数区间不含零来隔离实根，随后在商域里检查代数关系。由此，选根用的小数不影响等式精度。

[一般次数](maps.py) 直接清分母比较多项式的各项系数。对第二条映射的较大[奇数次数](../common.py)，可令 $T=J^2$ 加速核验。设 $Z=\wp_y(\xi)$，$V=J(Z),\ G_0=NZ-\sigma$，点表示 $\xi$ 微分。第二式直接定义 $f=G_0-\partial_\xi^2\log V$。将 $\ddot f=6f^2+2r^2U_x$ 乘以 $V^2$ 并整理，得到

$$
 V V^{(4)}-4\dot V V^{(3)}+3\ddot V^2
 -12G_0(V\ddot V-\dot V^2)
 +(6G_0^2+2r^2U_x-\ddot G_0)V^2=0.
$$

程序以 $\dot Z^2=4D_y(Z)$ 展开上式，逐项求出首一的 $J$，再检查全部余项。前三个非首项系数由

$$
f=Z+\frac{U_y-r^2U_x}{5Z}+\frac{V_y-r^3V_x}{7Z^2}+O(Z^{-3})
$$

和 (4) 的第二式确定。这也使 $\dot f^2-4f^3-4r^2U_x f$ 的常数项为 $4r^3 V_x$，从而恢复第一式。

最后由常数项积分和 $(1/3,2/3)_n/(n!)^2\le1$ 得到尾界。置

$$
\rho=|z|
\begin{cases}
(1+2\sqrt{c_0})^3 & c_0>0,\\
(1-4c_0)^{3/2} & c_0<0.
\end{cases}
$$

这是精确的几何因子。事实上，$\sum_{m\ge0}T_m(1,c_0)v^m=(1-2v+(1-4c_0)v^2)^{-1/2}$，取三次单位根平均后，正 $c_0$ 的最近奇点保留。负 $c_0$ 的两个共轭奇点在旋转后也保留，即使重合，两个奇性主项的系数互为共轭且实部为正。其余超几何系数与权重的 $n$ 次方根均趋于 $1$。

从 $n=m$ 起，(1) 的尾项绝对值至多为

$$
\rho^m\left(\frac{m+|a_0|}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right).
$$

程序用 $(k+1)T_{k+1}=(2k+1)T_k-k(1-4c_0)T_{k-1}$ 求和，其中 $T_k=T_k(1,c_0)$。包含上述尾界的区间给出 $|\pi\mathcal S/\sqrt Q-1|<10^{-80}<1/(2j)$。由离散性得到 (1)，证毕。

对于 V08–V20，若 $R=u_0+v_0\sqrt d$，则 $u_0^2-dv_0^2$ 不是有理平方。因此 $\sqrt R$ 不在 $\mathbb Q(\sqrt d)$ 内。又因 $\sqrt R$ 生成的域含有 $\sqrt d$，所以 $C$ 的次数恰好为四。[生成公式的程序](render.py) 同时检查了这一点。
