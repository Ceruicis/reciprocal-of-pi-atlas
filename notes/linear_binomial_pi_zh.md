# 带组合数内和的 $1/\pi$ 级数

前两条的权重只含外层指标。第一条用对角求和，第二条用生成函数换元。

$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(\tfrac12)_n^3}{(1)_n^3}\frac{2n+1}{4^n}
\sum_{k=0}^{n+1}\binom{n+1}{k}
\frac{(n-\tfrac12)_k}{(-n-\tfrac12)_k}
\left(-\frac23\right)^k
=\frac4{\sqrt3\,\pi}.}
\tag{1}
$$

$$
\boxed{\displaystyle
\sum_{n\ge0}(112n+3)\left(\frac{63^7}{64^8}\right)^n
\sum_{k=0}^n\binom{8n-k}{n-k}\frac{\binom{2k}k^3}{4^k}
=\frac{96}{\pi}.}
\tag{2}
$$

若要显出第二条的七个上参数，用
$$
\binom{8n-k}{n-k}=\binom{8n}n\frac{\binom nk}{\binom{8n}k},
\qquad
\left(\frac{63^7}{64^8}\right)^n\binom{8n}n
=\left(\frac{3^{14}}{2^{24}}\right)^n
\frac{\prod_{j=1}^7(j/8)_n}{(1)_n\prod_{j=1}^6(j/7)_n}.
$$

## 对角求和

令 $b_j(t)=(a)_jt^j(1-t)^a/j!$，$a>0$，并取
$$
F(x)=\sum_{m\ge n\ge0}b_m(u)b_n(v),\qquad u=u(x),\ v=v(x)\in(0,1).
$$
由 $t(1-t)b_j'=jb_j-(j+1)b_{j+1}$，两次求和只留下对角项
$$
F'=\sum_{n\ge0}b_n(u)b_n(v)
\left(\frac{nu'}{u(1-u)}-\frac{(n+a)v'}{1-v}\right).
$$
以下两次代入均有 $F(0+)=0,\ F(1-)=1$。事实上 $\sum b_j=1$，在左端 $F\le1-b_0(u)+b_0(v)\to0$，在右端 $F\ge b_0(v)\to1$。开区间内可局部逐项求导，所得非负项可逐项积分。

先取 $a=1/2,\ u=x,\ v=1-(1-t)x$，其中 $0\le t<1$。写 $c_n=(1/2)_n/n!$，$p=x(1-x+tx)$，则
$$
\frac1{\sqrt{1-t}}=\sum_{n\ge0}c_n^2\int_0^1
\frac{p^n}{\sqrt{x(1-x)}}[n+(n+\tfrac12)(1-x)]\,dx .
$$
展开 $(1-x+tx)^n$，用贝塔积分得到
$$
\sum_{n\ge0}\frac{c_n^3}{4^n}\sum_{k=0}^n
\binom nk\frac{(n+\tfrac12)_k}{(\tfrac12-n)_k}
(-t)^k(6n-2k+1)=\frac4{\pi\sqrt{1-t}}.
\tag{3}
$$

取 $t=2/3$。将式 (1) 的内层通项记作 $B_k$，保留 $n$ 固定。由
$$
3(k+1)(n+\tfrac12-k)B_{k+1}
=2(n+1-k)(n-\tfrac12+k)B_k
$$
对 $0\le k\le n$ 求和得
$$
\sum_{k=0}^{n+1}k(6n-2k+3)B_k
=4(n+1)(n-\tfrac12)\sum_{k=0}^{n+1}B_k .
$$
而式 (3) 中除去权重的内层通项为
$\frac{3(n+1/2)}{2(n+1)(n-1/2)}(k+1)B_{k+1}$。故式 (3) 的内和正好是 $3(2n+1)\sum B_k$，即得 (1)。

## 生成函数换元

式 (3) 取 $t=0$ 给出 $(6zH'(z)+H(z))|_{z=1/4}=4/\pi$，其中 $H(z)=\sum c_n^3z^n$。令 $z=w(1-w)^7$，取 $w(0)=0$ 的逆支。因 $dz/z=(1-8w)dw/(w(1-w))$，换元提取系数得
$$
[z^n]\frac{H(16w)}{1-8w}
=[w^n]\frac{H(16w)}{(1-w)^{7n+1}}
=\sum_{k=0}^n\binom{8n-k}{n-k}\frac{\binom{2k}k^3}{4^k}.
$$
逆支的幂级数系数非负，由 Lagrange 反演得 $[z^n]w=\binom{8n-2}{n-1}/n$（$n\ge1$），收敛半径为 $7^7/8^8$。取 $w=1/64$ 时 $16w=1/4$，上述复合级数在此点附近绝对收敛。由链式法则
$$
\left.(112z\partial_z+3)\frac{H(16w)}{1-8w}\right|_{w=1/64}
=24\left.(6z\partial_z+1)H(z)\right|_{z=1/4}
=\frac{96}\pi.
$$

## 另一条含 $k$ 的一次权重

$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(\tfrac14)_n^2(\tfrac12)_n}{(1)_n^3\,2^n}
\sum_{k=0}^n\binom nk\frac{(n+\tfrac12)_k}{(n+1)_k}
\frac{10n-6k+1}{8^k}=\frac4\pi.}
\tag{4}
$$

在对角求和式中取 $a=1/4,\ u=1-(1-x)^2,\ v=1-x^2$。令 $y=x(1-x)$，则 $uv=y(2+y)$。将 $x$ 与 $1-x$ 的被积式取平均后，
$$
1=\sum_{n\ge0}\frac{(\tfrac14)_n^2}{(1)_n^2}
\int_0^1\frac{[y(2+y)]^n}{\sqrt y}
\left(n+\tfrac14+\frac{3n}{2+y}\right)\,dx .
$$
展开 $(2+y)^n$，括号将第 $k$ 项乘以 $n+1/4+3(n-k)/2$。代入 $\int_0^1 y^{m-1/2}dx=\pi c_m/4^m$ 即得 (4)。

有理部分和核验程序
