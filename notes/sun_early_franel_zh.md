# 早期清单猜想 3 的 38 个写法

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[孙智伟清单第 12–15 页](https://arxiv.org/pdf/1102.5649v47#page=12)列出 (3.11)–(3.28) 和九个带撇版本。其中 3.24 的历史证明见 [Rogers–Straub](https://arxiv.org/abs/1210.2373)。下面将这 27 个写法归约到 18 个周期点。只需在已有 IV 型证明之外验证两个点。特别注意 3.28 的条件收敛。

设 $C_n=\binom{2n}n$，$T_n(b,c)=[X^n](X^2+bX+c)^n$，并写
$$
f_n(y)=\sum_{k=0}^n\binom nk^2\binom{2k}n y^k,\qquad
f_n^\pm(x)=x^{-n} f_n(\pm x^2),\qquad
g_n(y)=\sum_{k=0}^n\binom nk^2 C_k y^k .
$$
下表每行表示 $\sum_{n\ge0}(An+B)C_n K_n(x)/M^n=\Lambda/\pi$。

| 式 | $K$ | $x$ | $M$ | $An+B$ | $\Lambda$ | 所用点 |
|---|---|---:|---:|---|---|---|
| 3.11 | $f^+$ | $6$ | $240$ | $19n+3$ | $35\sqrt{6}/4$ | IV5 |
| 3.12 | $f^+$ | $14$ | $289$ | $135n+8$ | $6647/14$ | A |
| 3.13 | $f^+$ | $14$ | $2800$ | $297n+41$ | $325\sqrt{14}/8$ | IV11 |
| 3.14 | $f^+$ | $21$ | $576$ | $770n+79$ | $468\sqrt{7}$ | IV9 |
| 3.15 | $f^+$ | $36$ | $46800$ | $209627n+22921$ | $58275\sqrt{26}/4$ | IV13 |
| 3.16 | $f^+$ | $45$ | $2304$ | $322n+41$ | $3456\sqrt{7}/35$ | IV10 |
| 3.17 | $f^+$ | $76$ | $439280$ | $205868n+18903$ | $1112650\sqrt{19}/81$ | IV17 |
| 3.18 | $f^+$ | $175$ | $-29584$ | $8851815n+1356374$ | $1349770\sqrt{7}$ | IV21 |
| 3.19 | $f^+$ | $300$ | $5616$ | $12980n-2303$ | $34398\sqrt{3}$ | IV14 |
| 3.20 | $f^+$ | $1156$ | $28880$ | $1391n+21$ | $229957\sqrt{10}/324$ | IV16 |
| 3.21 | $f^+$ | $1176$ | $20400$ | $68572n-34329$ | $82450\sqrt{51}$ | IV15 |
| 3.22 | $f^+$ | $12321$ | $243360$ | $930886n-159493$ | $5636826\sqrt{95}/19$ | IV18 |
| 3.23 | $f^-$ | $15/16$ | $48$ | $182n+51$ | $552/5$ | IV1 |
| 3.24 | $f^-$ | $8$ | $480$ | $1054n+233$ | $520$ | IV2 |
| 3.25 | $f^-$ | $18$ | $5760$ | $224434n+32849$ | $93600$ | IV3 |
| 3.26 | $f^-$ | $9/8$ | $-48$ | $170n+41$ | $78\sqrt{6}$ | IV19 |
| 3.27 | $f^-$ | $225/16$ | $-288$ | $15470n+1063$ | $37044\sqrt{2}$ | IV20 |
| 3.28 | $g$ | $-20$ | $324$ | $16n+5$ | $189/25$ | B |
| 3.11' | $g$ | $36$ | $1444$ | $720n+113$ | $2527\sqrt{15}/12$ | IV5 |
| 3.12' | $g$ | $196$ | $4050$ | $17n+1$ | $15525\sqrt{7}/686$ | A |
| 3.13' | $g$ | $196$ | $39204$ | $3920n+541$ | $42471\sqrt{7}/56$ | IV11 |
| 3.14' | $g$ | $441$ | $12100$ | $2352n+241$ | $39325\sqrt{3}/18$ | IV9 |
| 3.15' | $g$ | $1296$ | $1684804$ | $18139680n+1983409$ | $109091059\sqrt{2}/24$ | IV13 |
| 3.17' | $g$ | $5776$ | $33385284$ | $944607040n+86734691$ | $1071111195\sqrt{95}/38$ | IV17 |
| 3.18' | $g$ | $30625$ | $-5177196$ | $35819000n+5488597$ | $3315222\sqrt{19}$ | IV21 |
| 3.24' | $g$ | $-64$ | $3844$ | $5440n+1201$ | $12493\sqrt{15}/18$ | IV2 |
| 3.25' | $g$ | $-324$ | $103684$ | $1505520n+220333$ | $1684865\sqrt{5}/6$ | IV3 |

## 将平方下标移到三项式系数上

记 $U(q,y)=\sum C_n f_n(y)q^n$，$H(b,c,t)=\sum C_n^2 T_{2n}(b,c)t^n$，$\theta=t\partial_t$。核心是
$$
\begin{aligned}
U(q,y)
&=\sum_{k\ge0} C_k^2(yq)^k\,{}_2F_1(-k,k+1/2;1;-4q)\\
&=\sum_{k\ge0} C_k^2(yq)^k P_{2k}(\sqrt{1+4q})=H(b,c,t),\\
b^2&=c(4+1/q),\qquad t=yq^2/c .
\end{aligned}
\tag{1}
$$
第一行在 $f_n$ 中令 $n=k+j$，约掉阶乘即可。第二行是 Legendre 多项式的二次表示，代入 Legendre 方程并在 $q=0$ 比较常数即可验证。末步用 $T_n(b,c)=(b^2-4c)^{n/2}P_n(b/\sqrt{b^2-4c})$。沿 (1) 保持 $c,y$ 固定，
$$
q\partial_q U=2\theta H-\frac{c}{2bq}\partial_b H .
\tag{2}
$$
由 Vandermonde 恒等式 $g_n(y)=\sum_{j\le n}\binom nj f_j(y)$。求和后有
$$
\sum C_n g_n(y)z^n=(1-4z)^{-1/2}U\left(\frac z{1-4z},y\right).
\tag{3}
$$
因此每行的目标均可写成 $R(EU+Dq\partial_q U)$，具体取

| 核 | $q$ | $y$ | $R$ | $E$ | $D$ |
|---|---|---|---|---|---|
| $f^\pm$ | $1/(Mx)$ | $\pm x^2$ | $1$ | $B$ | $A$ |
| $g$ | $1/(M-4)$ | $x$ | $\sqrt{1+4q}$ | $B+2Aq$ | $A(1+4q)$ |

取末栏 IV 型的 $(b,c,t=1/M_{\rm IV})$，用[一阶约化系数表](sun_primed_S_check_zh.md)中的 $\partial_b H=jH+l\theta H$。令 $v=-cD/(2bq)$，则每行变成
$$
R\big((E+vj)H+(2D+vl)\theta H\big).
\tag{4}
$$
对照 [IV 型主式](sun_periods_zh.md) $ (A_0\theta+B_0)H=\Lambda_0/\pi$，代入表中有理数分别得到 $A_0(E+vj)=B_0(2D+vl)$ 和 $R(2D+vl)\Lambda_0=A_0\Lambda$。例如 3.24 对应 IV2，(4) 是 $767H/3+4420\theta H/3$，即 IV2 的 $13/3$ 倍，给出 $520/\pi$。九条带撇式由同一行的 (3) 得到。

## 两个另外的周期点

[另一种配平方证明](sun_pairing_I_V_zh.md)将以下 A、B 两点和 IV 型的 21 个点一起处理。[配方附录](sun_pairing_I_V_check_zh.md)验证了下表中的求值与参数导数。

| 点 | $(b,c,1/t)$ | $(j,l)$ | 已化简的主式 |
|---|---|---|---|
| A | $(90,2,167042)$ | $(8/6069,47/2312)$ | $\theta H=68/(21\pi)$ |
| B | $(18,1,-5120)$ | $(-1/120,1/20)$ | $(\theta+1/4)H=2/(3\sqrt5\,\pi)$ |

沿用[IV 型乘积展开及变换验证](sun_periods_zh.md) $H=W F(X)F(Y)$，$F={}_2F_1(1/2,1/2;1;\cdot)$。A 满足 $X+Y=1$，使用七次变换。B 满足 $Y=1/2$，使用五次变换。下面的短代码按前稿的有理代数核验两点，调用[该稿的核验程序](sun_iv.py)。设 $L(s)=s(1-s)F'(s)/F(s)$，则 $L(Y)=mL(X)-h$。A 用 $L(X)+L(Y)=1/(\pi F(X)F(Y))$。B 用 $2L(Y)=1/(\pi F(Y)^2)$ 和 $F(X)^2/F(Y)^2=m/5$。两点取正号都由 $W>0$ 及下方代码所验的导数系数给出。一阶系数 $(j,l)$ 由[变体稿的式 (6)](sun_primed_S_zh.md)求得。

```python
import sys
from pathlib import Path
if Path("sun_iv.py").is_file():
    sys.path.insert(0,str(Path(".").resolve()))
from sun_iv import points4, tau
from flint import ctx as flint_ctx
flint_ctx.prec=768  # Restore the precision needed for the branch test after other examples.
for row,n in [((90,2,167042,0,1,'1'),7), ((18,1,-5120,0,1,'1'),5)]:
    x,y,_,w,a,b,c = points4(row,False)
    X,Y,_,W,A,B,C = points4(row,True)
    assert W>0 and C>0
    m,h = tau(2,n,x,y,X,Y)
    if n==7:
        assert not (x+y-1) and B>0
        v = (b+c*m)/(1+m)
        assert not (a+(v-c)*h)
        assert not (w*v**2*441-4624)
    else:
        assert not (2*y-1) and not b
        assert not (4*a+1)
        assert not (w*c**2*m*45-80)
```

代入 (4)，3.12 成为 $(1173/8)\theta H$，3.28 成为 $R(126/5)(\theta+1/4)H$。B 点的 $H$ 指沿负轴延拓的角平均，不能在这里把 IV 的幂级数逐项相加。

## 收敛与 (3.28) 的边界

除 3.28 外，所有 $f^\pm$ 行满足
$16|yq|(\sqrt{1+4|q|}+2\sqrt{|q|})^2<1$，这是 (1) 展开后对 $q,y$ 取绝对值得到的几何上界。九条带撇式满足 $4(1+2\sqrt{|x|})^2<|M|$，可直接对 (3) 左端取绝对值。相应的 (1) 右端在评价点绝对收敛。用于 (3) 的径向路径上，若 $yq\ge0$ 且 $q\ge0$，右端的角平均自变量从零单调增加且终点小于一。若 $yq<0$ 且 $q>0$，它沿负实轴。余下的 $q<0$ 行可从原点继续，Legendre 参数在 $[0,1]$，且 $16|yq|<1$。

对 3.28 令 $z=1/324$。取独立的均匀角 $\phi,\psi\in[0,\pi]$，写 $U=40(1+\cos\phi)$，
$$
\zeta=\frac{1-U+2i\sqrt U\cos\psi}{81}.
$$
展开两项 $(1+i\sqrt U e^{\pm i\psi})^n$ 并取平均，得到 $g_n(-20)/81^n=\mathbb E\zeta^n$。有 $|\zeta|\le1$ 且 $|1-\zeta|\ge80/81$。从
$$
81^2(1-|\zeta|^2)=(80-U)(82+U)+4U\sin^2\psi
$$
可知 $\mathbb E|\zeta|^n=O(1/n)$，因为在 $U\ge40$ 时两角各给一个高斯积分界，余下部分指数衰减。令 $a_n=(16n+5)C_n/4^n$。由比值 $a_n=O(\sqrt n)$，$a_n-a_{n-1}=O(n^{-1/2})$。将有限尾和乘以 $1-\zeta$，相邻项相减后取平均，尾和为 $O(N^{-1/2})$。故原级数收敛，其值等于 Abel 极限。

在 (1) 的积分表示中，若 $q>0,y=-20$，可把 $H$ 写为对 $\phi$ 的平均
$$
F\left(16yq\left(\sqrt{1+4q}+2\sqrt q\cos\phi\right)^2\right).
$$
自变量非正，故极限和微分均合法。这就证明了 3.28 使用 (4) 的步骤。

## 同一清单的另外十一条

[原文 (3.1)–(3.10)](https://arxiv.org/pdf/1102.5649v47#page=12) 的 $W_n$ 和下面 (3.29) 的内和均已包含在 I、IV 型周期中。

$$
W_n(x)=\sum_{k=0}^n\binom{n+k}{2k}C_k^2 C_{n-k} x^{-n-k},
\qquad
\sum_{n\ge0}(An+B)W_n(x)=\Lambda/\pi .
$$

| 式 | $x$ | $An+B$ | $\Lambda$ | 点 |
|---|---:|---|---|---|
| 3.1 | $-8$ | $8n+3$ | $28\sqrt{3}/9$ | IV4 |
| 3.2 | $12$ | $8n+1$ | $26\sqrt{3}/3$ | IV4 |
| 3.3 | $-16$ | $24n+7$ | $8\sqrt{3}$ | IV7 |
| 3.4 | $20$ | $360n+51$ | $210\sqrt{3}$ | IV7 |
| 3.5 | $-28$ | $21n+5$ | $63\sqrt{2}/8$ | IV8 |
| 3.6 | $32$ | $7n+1$ | $11\sqrt{2}/3$ | IV8 |
| 3.7 | $-100$ | $195n+31$ | $275\sqrt{6}/8$ | IV12 |
| 3.8 | $104$ | $39n+5$ | $91\sqrt{6}/12$ | IV12 |
| 3.9 | $-196$ | $2856n+383$ | $637\sqrt{3}$ | IV6 |
| 3.10 | $200$ | $14280n+1681$ | $3350\sqrt{3}$ | IV6 |

记 $z$ 是单独用来产生权重的变量。把 $n$ 换成 $k+j$，由 Euler 变换有
$$
\sum_{j\ge0}C_j\binom{2k+j}j z^j
=(1-4z)^{-2k-1/2}{}_2F_1(-2k,1/2;1;4z)
=(1-4z)^{-2k-1/2} T_{2k}(1-2z,z^2).
$$
末步是 $(1-4z\sin^2\phi)^{2k}$ 的角平均。于是
$$
\sum_{n\ge0} W_n(x)(xz)^n=(1-4z)^{-1/2}
H\left(\epsilon(1/z-2),1,\frac{z^3}{x(1-4z)^2}\right),\qquad \epsilon=\operatorname{sgn}(x).
$$
在 $z=1/x$ 处施以 $Az\partial_z+B$。若 $\partial_b H=jH+l\theta H$，所求为
$$
\sqrt{\frac{x}{x-4}}
\left[B+\frac{2A}{x-4}-A|x|j+A\left(3+\frac{8}{x-4}-|x|l\right)\theta\right] H.
$$
按表中对序，$(j,l)$ 分别为
$$
(1/240,7/60),\quad(1/1440,7/120),\quad
(1/6720,19/560),\quad(1/265200,217/22100),\quad
(1/1940400,817/161700).
$$
代入即为各 IV 行的常数倍。为说明原级数的收敛，令 $\xi=xz$，另将母函数写成 $u=\sin^2\phi$ 的角平均
$$
\left\langle\frac{1}{1-4\xi u/x}
F\left(\frac{16\xi}{x^2(1-4\xi u/x)^2}\right)\right\rangle .
$$
当 $|\xi|\le 1$ 时自变量模至多为 $16/(|x|-4)^2$。等号达到一只可能在 $x=-8,\ \xi=-1,\ u=1$，此时自变量为 $-1$。故这项平均在闭单位圆盘的邻域解析。上述变换先在零点附近成立，再沿 $\xi\in[0,1]$ 使用，此时 $H$ 的自变量满足 $16(b+2)^2|t|<1$。

最后设 $J(b,t)=\sum C_k^2T_k(b,1)t^k$。对 (3.29) 令 $n=k+j$，有
$$
\begin{aligned}
\sum_{n\ge0}z^n\sum_{k\le n}\binom nk\binom{2k}n C_k C_{n-k}3^{2k-n}
&=\sum_{k\ge0}C_k^2(3z)^k\sum_{j=0}^k\binom kj C_j(z/3)^j\\
&=J(2+3/z,z^2).
\end{aligned}
$$
在 $z=1/64$ 取 $21z\partial_z+1$，由 I3 的 $\partial_bJ=J/2240+\theta J/224$ 得
$$
(1+42\theta-4032\partial_b)J
=\tfrac45(30\theta-1)J=64/\pi .
$$
此处 $16\cdot196/4096<1$ 保证求导合法。
