# 用二角配平方证明孙智伟的 VII7

记 $T_n(b,c)=[z^0](b+z+c/z)^n$。要证明的是[孙智伟清单第 29 页的 VII7](https://arxiv.org/pdf/1102.5649v47#page=29)
$$
\boxed{\displaystyle
\sum_{n=0}^{\infty}\frac{2800512n+435257}{434^{2n}}
\binom{2n}{n}T_n(73,576)^2
=\frac{10406669}{2\sqrt6\,\pi}.}
\tag{1}
$$

证明中有两条曲线。一条在实积分域外，它的配平方给出一个积分为零的全导数，决定一次权重。另一条只在角点碰到积分域，贡献右端的常数。

## 从两个角得到两个积分

取 $X=\cos u,\ Y=\cos v$，用 $\langle\cdot\rangle$ 表示 $[0,\pi]^2$ 上的归一化平均。因为 $2\sqrt{576}=48$，有
$$
T_n(73,576)=\frac1\pi\int_0^\pi(73+48\cos u)^n\,du .
$$
置
$$
U=\frac{(73+48X)(73+48Y)}{217^2},\qquad
H=870-73(X+Y)-48XY .
$$
于是 $1-U=48H/217^2$，且 $0<U\le(121/217)^2<1$。由 $(1-U)^{-1/2}$ 的二项展开及其导数，(1) 左边等于
$$
\left\langle\frac{435257+964999U}{(1-U)^{3/2}}\right\rangle
=\frac{47089}{\sqrt{48}}
\left\langle\frac{6330324-4447H}{H^{3/2}}\right\rangle .
\tag{2}
$$

注意 $H(3,3)=0$。把 $3$ 送到无穷远，恰好可以消去分子中的混合项。令
$$
s=\frac{1+X}{3-X},\quad t=\frac{1+Y}{3-Y},\quad
q=s+t,\quad p=st,\quad Q=217q+242,
$$
$$
P(s)=s(1-s^2),\qquad Z=\sqrt{Q P(s)P(t)} .
$$
则 $0\le s,t\le1$，且
$$
H=\frac{4Q}{(1+s)(1+t)},\qquad
|du|=\frac{\sqrt2\,ds}{\sqrt{(1+s)P(s)}} .
$$
把 (2) 中的平均值换元，得到
$$
\begin{aligned}
\left\langle\frac{6330324-4447H}{H^{3/2}}\right\rangle
&=\frac1{\pi^2}\iint_{[0,1]^2}
\left(\frac{1582581(1+q+p)}Q-4447\right)\frac{ds\,dt}{Z}\\
&=\frac1{\pi^2}\iint_{[0,1]^2}
\frac{2431[242q+217(1+3p)]+480(61q-44)}{QZ}\,ds\,dt .
\end{aligned}
\tag{3}
$$

## 配平方

把 $q$ 固定。由于
$$
Z^2=Qp(1-q+p)(1+q+p),\qquad (s-t)^2=q^2-4p,
$$
可以寻找一条对 $p$ 为一次的曲线，让这四个因子互相配成平方。取
$$
D=13q+14,\quad E=(q-1)(q+2),\quad
A=27D^2+16E,\quad B=27D^2-16E,
$$
$$
C=313q^2+796q+484.
$$
整个构造中用到特殊数值 $217,242$ 的关键一步是
$$
\boxed{(q+2)B^2+3456q^3 D^2=(217q+242)C^2.}
\tag{4}
$$
置
$$
F=B^2+3456q(q+2)D^2,\qquad G=Fp+(q+1)B^2.
$$
在 $G=0$ 上，以下各式从定义和 (4) 直接得到
$$
\begin{aligned}
Fp&=-(q+1)B^2,&
F(1-q+p)&=-2q A^2,\\
F(1+q+p)&=3456q(q+1)(q+2)D^2,&
F(s-t)^2&=(q+2)QC^2.
\end{aligned}
$$
前三式相乘，再用第四式，便得到所需的配平方
$$
\boxed{\displaystyle Z^2=6912
\left(\frac{q(q+1)DAB(s-t)}{FC}\right)^2
\quad\text{在 }G=0\text{ 上}.}
\tag{5}
$$
由于 $B=4547q^2+9812q+5324$，在实方形上 $G>0$。这使得沿 $G=0$ 构造的有理证书可以直接积分。

## 两个全导数

对有理函数 $f(s,t)$，记
$$
\mathbf V_f=\frac1Z\big(P(s)f(s,t),\,P(t)f(t,s)\big).
$$
先取 $f=1/q$。直接微分得
$$
\operatorname{div}\mathbf V_{1/q}
=-\frac{242q+217(1+3p)}{2QZ}.
\tag{6}
$$
对第二项，取
$$
\begin{aligned}
L(q)&=339605q^3+1016466q^2+1008828q+331672,\\
N(s,t)&=(453q^2+932q+484)B+t(s+3t)L(q).
\end{aligned}
$$
由配平方 (5) 得到的证书为
$$
\boxed{\displaystyle
\operatorname{div}\mathbf V_{N/G}=\frac{44-61q}{2QZ}.}
\tag{7}
$$
验证 (7) 只需展开下列整数多项式恒等式，末尾另说明怎样从 (5) 求出 $N$。下式的求和表示写出所示一项后再加上交换 $s,t$ 的一项。
$$
\sum_{s\leftrightarrow t}
\left[(QP'(s)-217P(s))NG
+2QP(s)(N_sG-NG_s)\right]=(44-61q)G^2 .
\tag{8}
$$

对于 $G>0$ 的证书 (7)，在每条边上法向分量都趋于零。逐变量积分即可得到
$$
\iint_{[0,1]^2}\frac{61q-44}{QZ}\,ds\,dt=0.
\tag{9}
$$
事实上 $N/G$ 及其一阶导数在闭方形上有界，各偏导数项均由常数倍的 $1/Z$ 控制，故可应用 Fubini 定理。

式 (6) 只需处理原点。在方形中去掉 $q<\varepsilon$ 的三角形，四条原有边的通量仍为零。新边 $q=\varepsilon$ 上的外法向指向原点，故其通量为
$$
-\int_0^\varepsilon
\frac{P(s)+P(\varepsilon-s)}{\varepsilon
\sqrt{(242+217\varepsilon)P(s)P(\varepsilon-s)}}\,ds
\ \longrightarrow\
-\frac1{\sqrt{242}}\int_0^1\frac{dr}{\sqrt{r(1-r)}}
=-\frac{\pi}{\sqrt{242}} .
$$
这里取 $s=\varepsilon r$，用 $P(s)=s(1+O(\varepsilon^2))$ 即可。应用散度定理时可先将四条原有边向内平移，固定 $\varepsilon$ 后取极限。因此
$$
\iint_{[0,1]^2}
\frac{242q+217(1+3p)}{QZ}\,ds\,dt
=\frac{2\pi}{\sqrt{242}} .
\tag{10}
$$
由 (9)、(10)，(3) 的值为 $4862/(\pi\sqrt{242})=221\sqrt2/\pi$。代回 (2) 就得到
$$
\frac{47089}{\sqrt{48}}\frac{221\sqrt2}{\pi}
=\frac{10406669}{2\sqrt6\,\pi}.
\qquad\square
$$

## 怎样找到 (4) 和 (7)

若先取 $p=-(1+q)$，就有 $q^2-4p=(q+2)^2$，但因子 $1+q+p$ 恒为零。为保留 $q+2$ 这个因子，同时让 $p$ 和 $1+q+p$ 的乘积容易配平方，尝试
$$
G=(1+q+p)B^2+\lambda q(q+2)D^2p,\qquad F=B^2+\lambda q(q+2)D^2.
$$
在 $G=0$ 上便有
$$
\begin{aligned}
F(1-q+p)&=-2q\bigl(B^2+\tfrac{\lambda}{2}ED^2\bigr),\\
F(s-t)^2&=(q+2)\bigl((q+2)B^2+\lambda q^3D^2\bigr).
\end{aligned}
$$
要求两个括号分别等于 $A^2$ 和 $QC^2$。将第二个括号在 $q=-2$ 处求值，若 $D(-2)\ne0$，就有 $\lambda/24=(C(-2)/D(-2))^2$。把有理平方因子吸收到 $D$ 中，取方便的归一化 $\lambda=24\cdot12^2=3456$。第一个条件可用 $A-B=32E,\ A+B=54D^2$ 满足，剩下的就是 (4)。

设 $q_0=-242/217$。将 (4) 在 $q_0$ 处求值，得到 $D(q_0)=\pm108/217$ 或 $\pm4352/1953$。逐个代入 $D=D(q_0)+u(q-q_0)$，将左边除以 $Q$，比较所得四次式与二次式的平方。取 $D(q_0)=-108/217$ 时得到 $u=13$，即 $D=13q+14$。

为从 (5) 找到 (7)，记 $R=q(q+1)DAB(s-t)/(FC)$。考虑一形式
$$
\omega=\frac{P(s)N(s,t)\,dt-P(t)N(t,s)\,ds}{GZ}.
$$
希望 $d\omega$ 在 $G=0$ 的一般点没有极点。由 (5)，$R/Z$ 在两支上分别为常数 $\pm1/\sqrt{6912}$，故可令 $\omega$ 的奇异部分为 $-2(R/Z)dG/G$。这给出线性条件
$$
P(s)N(s,t)\equiv -2R\,G_t\pmod G.
\tag{11}
$$
交换 $s,t$ 即得另一分量。此处同余先清去 $FC$，再限制到曲线。以 $N=\sum_{i+j\le5}n_{ij}s^it^j$ 代入 (11)，用 $t=q-s,\ s^2=qs-p,\ p=-(q+1)B^2/F$ 约化，比较 $1,s$ 两项的系数，唯一解就是上列 $N$。最后用 (8) 直接核对全导数。整个求值只依赖显式的有理恒等式和边界积分。

作为推论，若 $I(h)$ 取[前稿](sun_vii_zh.md)的定义，则 (9) 给出
$$
\boxed{\displaystyle
\frac{I'(242/217)}{I(242/217)}
=-\frac{61}{2(44+61\cdot242/217)}
=-\frac{13237}{48620}.}
$$

[SymPy 精确核验与重建脚本](sun_vii7_square.py) 直接运行可核验 (4)–(8) 及级数归一化。加上 `--derive` 可从头求出一次式 $D$ 和证书分子 $N$。
