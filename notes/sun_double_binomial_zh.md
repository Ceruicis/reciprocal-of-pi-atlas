# 孙智伟双重二项式和的两条配平方证明

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

对应[原文猜想 1.2，式 (1.14)–(1.15)](https://arxiv.org/pdf/2505.02767#page=4)和 [MathOverflow 492147](https://mathoverflow.net/q/492147)。写
$$
a_n(c)=\sum_{i,j=0}^n\binom ni^2\binom nj^2\binom{i+j}i c^{i+j}.
$$
则
$$
\boxed{\begin{aligned}
\sum_{n\ge0}(7n+1)\frac{a_n(1/11)}{9^n}
&=\frac{5445}{104\sqrt{39}\,\pi},\\[2pt]
\sum_{n\ge0}(1365n+181)\frac{a_n(1/18)}{16^n}
&=\frac{1377}{\sqrt2\,\pi}.
\end{aligned}}
$$

## 把两个二项式和变成一个实周期

对 $h=11,18$ 取 $c=1/h,\ z_0=1/(h-2)$。设 $L_n(b)=\sum_k\binom nk^2 b^k$。取 $y=e^{i\theta}$，$b=c(1+y),\ d=c(1+y^{-1})$，则
$$
a_n(c)=\operatorname{CT}_y L_n(b)L_n(d),\qquad
L_n(b)=\left\langle(1+b+2\sqrt b\cos\varphi)^n\right\rangle_\varphi .
$$
第一式来自 $\operatorname{CT}_y(1+y)^i(1+y^{-1})^j=\binom{i+j}i$，第二式来自 $(1+\sqrt b\,e^{i\varphi})^n(1+\sqrt b\,e^{-i\varphi})^n$ 的常数项。

置 $u=\cos^2(\theta/2)$，于是 $b+d=4u/h,\ bd=4u/h^2$。记
$$
\begin{aligned}
P&=u(1-u),\\
W&=1-2z\left(1+\frac{4(h+1)u}{h^2}\right)
 +z^2\left(1-\frac{4(h-1)u}{h^2}\right)^2,\\
D(x)&=x\left((x+W)^2-\frac{256uz^2}{h^2}\right).
\end{aligned}
$$
所需的母函数为
$$
\sum_{n\ge0}a_n(1/h)z^n
=\frac1{\pi^2}\int_0^1\int_0^\infty\frac{dx\,du}{\sqrt{P D(x)}}.
\tag{1}
$$

为验证 (1)，先把 $b,d$ 当成小的正实数。对两独立的角求几何级数，先积分第二角，利用 $\langle(A+B\cos\varphi)^{-1}\rangle=(A^2-B^2)^{-1/2}$。对第一角用 $s=\tan^2(\varphi/2)$，便得
$$
\frac1\pi\int_0^\infty\frac{ds}
{\sqrt{s(l_++k_+s)(l_-+k_-s)}},
\quad
\begin{cases}
l_\pm=1-z(1+\sqrt b)^2(1\pm\sqrt d)^2,\\
k_\pm=1-z(1-\sqrt b)^2(1\pm\sqrt d)^2 .
\end{cases}
$$
令 $x=k_+k_-s$，根号内的新三次式是 $x(x^2+2Wx+W^2-64bdz^2)$，这里 $W=1-2z(1+b)(1+d)+z^2(1-b)^2(1-d)^2$。两边在 $z=0$ 的各阶系数都是 $b,d$ 的多项式，故可代回上述共轭参数。取 $\theta$ 平均即得 (1)。由于 $z_0(1+\sqrt{2/h})^4<1$，左边可在 $z_0$ 邻域逐项求导。右侧 $0\le z\le z_0$ 时 $W>16z\sqrt u/h$，由舍去 $z^2$ 项和 $u\le1$ 即得，故可沿此段解析延拓并在积分下求导。

## 选曲线并给出两个有理证书

以下 $D$ 取 $z=z_0$，$E=(z\partial_zD)|_{z=z_0}$。设权重为 $An+B$。配方的目标是
$$
D(r)=-d_0P H^2 .
\tag{2}
$$
寻找 $r$ 时，先分解 $D(x)/x$ 的常数项。两行分别含因子 $25u-121$ 和 $289u-6561$。将这两个因子各乘 $u$ 或一个一次式的平方除以 $u$，就能配成 (2)。具体数据如下。

**第一条。** $h=11,\ A=7,\ B=1,\ d_0=39$，
$$
\begin{aligned}
r&=\frac{2197u(25u-121)}{395307},&
H&=\frac{13(25u-121)(25u-64)}{970299},\\
m&=-\frac{5445}{104},&
p&=\frac{25u(u-1)}8 .
\end{aligned}
$$
**第二条。** $h=18,\ A=1365,\ B=181,\ d_0=2$，
$$
\begin{aligned}
r&=\frac{(109u+243)^2(289u-6561)}{859963392u},\\
H&=-\frac{(109u+243)(289u-6561)(289u^2-3778u+6561)}{48922361856u^2},\\
m&=1377,\qquad p=\frac{17(u-1)(1853u+19683)}{512}.
\end{aligned}
$$

两行均取
$$
U=p+\frac{mPH}{x-r},\qquad
V=mPHr'\left(\frac1{x-r}+\frac1r\right)
 +\left(2p'-p\frac{P'}P-2B\right)x ,
$$
撇号为 $u$ 导数。通分得
$$
\boxed{\partial_u\frac{U}{\sqrt{PD}}+\partial_x\frac{V}{\sqrt{PD}}
=\frac{1}{\sqrt{PD}}\left(B-\frac{AE}{2D}\right).}
\tag{3}
$$
这里 $r'$ 项消去二阶极点，(2) 的对数导数消去一阶极点。令 $V(0)=0$ 并比较无穷远首项，就得到 $V$ 的上述形式。剩下的系数确定 $p,m$。文末代码直接检验 (2) 和 (3)。

## 常数只来自左端

在 $0<u<1$，$r<0$，且 $V/\sqrt D$ 在 $x=0,\infty$ 都趋零。由 (1)、(3)，所求和乘 $\pi$ 等于 $J(1^-)-J(0^+)$，其中
$$
J(u)=\frac1\pi\int_0^\infty\frac{U\,dx}{\sqrt{P D(x)}} .
$$
两行在 $u=1$ 都有 $p=0$、$r<0$、$H$ 有界，故 $J(1^-)=0$。

第一行 $u\to0^+$ 时 $r\to0^-$，$H>0$，$p/\sqrt P\to0$。令 $a=-r$，在极点项中令 $x=ay$。由 (2)，$PH^2/a\to D_x(0)/d_0$，这里 $D_x(0)$ 取端点值。因此
$$
J(0^+)=\frac{m}{\pi\sqrt{39}}\int_0^\infty
\frac{dy}{\sqrt y(1+y)}=\frac{m}{\sqrt{39}}.
$$
第二行 $a=-r\to+\infty$。把 $1/(x+a)$ 分成 $1/a-x/[a(x+a)]$。常数部分与 $p$ 合并后
$$
p-\frac{mPH}r=-\frac{17u(u-1)(17u-10449)}{109u+243}=O(u).
$$
余项仍令 $x=ay$。由 (2)，$\sqrt P H/a^{3/2}\to1/\sqrt2$，故 $J(0^+)=-m/\sqrt2$。两次缩放均可用 $D(x)\asymp x(1+x)^2$ 给出 $1/(\sqrt y(1+y))$ 的常数倍控制。代入两行的 $m$ 即证。

## 独立核验

只需 Python 和 SymPy。

```python
import sympy as S
x,u,z=S.symbols('x u z')
R=S.Rational
P=u*(1-u)
for h in (11,18):
    if h==11:
        A,B,d,m=7,1,39,-R(5445,104)
        r=2197*u*(25*u-121)/395307
        H=13*(25*u-121)*(25*u-64)/970299
        p=25*u*(u-1)/8
    else:
        A,B,d,m=1365,181,2,1377
        r=(109*u+243)**2*(289*u-6561)/(859963392*u)
        H=-(109*u+243)*(289*u-6561)*(289*u**2-3778*u+6561)/(48922361856*u**2)
        p=17*(u-1)*(1853*u+19683)/512
    W=1-2*z*(1+4*(h+1)*u/h**2)+z**2*(1-4*(h-1)*u/h**2)**2
    D=x*((x+W)**2-256*u*z**2/h**2)
    z0=R(1,h-2)
    E=(z*D.diff(z)).subs(z,z0)
    D=D.subs(z,z0)
    assert S.cancel(D.subs(x,r)+d*P*H**2)==0
    U=p+m*P*H/(x-r)
    V=m*P*H*r.diff(u)*(1/(x-r)+1/r)+(2*p.diff(u)-p*P.diff(u)/P-2*B)*x
    def residue(V):
        return S.cancel(2*D*(U.diff(u)-U*P.diff(u)/(2*P)+V.diff(x)-B)
                        -U*D.diff(u)-V*D.diff(x)+A*E)
    assert residue(V)==0
    assert S.cancel(V.subs(x,0))==0
    print(h,S.factor(p-m*P*H/r))
```
