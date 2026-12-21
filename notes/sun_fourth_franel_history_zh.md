# 六条四次 Franel 数公式与配平方的联系

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

孙智伟在 [1103.4325v1，Remark 2.1](https://arxiv.org/pdf/1103.4325v1#page=10) 记述，他于 2011 年 3 月 5–6 日猜到以下六式，3 月 8 日得知 Cooper 已在未公开的预印本中证明。这里列入历史补表。取
$$
Y_n=\sum_{k=0}^n\binom nk^4,\qquad
\sum_{n\ge0}Y_n\frac{An+B}{M^n}=\frac{\Lambda}{\pi}.
$$

| $M$ | $An+B$ | $\Lambda$ | 配平方原式 | 倍数 $c$ |
|---:|---|---|---|---|
| −20 | $3n+1$ | $5/2$ | F2 | $8/5$ |
| −64 | $4n+1$ | $32\sqrt{15}/45$ | F4 | $45$ |
| 196 | $60n+11$ | $14\sqrt7$ | F5 | $5$ |
| −324 | $17n+3$ | $81\sqrt5/20$ | F6 | $480$ |
| 1296 | $130n+18$ | $81\sqrt2/2$ | F7 | $15$ |
| 5776 | $408n+47$ | $76\sqrt{95}/5$ | F8 | $85/9$ |

## 由三次曲线的配方推出六式

设 $Y(z)=\sum Y_nz^n$，$\theta=z\,d/dz$。用[三次曲线配方表](sun_F_square_zh.md)中的 $F_j(X)=\sum_{k=0}^j(j+2k)!X^{j-k}/((j-k)!(k!)^3)$，有
$$
\sum_{j\ge0}(aj+b)\binom{2j}j F_j(1/z)z^{2j}
=\left(\frac{3a(1+4z)}{5(1+2z)}\theta+b+\frac{4az}{5(1+2z)}\right)Y(z).
\tag{1}
$$
取 $z=1/M$，左边代入表中的 F 式，右边为 $c(A\theta+B)Y$，表中六个倍数即由此计算。例如 F8 的 $6420j+443$ 给出 $(85/9)(408n+47)$，而 $\frac{1292}9\sqrt{95}\cdot\frac9{85}=\frac{76}5\sqrt{95}$。这样六条公式均由配平方求出。

下面给出 (1) 的有限验证。按 $n=j+k$ 合并同幂，置
$$
T(n,k)=\binom{2n-2k}{n-k}\frac{(n+k)!}{(k!)^3(n-2k)!},\quad
U_n=\sum_kT(n,k),\quad V_n=\sum_k(n-k)T(n,k).
$$
求和范围为 $0\le k\le\lfloor n/2\rfloor$，其余项为零。记 $\Delta_k h=h(k+1)-h(k)$，直接约分有
$$
(2n-5k)T(n,k)-(2n+2+10k)T(n-1,k)
=\Delta_k\left(\frac{6k^3}{n(n+k)}T(n,k)\right).
$$
求和得
$$
5V_n+10V_{n-1}=3nU_n+(12n-8)U_{n-1}\qquad(n\ge1).
$$
最后核对 $U_n=Y_n$。对任一数组 $E$，写
$$
\begin{aligned}
\mathcal L E(n,k)={}&n^3E(n,k)-2(2n-1)(3n^2-3n+1)E(n-1,k)\\
&-4(n-1)(4n-5)(4n-3)E(n-2,k).
\end{aligned}
$$
当 $n\ge2$，以下两式都只需除以 $E(n,k)$，通分即可检验，
$$
\mathcal L E(n,k)=\Delta_k(R(n,k)E(n,k)).
$$
对 $E=T$ 取
$$
R=\frac{2k^3\big[(12n-8)k^2-(36n^2-38n+10)k+24n^3-32n^2+11n\big]}
{(k+n)(k+n-1)(2k-2n+1)}.
$$
对 $E=\binom nk^4$，令 $j=n-k$ 并取
$$
R=-\frac{k^4}{n^4}
\left(n^3+4n^2j+10nj^2+20j^3+
\frac{2(4n-3)j^4(3n-5+2j)}{(n-1)^3}\right).
$$
两式端项均为零，两列和的初值同为 $1,2$，故相等。由 $Y_n\le16^n$ 可知 $|z|<1/16$ 时 (1) 绝对收敛，所有代入均在此范围。

## 另一种直接配方

前五式还可以从 $Y_n$ 本身入手。常数项
$$
Y_n=\operatorname{CT}\big[(1+x)(1+y)(1+w)(1+1/(xyw))\big]^n
$$
中令 $x=e^{i(\theta+\phi)},\ y=e^{i(\theta-\phi)},\ w=e^{i(\psi-\theta)}$，括号即为 $4(t+\cos\phi)(t+\cos\psi)$，其中 $t=\cos\theta$。先求和再积去 $\psi$，对 $\phi$ 作半角代换，最后取 $u=t^2$。由此得到[配平方引理 (2)](sun_vii_ix_complete_zh.md)的积分，取 $R=1$，$\xi=4/M$，
$$
a=(1-\xi(u+1))^2-4\xi^2u,\qquad b=(1-\xi(u-1))^2,
\quad C=B,\quad J_g=A(1-g-\xi^2(u-1)^2).
$$
确切地说，令 $U_\pm=1-\xi(t\pm1)^2,\ L=1-\xi(t^2-1)$，半角变量 $h=\tan^2(\phi/2)$ 下的根号为 $\sqrt{h(U_++Lh)(L+U_-h)}$。作 $x=LU_-h$ 后两根为 $-a,-b$，$J_g$ 来自对参数的对数导数。

在 $r(r+a)(r+b)=-\delta u(1-u)H^2$ 中取 $H(0^+)>0$，即在零点右邻域为正。下列五条曲线各自满足引理 (5)。首行通量为 $1$，其余均为 $-1/\sqrt\delta$。乘上 $\mu$ 就得到表中的值。

| $M$ | $r$ | $\delta$ | $\mu$ |
|---:|---|---:|---:|
| −20 | $4(u-1)(u+4)/25$ | 1 | $5/2$ |
| −64 | $-u(u+9)^2(u+15)/(64(2u+3)^2)$ | 15 | $-32/3$ |
| 196 | $u(u-36)(u+20)^2/(343(3u+4)^2)$ | 7 | $-98$ |
| −324 | $-u(u+80)(u^2+64u+340)^2/(6561(u^2+24u+20)^2)$ | 5 | $-81/4$ |
| 1296 | $\dfrac{8u(u-361)(u-325)^2(u+95)^2(7u+25)^2}{6561(17u^3-23419u^2-414525u-225625)^2}$ | 2 | $-81$ |

第六式用上面的 F8 配方即可。
