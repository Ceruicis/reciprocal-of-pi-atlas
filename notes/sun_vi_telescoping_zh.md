# 三项式立方级数的两步消项证明

三次权重可以理解为消去相邻项 $T_{n-1}$ 的代价。下面用三项式递推和一次参数求导，重新证明[前稿中的五族公式](sun_vi_rational_zh.md)。证明不需要双积分或配平方曲线。

## 一条可以直接核对的例子

记 $T_n(b,c)=[z^n](z^2+bz+c)^n$，$U_n=T_n(1,4)$，$U_{-1}=0$。要证
$$
\sum_{n\ge0}P(n)\frac{U_n^3}{1125^n}=\frac{16685\sqrt{15}}{2\pi},
\quad
P(n)=1933312n^3-53888n^2+8548n-1017.
\tag{1}
$$

**先降次。** 写 $x=U_n,\ y=U_{n-1}$，令
$$
\begin{aligned}
G_n=-\frac{1125 n^2}{2\cdot1125^n}\big[&
3481n x^3+(649n+798)x^2y\\
&+(4307n+2378)xy^2+10443n y^3\big].
\end{aligned}
$$
将 $(n+1)U_{n+1}=(2n+1)U_n+15nU_{n-1}$ 代入 $G_{n+1}$，比较四种三次单项式即得
$$
\frac{P(n)x^3}{1125^n}
=10011\,\frac{(5n+1)x^3+15n x^2y}{1125^n}+G_{n+1}-G_n.
\tag{2}
$$
因 $G_0=G_\infty=0$，只需证明
$$
\sum_{n\ge0}\frac{(5n+1)U_n^3+15n U_n^2U_{n-1}}{1125^n}
=\frac{5\sqrt{15}}{6\pi}.
\tag{3}
$$

**再引入参数。** 取 $9/10\le v\le1$，令
$$
\begin{gathered}
D=(3-2v)(2v-1),\quad h=\frac{4v^2-3}{D},\quad
w=\frac{D^3}{32v^2(4v-3)},\quad R=\frac{(3-2v)\sqrt{4v-3}}{4v},\\
X_n=T_n(h,1/4),\qquad X_{-1}=0 .
\end{gathered}
$$
以下 $x=X_n,\ y=X_{n-1}$。令
$$
\begin{aligned}
F_n&=Rw^n x^2\left[(6n+3-2v)x+\frac{48v(1-v)}{D}ny\right],\\
H_n&=-\frac{96v}{D^2}Rw^n n^2xy
\left[x+\frac{8v(1-v)}D y\right].
\end{aligned}
$$
关键恒等式只有一行
$$
\boxed{\frac{dF_n}{dv}=H_{n+1}-H_n.}
\tag{4}
$$
验证时用
$$
\partial_h X_n=nX_{n-1},\qquad
(n+1)X_{n+1}=(2n+1)hX_n+(1-h^2)nX_{n-1}.
\tag{5}
$$
两式由生成函数 $(1-2hz+(h^2-1)z^2)^{-1/2}$ 立即得到。具体的系数比较见下文。因 $w(1+|h|)^3<1$，级数及导数在此区间上一致收敛。$H_0=H_\infty=0$，所以 $\sum F_n$ 为常数。

在 $v=1$ 处，$h=1,w=1/32,R=1/4$，且 $X_n=2^n(1/2)_n/n!$，故
$$
\sum_{n\ge0}F_n(1)=\frac14\sum_{n\ge0}
\frac{(1/2)_n^3}{(n!)^3}\frac{6n+1}{4^n}=\frac1\pi.
$$
这里引用经典的 Ramanujan 公式，见 [Guillera，表 I](https://arxiv.org/pdf/0904.0406#page=2)。在 $v=9/10$ 处，$h=1/4,\ w=64/1125,\ X_n=U_n/4^n$，于是
$$
F_n(9/10)=\frac{6}{5\sqrt{15}}\,
\frac{(5n+1)U_n^3+15nU_n^2U_{n-1}}{1125^n}.
$$
这就证明了 (3)，再由 (2) 得 (1)。把参数延至 $v=5/6$ 同样可证底数为 $-1/675$ 的那条公式。

## 五族共用的求导恒等式

以下 $R$ 均取正值。设
$$
F_n=Rw^n[(A+Bn)x^3+Cnx^2y],\qquad
H_n=Rw^n n^2xy(mx+ky).
$$
仍取 $x=X_n,\ y=X_{n-1}$。下表给出使 (4) 成立的参数，第三行就是前面的例子。各行的 $D$ 只在该行使用。

| 族 | $D$ | $h$ | $w$ | $R$ |
|---|---|---|---|---|
| N | $v^2+3v+1$ | $(1+v-v^2)/D$ | $D^3/[8(v+1)^3(2v+1)^2]$ | $\sqrt v/[2(v+1)^2(2v+1)]$ |
| M | $v^2-v+1$ | $(v^2-v-1)/D$ | $D^3/(8v^3)$ | $1/(2v^{3/2})$ |
| T | $(3-2v)(2v-1)$ | $(4v^2-3)/D$ | $D^3/[32v^2(4v-3)]$ | $(3-2v)\sqrt{4v-3}/(4v)$ |
| K | $v+16$ | $(8-v)/D$ | $vD^3/[128(v+4)^3]$ | $3\sqrt3\,v/[4(v+4)^{3/2}]$ |
| W | $v(1+3v^2)$ | $(1-5v^2)/D$ | $(D/((v+1)^2(3v+1)))^3$ | $8\sqrt2\,v/[(v+1)^4(3v+1)^{3/2}]$ |

| 族 | $A$ | $B$ | $C$ |
|---|---|---|---|
| N | $3v^2+3v+1$ | $2(5v^2+6v+2)$ | $4(v+1)(2v+1)(2v^2-1)/D$ |
| M | $v(v^2-3v+3)$ | $2((v-1)^3+2)$ | $-12v(v-1)/D$ |
| T | $3-2v$ | $6$ | $48v(1-v)/D$ |
| K | $1$ | $3$ | $4(v-8)(v+4)/(vD)$ |
| W | $v(5v^2-4v+3)$ | $3(5v^3-v^2+3v+1)$ | $3(9v^2-1)(1-v)(v+1)^2(v^2+1)/D$ |

五行分别取以下区间
$$
\begin{array}{c|l}
\mathrm N &v>0,\quad v^3<(2v+1)^2\\
\mathrm M &1<v<2\\
\mathrm T &3/4<v<1,\quad16v(1-v)^3<4v-3\\
\mathrm K &2<v<16\\
\mathrm W &1/3<v<1
\end{array}
$$
这些区间内有 $w(1+|h|)^3<1$，故可在紧子区间逐项求导。混合项公式在 $h=0$ 也成立。

**如何求 $m,k$。** 置 $d=1-h^2,\ r=w'/w,\ \dot A=A'+AR'/R$，$\dot B,\dot C$ 同理。写 $Y=ny$，则由 (5) 得
$$
x'=h'Y,\qquad Y'=\frac{h'}d\big[n^2x-h(2n-1)Y\big].
$$
再以 $J=(2n+1)h$ 记递推中的系数。将 (4) 两边除以 $Rw^n$，比较 $x^3,x^2Y,xY^2$ 得
$$
\begin{aligned}
\dot A+n\dot B+nr(A+Bn)+n^2Ch'/d
 &=wJ(mJ+k(n+1)),\\
3h'(A+Bn)+\dot C+nrC-hh'(2n-1)C/d
 &=wd(2mJ+k(n+1))-mn,\\
2Ch'&=wd^2m-k.
\end{aligned}
\tag{6}
$$
第一式的常数项和一次项已经给出
$$
m=\frac{\dot B+rA-3\dot A}{wh^2},\qquad
k=\frac{4\dot A-\dot B-rA}{wh}.
$$
代入上表各行，(6) 均为有理恒等式。先约分再取 $h=0$ 的极限即可。于是每个区间上的 $\sum F_n$ 都是常数。

## 定出常数

**M、T、W 三族。** 令 $v\to1$，分别得到
$$
\frac12\sum_{n\ge0}(4n+1)b_n(-1)^n,\quad
\frac14\sum_{n\ge0}(6n+1)b_n4^{-n},\quad
\frac1{2\sqrt2}\sum_{n\ge0}(6n+1)b_n(-1/8)^n,\qquad
b_n=\frac{(1/2)_n^3}{(n!)^3}.
$$
三者均为 $1/\pi$，见 [Guillera，表 I](https://arxiv.org/pdf/0904.0406#page=2)。T、W 可直接取极限。M 的端点为条件收敛。用
$$
X_n=\frac1\pi\int_0^\pi(h+\cos\theta)^n\,d\theta
$$
把 $x^3$ 和 $x^2y$ 写成三个矩的乘积。令 $a_i=h+\cos\theta_i,\ z=wa_1a_2a_3$，求和后被积函数为
$$
R\left(\frac A{1-z}+\frac{Bz+Cwa_1a_2}{(1-z)^2}\right).
$$
在 M 的端点 $h=-1$ 有 $z\le0$，故邻域内分母一致远离零。取极限所得即第一条级数的 Abel 和，由普通收敛性可知等于其和。

**N、K 两族。** 这两行可以直接定出常数。置 $l=1+h,\ q=wl^3$。在 N 的 $v\to0^+$ 和 K 的 $v\to2^\pm$ 附近，$h$ 有正下界。上面的余弦矩给出一致渐近式
$$
X_n=l^n\sqrt{\frac{l}{2\pi n}}\big(1+O(n^{-1})\big),
\qquad
\frac{X_{n-1}}{X_n}=l^{-1}+O(n^{-1}).
$$
事实上，$\theta=0$ 附近有 $\log((h+\cos\theta)/l)=-\theta^2/(2l)+O(\theta^4)$，其余部分按指数衰减。故对 $n\ge1$，
$$
F_n=R\left(\frac l{2\pi}\right)^{3/2}
\left(B+\frac C l\right)\frac{q^n}{\sqrt n}
+O(Rn^{-3/2}).
\tag{7}
$$
又 $\sum_{n\ge1}q^n/\sqrt n\sim\sqrt{\pi/(1-q)}$，这是 Gamma 积分的黎曼和。

N 族有 $l\to2,\ R\to0$，且
$$
1-q=\frac{v(v^2+3v+1)}{(v+1)^3},\qquad
\frac{R(B+C/l)}{\sqrt{1-q}}=\sqrt{\frac{v^2+3v+1}{v+1}}\to1.
$$
故 (7) 求和趋于 $1/\pi$。余项及第零项的贡献均趋于零。

K 族在 $0<v<2$ 上也满足 (4)，令 $v\to0^+$ 可见该段常数为零，因为 $R,w=O(v)$ 而 $RC$ 有界。在 $v=2$ 两侧，
$$
1-q=\frac{(v-2)^2(v+16)}{(v+4)^3},\qquad
\frac{R(B+C/l)}{\sqrt{1-q}}
=\operatorname{sgn}(v-2)\frac{\sqrt{3(v+16)}}8 .
$$
由 $l\to4/3$，(7) 主项的和在左右两侧分别趋于 $-1/(2\pi)$ 和 $1/(2\pi)$。减去主项后，剩下的各项在 $v=2$ 连续且一致可求和。因此右段常数比左段大 $1/\pi$，即为 $1/\pi$。

## 一般的离散消项

最后说明怎样从一次混合权重恢复纯三次权重。仍记 $x=X_n,\ y=X_{n-1},\ d=1-h^2,\ J=(2n+1)h$。设
$$
G_n=w^n n^2\left[an x^3+L(n)x^2y+Q(n)xy^2+en y^3\right],
\qquad L(n)=bn+c .
$$
要求
$$
w^n P(n)x^3=w^n\big[(A+Bn)x^3+Cnx^2y\big]+G_{n+1}-G_n .
\tag{8}
$$
把 $(n+1)X_{n+1}=Jx+dny$ 代入，依次消去 $y^3,xy^2,x^2y$。前两项决定
$$
e=wd^3a,\qquad Q(n)=wd^2\big[3aJ+L(n+1)\big].
$$
第三项只要求
$$
wd\big[3aJ^2+2JL(n+1)+(n+1)Q(n+1)\big]-nL(n)=-C .
$$
两边比较 $n^2,n,1$，就是关于 $a,b,c$ 的三个一次方程。剩余的 $x^3$ 系数给出
$$
\begin{aligned}
P(n)=A+Bn-an^3+w\big[&aJ^3+J^2L(n+1)\\
&+(n+1)JQ(n+1)+(n+1)^3 e\big].
\end{aligned}
$$
因此 $\sum P(n)w^n X_n^3=1/(R\pi)$。把 $T_n(\mu h,\mu^2/4)=\mu^n X_n$ 代回再清分母，就是前稿的公式。这个过程只需解三元一次方程。所给有理参数中 K 族的退化点 $v=8$ 仍按前稿略去。

以 $7416/\pi$ 为例，取 N 族的 $v=1$。此时 $h=1/5,\ w=125/576,\ R=1/24$。令 $x=T_n(2,25), y=T_{n-1}(2,25)$，可得
$$
\sum_{n\ge0}\frac{(26n+7)x^3+48nx^2y}{4608^n}=\frac{24}\pi.
$$
具体的消项恒等式为
$$
\begin{aligned}
&\frac{(7600n^3-2100n^2+6078n+1577)x^3}{4608^n}
=309\,\frac{(26n+7)x^3+48nx^2y}{4608^n}+G_{n+1}-G_n,\\
&G_n=-\frac{576n^2}{25\cdot4608^n}
\left[361nx^3+18(38n+75)x^2y+48(209n+175)xy^2+69312ny^3\right].
\end{aligned}
$$
用 $(n+1)T_{n+1}(2,25)=2(2n+1)x+96ny$ 即可核对。因 $309\cdot24=7416$，原式随之成立。

[核验程序](sun_vi_telescoping.py) 在 $\mathbb Q(v)$ 上检验 (6)、(8)，同时直接验证两个具体的消项证书。如果同目录有[旧权重表](sun_vi_rational_weights.txt)，还会逐族比较两种证明的结果。运行 `python sun_vi_telescoping.py --show` 可打印所有[有理证书](sun_vi_telescoping_certificates.txt)。
