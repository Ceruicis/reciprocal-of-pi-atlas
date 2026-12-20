# 二角配平方给出的多重组合数级数

记 $C_m=\binom{2m}{m}/(m+1)$。下面两种构造分别产生全正项双和与交错三重和。后者可任意增加内和的深度。

## 不等系数的六阶配平方

$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{\binom{2n}{n}}{40^n}
\sum_{k=0}^{\lfloor n/2\rfloor}\sum_{j=0}^k
\binom nk\binom{n-k}{k-j}\binom{2n-4k}{n-2k}\binom{2j}{j}\,2^j
(14n-20k+15j+2)=\frac{10\sqrt5}{\pi}.}
\tag{1}
$$

内和前四项为 $2,32,400,2104$。由于 $2k\le n$，每项为正。完整通项的收敛比为 $13/20$。

## 只含外层一次权重的三重和

令
$$
\begin{aligned}
U_m&=512C_m+32C_{m+1}+3C_{m+2},\\
V_m&=2048\binom{2m}{m}+128\binom{2m+2}{m+1}+12\binom{2m+4}{m+2}+3\binom{2m+6}{m+3},\\
A_n&=\sum_{i+j+k+\ell=n}
\binom{n}{i,j,k,\ell}64^{i+k}
U_{n+2i+3j}V_{n+2k+3\ell}.
\end{aligned}
$$
四个指标非负，三个独立。则
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(-1)^n(2n+1)\binom{2n}{n} A_n}{2^{22(n+1)}}=\frac1\pi,
\qquad \rho=-\frac{17}{512}.}
\tag{2}
$$
前三个 $A_n$ 为 $1339800,3337026960,37082663294620$。

## 证明

沿用[二角球面公式](trinomial_square_pairing_zh.md)。以 $\langle\cdot\rangle$ 表示 $u,v$ 在 $[0,2\pi]^2$ 上的平均。对处处非零的周期向量 $f$，令 $H=f\cdot f,\ J=\det(f,f_u,f_v)$。分母有配平方
$H=f_3^2+(f_1+if_2)(f_1-if_2)$。将球面面积形式沿 $f/|f|$ 拉回得到
$$
\left\langle\frac{J}{H^{3/2}}\right\rangle
=\frac{\deg(f/|f|)}{\pi}.
\tag{3}
$$

**式 (1)。** 置 $X=\cos u,\ Y=\cos v,\ Z=\cos(u+v)$。由 $(Z-XY)^2=(1-X^2)(1-Y^2)$ 得 $X^2+Y^2+Z^2=1+2XYZ$。取
$$
f=(\sqrt a X,\sqrt b Y,\sqrt c Z),\qquad a,b,c>0.
$$
它处处非零，$J=\sqrt{abc}(XYZ-1)$。北极的两个原像 $(\pi/2,3\pi/2),(3\pi/2,\pi/2)$ 均负定向，故映射度为 $-2$。

记 $x=e^{2iu},\ y=e^{2iv}$，写
$$
D=4a+2b+2c,\qquad
Q=a(2-x-x^{-1})-(b+cx)y-(b+c/x)y^{-1}.
$$
则 $4H=D-Q$。以 $\partial=\partial_a+\partial_b+\partial_c$ 记系数的方向导数，有 $8(1-XYZ)=4+\partial Q$。令 $M_n=\langle Q^n\rangle$。式 (3) 按二项式展开，利用 $(\partial Q)Q^n=\partial(Q^{n+1})/(n+1)$ 移位一次，得
$$
\sum_{n\ge0}\frac{\binom{2n}{n}}{(4D)^n}
\left[4(2n+1)M_n+2D\,\partial M_n\right]
=\frac{2D^{3/2}}{\pi\sqrt{abc}}.
\tag{4}
$$
这里导数只作用于 $M_n$。因 $H>0$ 且 $4H\le4(a+b+c)<2D$，展开一致绝对收敛。

先取 $y$ 常数项。两种含 $y$ 的单项式各取 $k$ 次，再将
$(b+cx)(b+c/x)=(b-c)^2+bc(2+x+x^{-1})$
按 $j$ 展开。用
$$
\operatorname{CT}_x(2-x-x^{-1})^m(2+x+x^{-1})^j
=\frac{(2m)!(2j)!}{m!\,j!\,(m+j)!}
$$
即得
$$
M_n=\sum_{0\le j\le k\le n/2}\binom nk\binom{n-k}{k-j}
\binom{2n-4k}{n-2k}\binom{2j}{j}\,a^{n-2k}(b-c)^{2(k-j)}(bc)^j .
$$
取 $(a,b,c)=(1,1,2)$，每项的对数方向导数为 $n-2k+3j/2$。代入 (4) 后两边同除以 2，得到 (1)。

此时令 $r=2+x+x^{-1}\in[0,4]$，固定 $x$ 时 $Q$ 的两端值是 $4-r\pm2\sqrt{1+2r}$。故 $-6\le Q\le13/2$。积分中的权重 $1-XYZ$ 在正最大点处严格为正，所以加权矩的相邻比趋于 $13/2$，再除以 $D=10$ 即得所列收敛比。

**式 (2)。** 这一构造从恒等式
$$
s(1-t/2)+t(1-s/2)+(1-s)(1-t)=1
$$
出发。把 $\sqrt{1-s/2}$ 换成它的二次 Taylor 多项式 $P(s)=1-s/4-s^2/32$，便有
$$
P(s)^2=1-\frac s2+\frac{s^3(16+s)}{1024}.
$$
取 $s=\cos^2u,\ t=\cos^2v$，令
$$
f=(\cos u\,P(t),\cos v\,P(s),\sin u\sin v).
$$
因 $P$ 在 $[0,1]$ 上为正，北极的两个原像 $(\pi/2,\pi/2),(3\pi/2,3\pi/2)$ 均正定向，且 $f$ 处处非零。令 $z=4s,\ w=4t$，则
$$
H=1+\frac{R}{2^{20}},\qquad
R=zw\big(64z^2+z^3+64w^2+w^3\big).
$$
这四个单项式正好对应 $A_n$ 的四个指标。写 $L(s)=P(s)+2(1-s)P'(s)$，直接求导得
$$
J=P(s)P(t)-stL(s)L(t).
$$
由于 $R$ 对称，在 $\langle JR^n\rangle$ 内可用 $(P(s)-sL(s))(P(t)+tL(t))$ 代替 $J$，交叉项相消。具体有
$$
\begin{aligned}
P(s)-sL(s)&=(1-s)(512+32z+3z^2)/512,\\
P(t)+tL(t)&=(2048+128w+12w^2+3w^3)/2048.
\end{aligned}
$$
由 $\langle z^m\rangle=\binom{2m}{m},\ \langle(1-s)z^m\rangle=C_m/2$，多项展开后 $\langle JR^n\rangle=A_n/2^{21}$。代入 (3) 并展开 $H^{-3/2}$ 即得 (2)。$R/2^{20}$ 的最大值在 $z=w=4$ 取得，为 $17/512$。上述乘积权重在内部为正，因而矩的比值趋于对应最大值。

## 任意阶的组合数核

将 $P$ 换成 $\sqrt{1-s/2}$ 的 $d$ 次 Taylor 多项式，$d\ge1$。下面给出只用整数运算的生成方式。置
$$
M=2^{5d-1},\quad g(z)=M-\sum_{r=1}^d C_{r-1}32^{d-r}z^r,\qquad
R_d(z)=\frac{g(z)^2-M^2(1-z/8)}{z}.
$$
令 $\mathcal C(z^m)=C_m,\ \mathcal B(z^m)=\binom{2m}{m}$ 并作线性延拓。定义
$$
\begin{aligned}
U_{n,k}&=\mathcal C\big[z^n R_d(z)^k(g-2zg')\big],\\
V_{n,k}&=\mathcal B\big[z^n R_d(z)^k((4+z)g+2z(4-z)g')\big],\\
A_n^{(d)}&=\sum_{k=0}^n\binom nk U_{n,k}V_{n,n-k}.
\end{aligned}
$$
和二次情形相同，$P(s)=g(4s)/M$，$H=1+zw(R_d(z)+R_d(w))/(4M^2)$，故
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(-1)^n(2n+1)\binom{2n}{n} A_n^{(d)}}{2^{(10d+2)(n+1)}}
=\frac1\pi.}
$$
$R_d$ 只含 $z^d,\ldots,z^{2d-1}$，系数均正。两角合计有 $2d$ 个单项式，展开后有 $2d-1$ 个独立指标。$P(s)$ 随阶数从上方趋于 $\sqrt{1-s/2}$，故 $0\le H-1\le 2P(1)^2-1\le 1/8$。$P'<0$ 且 $P+2(1-s)P'>0$（用 $|P'|\le1/(4\sqrt{1-s/2})$），从而分离后的两个权重在内部为正。实际收敛比为 $1-2P(1)^2$，趋于零。提高阶数也增加每项的计算量。

[精确系数与部分和核验程序](nested_angle_pi.py)
