# 孙智伟 VII2 和 VII7 归结到同一个周期

**下文给出两条等价约化及其微分方程。两条公式均已由二角配平方得到，分别见 [VII2 证明](sun_vii2_square_zh.md)和 [VII7 证明](sun_vii7_square_zh.md)。**

[孙智伟的原表，第 29 页](https://arxiv.org/pdf/1102.5649v47#page=29)中，VII 型写成
$$
\sum_{n\ge0}(A+Bn)\binom{2n}n\frac{T_n(b,c)^2}{M^n}=\frac{C}{\pi},
\qquad T_n(b,c)=[x^0](b+x+c/x)^n.
$$

| 编号 | $A$ | $B$ | $b$ | $c$ | $M$ | $C$ |
|---|---:|---:|---:|---:|---:|---:|
| VII2 | 5 | 24 | 4 | 9 | $28^2$ | $49(\sqrt3+\sqrt6)/9$ |
| VII7 | 435257 | 2800512 | 73 | 576 | $434^2$ | $10406669/(2\sqrt6)$ |

[Zudilin 的定理 1、2](https://arxiv.org/pdf/1210.2493#page=2)所用曲线对应 $cM=(b^2-3c)^2$。这两行另有共同关系
$$
M=4(b\pm6\sqrt c)^2,
$$
VII2 取负号，VII7 取正号。

令 $d\mu(s)=ds/\sqrt{s(1-s^2)}$，并置
$$
I(h)=\int_0^1\int_0^1\frac{d\mu(s)\,d\mu(t)}{\sqrt{h+s+t}},\qquad h>0.
$$
则两条猜想分别等价于
$$
\boxed{-\frac{40}{49} I'(2/7)-\frac{2}{21} I(2/7)=\frac{\pi\sqrt7}{3}}\qquad\text{(VII2)}
$$
和
$$
\boxed{\frac{I'(242/217)}{I(242/217)}=-\frac{13237}{48620}}\qquad\text{(VII7)} .
$$
第二条的全部 $\pi$ 项都在约化中抵消了。

## 二角积分

写 $X=\cos u,\ Y=\cos v$，用尖括号表示两角在 $[0,2\pi]^2$ 上的平均。两行分别取 $\varepsilon=-1,+1$。令
$$
U=\frac{4(b+2\varepsilon\sqrt c\,X)(b+2\varepsilon\sqrt c\,Y)}M.
$$
由中心二项式的生成函数，原级数左边等于
$$
\left\langle\frac{A+(B/2-A)U}{(1-U)^{3/2}}\right\rangle .
$$
两行均有 $\max|U|<1$。消去公因子后，猜想成为
$$
\left\langle\frac{C_0-EH}{H^{3/2}}\right\rangle=\frac{R}{\pi}.
$$

| 编号 | $H$ | $C_0$ | $E$ | $R$ |
|---|---|---:|---:|---:|
| VII2 | $15+2(X+Y)-3XY$ | $28$ | $1$ | $(1+\sqrt2)/3$ |
| VII7 | $870-73(X+Y)-48XY$ | $6330324$ | $4447$ | $221\sqrt2$ |

两行恰好都有 $H(3,3)=0$。因此选择把 $3$ 送到无穷远的换元
$$
s=\frac{1+X}{3-X},\quad t=\frac{1+Y}{3-Y},\qquad
H=\frac{4L(h+s+t)}{(1+s)(1+t)}.
$$
VII2 和 VII7 的 $(L,h)$ 依次为 $(7,2/7)$ 和 $(217,242/217)$。由于 $dX/\sqrt{1-X^2}=\sqrt2\,d\mu(s)/(1+s)$，定义
$$
J(h)=\iint_{[0,1]^2}\frac{(1+s)(1+t)}{(h+s+t)^{3/2}}\,d\mu(s)d\mu(t),
$$
即可把原命题写成
$$
\frac{C_0}{4L}J(h)-E I(h)=R\pi\sqrt L.
\tag{1}
$$

## 消去第二个积分

下面的恒等式对一切 $h>0$ 成立。
$$
\boxed{J(h)=-\frac{2(h-1)(h-2)}3 I'(h)
+\left(1-\frac h3\right)I(h)+\frac{2\pi}{3\sqrt h}.}
\tag{2}
$$

取 $f(w)=\int_0^1 e^{-ws}d\mu(s)$，$T=f^2$。对 $e^{-ws}\sqrt{s-s^3}$ 在 $[0,1]$ 上积分其导数，得
$$
2w f'''+3f''-2w f'-f=0.
$$
因此 $w(2ff''-f'^2-f^2)+ff'$ 的导数为零。在 $w=0$ 处用贝塔积分求得
$$
f(0)f'(0)=-\tfrac14\mathrm B(1/4,1/2)\mathrm B(3/4,1/2)=-\pi .
$$
于是
$$
3f'^2=T''-T+\frac{T'}{2w}+\frac{\pi}{w}.
$$
另一方面，拉普拉斯积分给出
$$
I(h)=\frac1{\sqrt\pi}\int_0^\infty e^{-hw}w^{-1/2}T(w)\,dw,
\quad
J(h)=\frac2{\sqrt\pi}\int_0^\infty e^{-hw}w^{1/2}(T-T'+f'^2)\,dw.
$$
代入上式，利用 $w^{1/2}T''+\tfrac12 w^{-1/2}T'=(w^{1/2}T')'$ 分部积分，得到 (2)。所有边界项都带有 $w^{1/2}e^{-hw}$，因而消失。

将 (2) 代回 (1)，两行的 $C_0/(4L)$ 分别为 $1,7293$。VII7 的常数项满足 $2\cdot7293/(3\sqrt h)=221\sqrt{2L}$，故只剩
$$
\frac{23337600}{47089}I'(h)+\frac{29280}{217}I(h)=0.
$$
这证明了开头的两条等价关系。

## 一个二阶方程

写 $P(h)=h(h^2-1)(h^2-4)$。在避开奇点的区间上，$I$ 属于下列方程的对称平方解空间。
$$
y''+\frac{P'}{2P}y'+\frac{h(5h^2-9)}{16P}y=0 .
\tag{3}
$$
也就是说，取任意局部基 $y_1,y_2$，$I$ 是 $y_1^2,y_1y_2,y_2^2$ 的常系数线性组合。

验证方法如下。$f$ 的三阶方程是 $y''+y'/(2w)-y/4=0$ 的对称平方，故 $T$ 属于其四次对称幂。记 $e=w\,d/dw$，对一个解 $y$ 考虑 $Y_j=y^{4-j}(ey)^j$，由
$$
eY_j=(4-j)Y_{j+1}+\tfrac j2 Y_j+\tfrac{j w^2}4Y_{j-1}
$$
消去 $Y_1,\ldots,Y_4$，再极化，得到
$$
[e(e-2)(e-1)(2e-3)(2e-1)-4w^2e(5e^2+1)+16w^4(e+1)]T=0 .
$$
作上面的拉普拉斯积分，$e$ 对应 $-\theta-1/2$，$w$ 对应 $-d/dh$，其中 $\theta=h\,d/dh$。得到 $(\theta+1)(\theta+2)h^{-4}\mathcal L I=0$，其中
$$
\mathcal L=h^4(2\theta+1)(2\theta+3)(2\theta+5)
-h^2(2\theta+1)(20\theta^2+20\theta+9)+16\theta(\theta-1)(2\theta-1).
$$
当 $h>2$ 时，$I$ 的展开只含 $h^{-1/2-j}$，故 $h^{-4}\mathcal L I$ 不含 $h^{-1}$ 或 $h^{-2}$，必恒为零。沿正实轴延拓后 $\mathcal L I=0$。展开 $\mathcal L$ 即得 (3) 的对称平方。这里 $I$ 在 $h=1,2$ 本身仍然解析。

[核验代码](sun_vii.py) 检验换元、系数和微分算子，另用 $s+t-1$ 的前 940 个矩作球算术核对。两项残差绝对值都小于 $10^{-95}$。这一数值结果仅作检查。精确求值见 [VII2 证明中的式 (4) 及角点通量](sun_vii2_square_zh.md)和 [VII7 证明中的式 (9)](sun_vii7_square_zh.md)。
