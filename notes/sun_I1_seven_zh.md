# 孙智伟的第一条三项式猜想，一条七次配方

[总表](sun_public_1pi_index_zh.md) · [第 128 条 I1](sun_register_a_zh.md) · [一般方法](sun_pairing_I_V_zh.md)

孙智伟在[2011 年 1 月 13 日给数论邮件组的信，见转录](https://groups.google.com/g/sci.math.symbolic/c/jFvHsbQmLbE)中写出了这条猜想。记 $T_n=[X^n](X^2+X+16)^n$，要证
$$
\boxed{S=\sum_{n\ge0}(30n+7)\binom{2n}n^2\frac{T_n}{(-256)^n}
=\frac{24}{\pi}.}
$$
这个例子中，乘积公式的两个周期可以放到同一条有理系数的曲线上。右端的 $24$ 会提示应该寻找几次配方。

## 先把两个周期放到同一条曲线上

取 $F(t)={}_2F_1(1/2,1/2;1;t)$，$L(t)=t(1-t)F'(t)/F(t)$，$\delta=i\sqrt7$。由 [Brafman 乘积公式](https://archive.mpim-bonn.mpg.de/id/eprint/1075/1/preprint_2011_36.pdf#page=6)，有
$$
\begin{aligned}
\sum_{n\ge0}\frac{(1/2)_n^2}{(n!)^2}T_n z^n&=F(x)F(y),\\
R&=\sqrt{1-2z-63z^2},\\
x&=(1-R-3\delta z)/2,\qquad y=(1-R+3\delta z)/2 .
\end{aligned}
$$
从 $0$ 到 $-1/16$ 取 $R>0$，$x,y$ 互为共轭且 $|x|,|y|<1$。因 $z x'=x(1-x)/R$，$y$ 也一样，先施 $30z\partial_z+7$ 再令 $z=-1/16$，得
$$
x=\frac{1+3\delta}{32},\quad y=\bar x,\quad R=\frac{15}{16},\quad
S=F(x)F(y)\{7+32[L(x)+L(y)]\}.
\tag{1}
$$

写 $U=X+(1+t)/3$，$D_t(X)=U(U-1)(U-t)$。以 $dv=dX/(2\sqrt{D_t(X)})$ 沿围绕 $U=0,t$ 的闭路积分，取
$$
\omega_t=\int dv=\pi F(t),\qquad \eta_t=\int X\,dv,\qquad
L(t)=-\frac{1-2t}{6}-\frac{\eta_t}{2\omega_t}.
\tag{2}
$$
事实上置 $U=ts$，第一式就是 Euler 积分，权为 $ds/\sqrt{s(1-s)(1-ts)}$。将 $2\sqrt{s(1-s)/(1-ts)}$ 的导数从 $0$ 积到 $1$，说明 $(1-t)s/(1-ts)$ 和 $1-s$ 的加权积分相同。对 $F$ 求导即得 (2)。

由 $y=x/(x-1)$ 及 Pfaff 变换，$F(y)=\sqrt{1-x}\,F(x)$。令
$$
a=\frac{21+\delta}{224},\qquad D(X)=X^3-35X-98.
$$
直接展开有
$$
D_y(aX)=a^3D(X),\qquad D_x(\bar a X)=\bar a^3D(X),
\qquad 1-x=\bar a/a .
$$
因而 $\Omega=\sqrt a\,\omega_y=\sqrt{\bar a}\,\omega_x$ 是 $D$ 的同一个周期，平方根取主值。以 $\wp'^2=4D(\wp)$ 归一化，记 $\eta(\lambda)=\int_{v_0}^{v_0+\lambda}\wp(v)\,dv$，路径避开极点。此积分只依赖周期 $\lambda$，因为极点留数为零。写 $\eta=\eta(\Omega)$，则
$$
\frac{\eta_y}{\omega_y}=a\frac\eta\Omega,\qquad
\frac{\eta_x}{\omega_x}=\bar a\frac\eta\Omega .
$$
在 (1) 中用 (2)，再用 $|a|^{-1}=4\sqrt7,\ a+\bar a=3/16$，得到
$$
\boxed{S=-\frac{12\sqrt7}{\pi^2}\,\Omega(\eta+\Omega).}
\tag{3}
$$

## 为什么试七次

试取 $\lambda=i\sqrt N$。要使 (3) 变成周期行列式，希望 $\lambda\Omega$ 也是周期，且
$$
\lambda\eta(\lambda\Omega)=N\eta+2N\Omega.
\tag{4}
$$
因为 [Legendre 关系](https://dlmf.nist.gov/23.2.E14) 在整周期下给出
$$
\Omega\eta(\lambda\Omega)-\lambda\Omega\eta=2\pi i k,\qquad k\in\mathbb Z,
$$
若 (4) 成立，乘上 $\lambda$ 即得 $2N\Omega(\eta+\Omega)=-2\pi k\sqrt N$。于是 $S=12k\sqrt{7/N}/\pi$。为与所猜的 $24/\pi$ 相容，需 $7k^2=4N$。最小的正整数选择是 $N=7$。下面直接证明这个选择可行，最后独立确定整数 $k$。

## 构造并核验配方

令 $H$ 为首一三次多项式，取
$$
g=\frac{2H'}H,\qquad f=7X+14-2Dg'-D'g .
$$
这是为 (4) 所作的选择，因为 $2Dg'+D'g$ 在 $X=\wp(v)$ 后是周期函数 $\wp'(v)g(\wp(v))/2$ 的导数。剩下的任务是配出
$$
\boxed{D(X) f'(X)^2=f(X)^3-1715 f(X)+33614.}
\tag{5}
$$
怎样试出 $H$？七次映射形如 $f=P/H^2$，分母的三个根对应三个成对的非零核点横坐标。也可以直接把这个形状当作试探。由 (5) 先在无穷远比较 $X^2,X,1$ 的系数，得
$$
f=X+336/X-4816/X^2+O(X^{-3}).
$$
写 $H=X^3+hX^2+bX+c$，定义式给出常数项 $14-2h$，故 $h=7$。接着 $X^{-1}$ 和 $X^{-2}$ 的系数为 $84-12b$ 和 $-3136+210b-30c$，从而
$$
H=X^3+7X^2-21X-91.
$$
将这个 $H$ 代回就可直接核对 (5)。具体地，
$$
\begin{aligned}
P=H^2 f={}&X^7+14X^6+343X^5-588X^4\\
 &-24353X^3-120050X^2-285719X-422576,\\
D(P'H-2PH')^2={}&P^3-1715PH^4+33614H^6 .
\end{aligned}
$$

令 $R_0=-f/7$，则 (5) 就是 $D(X)R_0'(X)^2=-7D(R_0(X))$。由无穷远局部逆积分和 $R_0(X)\sim-X/7$，得到
$$
R_0(\wp(v))=\wp(\delta v).
$$
所以 $\delta\Omega$ 确为周期。沿平移后的一个 $\Omega$ 周期积分，$f$ 的定义和 $f(\wp(v))=-7\wp(\delta v)$ 分别给出 $7\eta+14\Omega$ 和 $\delta\eta(\delta\Omega)$，故 (4) 成立。

最后 $S=12k/\pi$。前四项之和为 $7772135/1048576$，在 $7$ 与 $15/2$ 之间。由二项式系数的相邻比可归纳出 $\binom{2n}n^2\le16^n/(3n+1)$，而 $T_n$ 是 $(1+8\cos\theta)^n$ 的角平均，故余项绝对值至多
$$
10\sum_{n\ge4}(9/16)^n<5/2.
$$
于是 $9/2<S<10$，唯一可能的整数是 $k=2$，这就证明了原式。
