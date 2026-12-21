# Cooper 数的三条级数与另一组三条早期公式

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

两组六式曾以猜想形式出现，后来从猜想表移出。下面保留早期出处。

## Cooper 数

见[孙智伟 1102.5649v9，猜想 4，(4.2)–(4.4)](https://arxiv.org/pdf/1102.5649v9)。孙智伟在[高次权重论文定理 1.4 之前](https://arxiv.org/pdf/2110.03651)把这三式归于 Cooper。下面三条都从椭圆曲线配平方求出。

令
$$
t_n=\sum_{k=0}^n\binom nk^2\binom{n+k}k\binom{2k}n,\quad
T(x)=\sum_{n\ge0}t_nx^n,\quad
\sum_{n\ge0}\frac{t_n}{M^n}(an+b)=\frac{\Lambda}{\pi}.
$$

| v9 式号 | $M$ | $an+b$ | $\Lambda$ | $(N,b_*)$ |
|---|---:|---|---|---|
| 4.2 | −64 | $39n+10$ | $64/\sqrt7$ | $(91,2)$ |
| 4.3 | 125 | $21n+4$ | $125/8$ | $(28,1)$ |
| 4.4 | $-22^3$ | $11895n+1286$ | $22^3/\sqrt7$ | $(427,2)$ |

**从组合数到周期。** 取
$$
U=1+13t+49t^2,\quad V=1+5t+t^2,\quad x=t/U,\quad z=1728t^7/(UV^3).
$$
用 [Campbell、Cooper 与 Ye 的七阶变换](https://arxiv.org/html/2602.09352v1#S7) 中在零点有七重零点的分支，
$$
T(x)=\sqrt{U/V}\,H_{1/6}(z),\qquad
H_s(z)={}_3F_2(1/2,s,1-s;1,1;z).
\tag{1}
$$

这里也可直接验证。记 $\theta=x\partial_x$、$\Theta=z\partial_z$。$T$ 的方程为
$$
\mathcal L T=0,\qquad
\mathcal L=\theta^3-x(2\theta+1)(13\theta^2+13\theta+4)
-3x^2(\theta+1)(3\theta+2)(3\theta+4).
$$
事实上，记 $e(n,k)$ 为 $t_n$ 的求和项，对 $n\ge2$ 有
$$
\begin{aligned}
&n^3e(n,k)-(2n-1)(13n^2-13n+4)e(n-1,k)\\
&\qquad-3(n-1)(3n-4)(3n-2)e(n-2,k)\\
&=\Delta_k\left(
\frac{k^2[(15n-8)k^2-(26n^2-13n)k+7n^3-3n^2]}
{(k+n)(k+n-1)}e(n,k)\right).
\end{aligned}
$$
这是阶乘约分，超出范围的二项式作零。求和后端项消失，$t_0=1,t_1=4$ 补足初值。

写 $D=tU/(1-49t^2)$，$g=Dz'/z$，$C=\sqrt{U/V}$。用 $\theta=D\partial_t$ 展开，对任意 $f$ 有
$$
\frac{\mathcal L(Cf(z))}{C}
=\frac{(1-26x-27x^2)g^3}{1-z}
\big[\Theta^3-z(\Theta+1/2)(\Theta+1/6)(\Theta+5/6)\big]f(z).
$$
零点处的解析解由常数项确定，得 (1)。方程在 $0<|x|<1/27$ 无奇点，三行均绝对收敛。取
$$
t=\frac{2}{M-13+\operatorname{sgn}(M)\sqrt{(M-13)^2-196}},
$$
有 $|t|<1/70$，从零到该点一直有 $U,V>0$ 且 $|z|<1$。

**配平方。** 由 (1)，只需算
$$
(A\Theta+B)H_{1/6}(z),\quad
A=ag,\quad B=b+\frac{aD}{2}\left(\frac{U'}U-\frac{V'}V\right).
$$
在[无理参数稿](sun_irrational_zh.md)中代入 $s=6$，分母参数 $1728/z$，右端系数 $\Lambda\sqrt{V/U}$。曲线为 $Y^2=X^3-3X-2\sqrt{1-z}$。末列依次给出所需有理映射的次数和实周期与其像的交数。这同时确定了三个右端的符号和倍数。

将[核验稿](sun_irrational_check_zh.md)末尾从 `for i,row in enumerate(get16(),1):` 起的调用段替换为下列代码，依次输出 $(-64,91,2),(125,28,1),(-10648,427,2)$。每行都验证了映射的有理函数恒等式与隔离交数的区间。

```python
for M,d,a,b,L in [
    (-64,13,39,10,64/r(7)),
    (125,7,21,4,T(125,8)),
    (-22**3,61,11895,1286,22**3/r(7))]:
    t=(M-13-S.sign(M)*r((M-13)**2-196))/98
    U,V=1+13*t+49*t**2,1+5*t+t**2
    X=t*U/(1-49*t**2)
    A=a*X*(7/t-(13+98*t)/U-3*(5+2*t)/V)
    B=b+a*X*((13+98*t)/U-(5+2*t)/V)/2
    m,a1,b1,l2=[S.radsimp(q).expand() for q in
                (U*V**3/t**7,A,B,L**2*V/U)]
    report(str(M),(6,m,a1,b1,r(l2)),d)
```

## $S_n^{(2)}(4)$ 的三式

见[第 4 版猜想 2，(2.11)、(2.13)、(2.14)](https://arxiv.org/pdf/1102.5649v4)，后由[孙智伟本人证明](https://arxiv.org/pdf/1104.3856)。取
$$
v_n=\binom{2n}n\sum_{k=0}^n\binom{2k}k^2\binom{2n-2k}{n-k}4^{n-k}.
$$
三条公式为
$$
\sum_{n\ge0}\frac{nv_n}{128^n}=\frac{\sqrt2}{\pi},\qquad
\sum_{n\ge0}\frac{(8n+1)v_n}{576^n}=\frac9{2\pi},\qquad
\sum_{n\ge0}\frac{(8n+1)v_n}{(-4032)^n}=\frac{9\sqrt7}{8\pi}.
$$

设 $F(x)={}_2F_1(1/4,3/4;1;x)$。直接有
$$
\sum_{n\ge0}v_n(x/64)^n=F(x)^2 .
$$
为验证它，令 $d_n=v_n/64^n$。将 $\,{}_2F_1(1/2,1/2;1;x)/\sqrt{1-x}$ 的第 $n$ 个系数乘 $(1/2)_n/n!$ 即得 $d_n$。由高斯方程，
$$
n^3d_n=(n-1/2)(2n^2-2n+3/4)d_{n-1}
-(n-1)(n-1/2)(n-3/2)d_{n-2}.
$$
$F^2$ 用 $x(1-x)F''+(1-2x)F'-3F/16=0$ 消去高阶导数后得到同一递推和相同初值 $1,3/8$。

在 $x=1/2$，由互补周期的 Wronskian
$$
F(1-x)F'(x)+F(x)F'(1-x)=\frac1{\pi\sqrt2\,x(1-x)}
$$
立即得到第一式。常数由 $F(1-x)\sim-\log(x)/(\pi\sqrt2)$ 在 $x\to0^+$ 的渐近式确定。

在 $x=1/9,-1/63$ 用 $F(x)^2=H_{1/4}(4x(1-x))$。权重 $8\theta+1$ 分别变为 $7\Theta+1$、$(65\Theta+8)/8$，对应 $z=32/81,-256/3969$。由[早期卷积表](sun_early_cauchy_zh.md) 4.26、4.10 的基点和[配平方证明](sun_irrational_zh.md)，即得其余两式。
