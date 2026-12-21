# 四条以超 Catalan 数写出的旧公式怎样对应孙智伟的级数

[对照总表](sun_public_1pi_index_zh.md) · [原来的十条公式](ten_corner_series_zh.md) · [十条公式的配平方](ten_corner_proof_zh.md) · [过角点的一条](two_angle_corner_series_zh.md)

在图谱的 SC 型里，令 $C_n=\binom{2n}n$，
$$
A_n(u,v)=\sum_{k=0}^n\frac{C_k^2C_{n-k}^2}{\binom nk}u^kv^{n-k}.
$$
原式的分母为 $(64m)^n$。孙智伟[早期清单的 (6.3)–(6.13)](https://arxiv.org/pdf/1102.5649v47#page=21)用
$$
P_n(s)=\sum_{k=0}^n C_k^2\binom{k}{n-k}s^{n-k}.
$$
若 $u+v\ne0$，则
$$
\boxed{A_n(u,v)=(u+v)^nP_n\left(\frac{-16uv}{(u+v)^2}\right).}
\tag{1}
$$
所以这两种写法逐项相同。下面三条的 $M=64m/(u+v)$，等式读作
$$
\sum_{n\ge0}\frac{C_n A_n(u,v)}{(64m)^n}L(n)
=\sum_{n\ge0}\frac{C_nP_n(s)}{M^n}L(n)=\frac{\Lambda}{\pi}.
$$

| 图谱 | 孙氏式号 | $(u,v,m)$ | $(s,M)$ | $L(n)$ | $\Lambda$ |
|---|---|---|---|---|---|
| SC06 | (6.5) | $(7,-3,25)$ | $(21,400)$ | $308n+59$ | $250\sqrt7/3$ |
| SC02 | (6.6) | $(-5,9,121)$ | $(45,1936)$ | $1932n+295$ | $363\sqrt7$ |
| SC11 | (6.11) | $(9,-11,25)$ | $(396,-800)$ | $42n+11$ | $75/2$ |

**证明 (1)。** 令 $X,Y$ 独立，密度都是 $dx/(\pi\sqrt{x(1-x)})$，并记 $F(w)={}_2F_1(1/2,1/2;1;w)$。由 Beta 积分，
$$
\mathbb E[X^k(1-X)^{n-k}]=\frac{C_kC_{n-k}}{4^n\binom nk}.
$$
于是先对 $Y$ 积分得到
$$
\begin{aligned}
\sum_{n\ge0}A_n(u,v)z^n
&=\mathbb E\frac1{1-16z\{uXY+v(1-X)(1-Y)\}}\\
&=\mathbb E\frac1{\sqrt{(1-16uzX)(1-16vz(1-X))}}\\
&=F(1-(1-16uz)(1-16vz)).
\end{aligned}
$$
最后一步置 $X=t^2/(1+t^2)$，再将 $t$ 缩放为 $\sqrt{1-16vz}\,r$。另一方面，直接对 $n-k$ 用二项式定理，$\sum P_n(s)z^n=F(16z(1+sz))$，比较零点展开即得 (1)。推导只需 $z$ 在零点附近，所得每一项是多项式恒等式。一般的逆向替换可取 $u+v=1,\ u-v=\sqrt{1+s/4}$。

**第四条只要交换指标。** 图谱 SC05 的 $(u,v,m)=(16,-25,144)$，因 $A_n$ 对称且齐次，
$$
\frac{A_n(16,-25)}{96^{2n}}=\frac{A_n(-25/16,1)}{576^n}.
$$
因此旧稿的第 5 条正是[另一篇文章 (5.8)](https://arxiv.org/pdf/2009.04379#page=18)，权重 $182n+31$，右端 $189/(2\pi)$。同分母 $576^n$ 的早期 (6.14) 用 $A_n(5,1)$，它是另一条求值，见[本次证明](sun_576_square_zh.md)。
