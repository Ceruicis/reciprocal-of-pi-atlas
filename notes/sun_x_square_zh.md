# 孙智伟 X1–X3 的配平方证明

令 $T_n(b,c)=[z^n](z^2+bz+c)^n$。以下证明孙智伟 2026 年 3 月提出的 [Conjecture 2.1，X1–X3](https://arxiv.org/pdf/2603.29973#page=4)。三式保留原来的一次权重。
$$
\sum_{n\ge0}\frac{24n+5}{76^{2n}}\binom{2n}n
T_n(1,-12)T_{2n}(8,-3)
=\frac{\sqrt{38(120+73\sqrt3)}}{6\pi},
\tag{X1}
$$
$$
\sum_{n\ge0}\frac{585n+136}{(-85^2)^n}\binom{2n}n
T_n(8,-9)T_{2n}(7,-9)
=\frac{85\sqrt{255}}{6\pi},
\tag{X2}
$$
$$
\sum_{n\ge0}\frac{16n+3}{(-202^2)^n}\binom{2n}n
T_n(19,-20)T_{2n}(9,-5)
=\frac{43\sqrt{101}}{75\pi}.
\tag{X3}
$$

关键是把第二个三项式的偶数次矩换成负奇数次矩。这样，根号下的最后一个因子对一个变量是一次的，对另一个变量是二次的。每式用三条有理曲线配平方，两条曲线调节权重，第三条给出全部边界值。

## 把三式化为同一个积分

写 $A+Bn$ 为原权重。对每一行取参数如下，$s=k+ix,\ t=k+iy$，其中 $-a\le x,y\le a$。
$$
\begin{array}{c|ccccc|c}
 & k&a^2&\ell&L(s)&D=(k-\ell)^2+a^2&(A,B)\\\hline
\mathrm{X1}&2&3/4&0&2s-15/4&19/4&(5,24)\\
\mathrm{X2}&9/2&9&1&1-2s&85/4&(136,585)\\
\mathrm{X3}&10&20&1&1-2s&101&(3,16)
\end{array}
$$
设 $P(s)=(s-k)^2+a^2$，
$$
H=H(s,t)=(t-\ell)^2-L(s),\qquad Z=\sqrt{P(s)P(t)H}.
$$
在两条竖直线段上，$P(s),P(t)$ 的平方根取正值，$\sqrt H$ 取实部为正的分支。记
$$
\mathcal I(f)=\int_{-a}^a\int_{-a}^a\frac{f(s,t)}{Z}\,dx\,dy.
$$
三式左端均为
$$
S=\frac{\sqrt D}{\pi^2}\,
\mathcal I\left(A-\frac B2+\frac B2\frac{(t-\ell)^2}{H}\right).
\tag{1}
$$

事实上，以 $\langle\ \rangle$ 表示关于 $dx/(\pi\sqrt{a^2-x^2})$ 或其独立乘积的平均。由二项展开，
$$
T_n(b,-c)=\frac1\pi\int_0^\pi (b+2i\sqrt c\cos\theta)^n\,d\theta
\qquad(c>0).
$$
按表代入，原通项等于
$$
(A+Bn)\frac{(1/2)_n}{n!}\,
\frac{\langle L(s)^n\rangle\langle(t-\ell)^{2n}\rangle}{D^{2n}}.
$$
比较以下两个生成函数在 $z=0$ 附近的系数，
$$
\left\langle\frac1{t-\ell-z}\right\rangle
=\frac1{\sqrt{D-2(k-\ell)z+z^2}}
=\frac1{\sqrt D}\left\langle\frac1{1-z(t-\ell)/D}\right\rangle ,
$$
得到 $\langle(t-\ell)^{2n}\rangle=D^{2n+1/2}\langle(t-\ell)^{-2n-1}\rangle$。每一行都有 $\max|L(s)|<(k-\ell)^2$，故可对 $L(s)/(t-\ell)^2$ 用二项展开及其一阶导数，得到 (1)。原级数的几何上界因子分别为 $7/19,\ 8/17,\ 21/101$。

## 配平方与散度

写 $H=2\eta(s-s_0)$，其中 X1 取 $\eta=-1,\ s_0=(t^2+15/4)/2$，X2、X3 取 $\eta=1,\ s_0=t-t^2/2$。寻找有理函数 $r=r(t),\tau=\tau(t)$ 和非零常数 $\delta$，使
$$
P(r)H(r,t)=\delta P(t)\tau^2,
\qquad\text{即}\qquad
Z^2\big|_{s=r(t)}=\delta\,[P(t)\tau]^2 .
\tag{2}
$$
对于每条曲线，再选一个有理函数 $K=K(t)$。记
$$
\beta=\frac{P(t)\tau r'}{P(r)},\quad
U=\frac{P(s)\beta}{s-r},\qquad
V=P(t)\left(K+\frac{\tau}{s-r}\right).
$$
对 (2) 取对数导数，代入并通分即得
$$
\partial_s(U/Z)+\partial_t(V/Z)=\frac{C+E/H}{Z},
\tag{3}
$$
其中
$$
\begin{aligned}
C&=(t-k)K+P(t)K'-\frac{\beta}{2},\\
E&=-(t-\ell)P(t)K+
\frac{(t-\ell)P(t)\tau+\eta\beta P(s_0)}{r-s_0}.
\end{aligned}
\tag{4}
$$
具体地，二阶极点的分子为 $-\beta P(r)+P(t)\tau r'=0$。剩下的一阶极点由 (2) 的导数消去。选 $K$ 使 $C$ 成为常数，以下各行的 $E$ 就都是至多二次多项式。

### X2 和 X3

这两行都有 $a^2=2k$。前两条曲线是公共的。
$$
\begin{array}{c|cccc}
j&r_j&\tau_j&K_j&\delta_j\\\hline
0&t&t&1/2&1\\
1&t+P(t)/(k-2)&t^2-4t+2k+4&k-2&k/(k-2)^3
\end{array}
$$
第一条直接来自 $H(t,t)=t^2$。第二条可以从 $r=t+\lambda P(t)$ 出发，让 $P(r)/P(t)$ 与 $H(r,t)$ 成比例，得到 $\lambda=1/(k-2)$。由 (4)，
$$
\begin{aligned}
C_0&=-k/2,&
E_0&=\tfrac12\big[(2k+1)t^2-(k^2+8k)t+5k^2+10k\big],\\
C_1&=-(k-2)^2/2,&
E_1&=\tfrac12(k-2)^2t(3t-2k-4).
\end{aligned}
$$

**X2 的第三条曲线。** 令 $F=t^2-4t+13,\ G=t^2-6t+18$，取
$$
\begin{gathered}
r_2=s_0-\frac{3(t-6)^2 F}{2t^2},\qquad
\tau_2=\frac{(t-6)GF}{t^3},\qquad K_2=-\frac12+\frac2t,\\
\delta_2=-12,\qquad C_2=-\frac78,\qquad E_2=\frac58t(t+9).
\end{gathered}
$$
其中 $P(r_2)/P(t)=4G^2F/t^4$，与 $H(r_2,t)$ 相乘立即成平方的常数倍。

**X3 的第三条曲线。** 令
$$
d=t^2-36t+200,\quad g=t^2-12t+8,\quad
J=5t^4-120t^3+1280t^2-6720t+17984 .
$$
取
$$
\begin{gathered}
r_2=s_0-\frac{2(t^2+20)g^2}{d^2},\qquad
\tau_2=\frac{(t^2+20)gJ}{d^3},\qquad K_2=-\frac{2(t^2-88)}d,\\
\delta_2=-1,\qquad C_2=10,\qquad E_2=-6t(t+20).
\end{gathered}
$$
核心配平方是
$$
\frac{P(r_2)}{P(t)}=\frac{(t^2+20)J^2}{4d^4},\quad
H(r_2,t)=-\frac{4(t^2+20)g^2}{d^2},\quad
\boxed{Z^2\big|_{s=r_2(t)}=-[P(t)\tau_2]^2.}
$$

**怎样找到这条曲线。** 令 $j=i\sqrt{20}$。$P(s_0)=(t^2+20)((t-2)^2+20)/4$，所以 $r-(10+j)$ 中的奇重零点，可以从 $P(t)$ 和 $P(s_0)$ 的根中选取，其余因子取平方。选取 $10-j,j$，试设
$$
r-10-j=\frac{(t-10+j)(t-j)(t^2+b t+c+e j)^2}{D(t)}.
$$
将分子写成 $U+jV$，取 $D=-V$ 即保证 $r$ 为实有理函数。再要求 $D$ 和 $(r-s_0)D/(t^2+20)$ 都是常数乘平方。比较四次多项式与二次式平方的系数，得到一组解
$$
(b,c,e)=(-12,56,-24/5),\qquad D=-2d^2/5.
$$
这给出上面的 $r_2$。X2 的相应分解更短，
$$
r_2-\frac92-3i=-\frac{2(t-\frac92+3i)(t-2+3i)(t-3-3i)^2}{t^2}.
$$

### X1

记 $u=t-1/2,\ F=t^2-2t+7/4$。第一行取
$$
r_0=-t^2+3t-\frac34,\qquad \tau_0=F,\qquad K_0=-1,\qquad\delta_0=3,
$$
$$
C_0=\frac12,\qquad E_0=-\frac32t^2+2t+\frac78 .
$$
另外两条互为代数共轭，依次取 $j=\sqrt3,-\sqrt3$，编号为 $1,2$。它们由
$$
\begin{aligned}
r&=s_0-\frac{jF(u+j)^2}{2(2+j)u^2},&
\tau&=\frac{(u+j)F(u^2+ju+3/2)}{u^3},\\
K&=\frac{(2+j)(u-1)}u,&
\delta&=\frac{j}{(2+j)^3}
\end{aligned}
$$
给出。此时 $P(r)/P(t)=F(u^2+ju+3/2)^2/[(2+j)^2u^4]$，故 (2) 成立，且
$$
C=-\frac{5+3j}2,\qquad E=\frac{19+11j}2t^2-(23+13j)t+\frac{133+77j}8.
$$

### 核对权重

把每行的三个 $(C_j,E_j)$ 乘以下表的系数相加。
$$
\begin{array}{c|ccc}
 &m_0&m_1&m_2\\\hline
\mathrm{X1}&-6&(-105+61\sqrt3)/6&(-105-61\sqrt3)/6\\
\mathrm{X2}&4&117/5&85\\
\mathrm{X3}&2/75&1/16&-43/150
\end{array}
$$
直接比较常数项和 $t,t^2$ 的系数，有
$$
\sum_jm_jC_j=A-\frac B2,\qquad
\sum_jm_j E_j=\frac B2(t-\ell)^2.
\tag{5}
$$
例如 X3 的两式就是 $-5$ 和 $8(t-1)^2$。这一步始终只用一次权重。

## 边界积分

这一步需要指定积分路径。对单独一条曲线，可把 $s$ 的竖直线段换成
$$
s=k+ix+\sigma(a^2-x^2),\qquad -a\le x\le a ,
$$
保持 $t=k+iy$。这里对 X2、X3 的第 0 条曲线取 $\sigma=1/12$，对 X1 的第 1 条取 $\sigma=-1/8$，其余均取零。因为
$$
P(s)=(a^2-x^2)[1+2i\sigma x+\sigma^2(a^2-x^2)]
$$
且整个变形过程中 $\Re H>0$，(3) 右边的二形式可沿路径连续变形，端点只有可积的平方根奇点。因此
$$
\mathcal I(C+E/H)=-\int d\omega,\qquad
\omega=\frac{U\,dt-V\,ds}{Z}.
\tag{6}
$$
这里右端在变形后的矩形参数域上积分，负号来自原路径 $ds\wedge dt=-dx\wedge dy$。每条曲线的变形各自用于 (6)，故相加前仍是同一原路径上的积分。

**检查交点。** 各式的 $r,\tau,\beta,K$ 在 $t$ 的路径上无极点。下面说明 $s=r(t)$ 只与参数矩形相交于两个角点。

- X2、X3 第 0 条原是对角线，变形后只剩两端。第 1 条在内部有 $\Re r_1>k$。第 2 条在内部有 $\Re r_2<k$，写 $z=y^2$，两例的 $(\Re r_2-k)/(z-a^2)$ 分别为
$$
\frac{2(16z^2+168z+4617)}{(4z+81)^2},\qquad
\frac{5z^4-6320z^3+274016z^2+7743744z+77241600}{2(z^2+376z+3600)^2}.
$$
后一式在 $0\le z\le20$ 为正，因为 $274016>6320\cdot20$。

- X1 的第 0 条有 $\Re r_0-k=y^2-a^2$。另外两条满足
$$
\Re r-k=\frac{(3/4-z)[z^2+(3+j/2)z+27/16-9j/8]}
{(2+j)(z+9/4)^2}.
$$
当 $j=-\sqrt3$ 时，右边在内部为正。当 $j=\sqrt3$ 时，若内部有 $\Re r\le k$，则 $z<1/12$ 且 $\Re r>k-1/64$。此时
$$
\Im r=
\frac{y(1+j)[z^2+(3+9j)z/4+27/8+45j/16]}
{(2+j)(z+9/4)^2}
$$
的绝对值小于 $3/5$。而在 $|x|\le3/5$ 处，变形后的 $s$ 满足 $\Re s<k-1/64$，故也没有内部交点。

**单个角点的贡献。** 设 $s_*=k+i\epsilon a,\ t_*=k+i\nu a$，其中 $\epsilon,\nu=\pm1$，且 $s_*=r(t_*)$。令
$$
u=a-\epsilon x,\quad v=a-\nu y,\quad
\lambda=1+2i\epsilon a\sigma,\quad
b_*=-\epsilon\nu r'(t_*)/\lambda .
$$
各行的 $b_*$ 均不在非正实轴上。下标星号表示取角点值。由
$$
s-r(t)=-i\epsilon\lambda(u+b_*v)+O((u+v)^2),\quad
P(s)\sim2a\lambda u,\quad P(t)\sim2av,\quad
\beta_*=\epsilon\nu\tau_*
$$
可知，切去 $u+v<\xi$ 后，$\omega$ 在新边上的主部为
$$
\frac{\tau_*}{\sqrt{H_*}\sqrt\lambda}\,
\frac{u\,dv-v\,du}{(u+b_*v)\sqrt{uv}}.
$$
原边上切向分量为零。沿新边从 $u=0$ 到 $u=\xi$ 积分，使用
$$
\int_0^1\frac{dz}{[z+b_*(1-z)]\sqrt{z(1-z)}}=\frac{\pi}{\sqrt{b_*}},
$$
并计入 (6) 的负号和坐标定向，角点贡献为
$$
\boxed{J_*=\epsilon\nu\pi\,\frac{\tau_*}{\sqrt{H_*}\sqrt\lambda\sqrt{b_*}}.}
\tag{7}
$$
各平方根均取主值。上述极限可先在截角后把原边内移，再令边移量趋于零，最后令 $\xi\to0$。由于 $|u+b_*v|$ 在第一象限内有正的常数倍 $u+v$ 作下界，新边上换元后的误差由 $O(\xi)/\sqrt{z(1-z)}$ 控制。

将 (2) 在 $t_*$ 处求导，得 $\epsilon\nu r'(t_*)H_*=\delta\tau_*^2$，所以
$$
J_*^2=-\pi^2/\delta .
$$
两个角点互为复共轭。前两条曲线的 $\delta>0$，故两角贡献相消。第三条的 $\delta<0$，两角贡献相等，只需确定符号。

取上端 $t_*=k+ia$，第三条曲线均有 $\lambda=1$。直接代入得
$$
\begin{array}{c|r|c|c|c}
 &\epsilon&H_*&b_*&\Re\tau_*\\\hline
\mathrm{X1}&1&3+i\sqrt3&-3/4-i(2+5\sqrt3/4)&4-5\sqrt3/2\\
\mathrm{X2}&-1&45/4+15i&(-105-1100i)/169&-155/52\\
\mathrm{X3}&-1&80+32i\sqrt5&3-22i\sqrt5/5&32
\end{array}
$$
每行的 $H_*$ 与 $b_*$ 的虚部异号，故 $\sqrt{H_*}\sqrt{b_*}$ 的实部为正。由 (7)，$J_*$ 的符号为 $\epsilon\,\operatorname{sgn}(\Re\tau_*)$。这样，第三条曲线的两个角点共给出
$$
\begin{array}{c|c}
&\mathcal I(C_2+E_2/H)/\pi\\\hline
\mathrm{X1}&-2\sqrt{(2-\sqrt3)^3/\sqrt3}\\
\mathrm{X2}&1/\sqrt3\\
\mathrm{X3}&-2
\end{array}
$$
将上表依次乘 $\sqrt D\,m_2$ 即为 $\pi S$。例如 X3 得 $\sqrt{101}\,(-43/150)(-2)=43\sqrt{101}/75$。X1 用
$$
\frac{19}{4}\left(\frac{105+61\sqrt3}{6}\right)^2
\frac{4(2-\sqrt3)^3}{\sqrt3}=\frac{38(120+73\sqrt3)}{36}
$$
化简。三式得证。

[核验程序](sun_x_square.py) 依次核对九个配平方恒等式、散度系数、权重、路径交点和右端常数。最后直接用
$$
(n+1)T_{n+1}(b,c)=(2n+1)bT_n(b,c)-n(b^2-4c)T_{n-1}(b,c)
$$
独立复算三条原级数的前 360 项。运行环境为 Python、SymPy 和 mpmath。数值复算只用于检查公式转录。
