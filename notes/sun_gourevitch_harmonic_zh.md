# 从三参数求和式得到一条 $1/\pi$ 伴随式

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

写
$$
P(x)=168x^3+76x^2+14x+1,\qquad
a(x)=\frac{\Gamma(2x+1)^7}{2^{20x}\Gamma(x+1)^{14}},\qquad
H_n^{(2)}=\sum_{j=1}^n\frac1{j^2}.
$$
孙智伟的[猜想 67(i)，式 (183)](https://arxiv.org/pdf/2210.07238#page=37)给出
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{\binom{2n}n^7}{2^{20n}}
\left[P(n)\big(16H_{2n}^{(2)}-5H_n^{(2)}\big)+8(6n+1)\right]=\frac{80}{3\pi}.}
\tag{1}
$$

从 [Au，Example V](https://arxiv.org/pdf/2602.08721#page=20) 的三参数恒等式取二阶系数即可。参数在原点附近时，项比一致趋于 $1/64$，可以逐项取系数。

## 令 $a=0,\ b=t,\ c=-t$

这里斜体的参数 $a$ 沿用 Au 的记法。此时 $d=b+c-2a=0$。将 Gamma 乘积用反射公式化简，得
$$
\begin{aligned}
&\sum_{n\ge0}a(n)
\prod_{j=1}^n
\frac{\big(1-t^2/(j-\tfrac12)^2\big)^4}{1-t^2/j^2}
\left(P(n)-8(6n+1)t^2+\frac{16t^4}{2n+1}\right)\\
&\hspace{35mm}=\frac{32}{\pi^3}\frac{\pi t\cos^2(\pi t)}{\sin(\pi t)}.
\end{aligned}
$$
有限乘积中 $t^2$ 的系数是
$$
-4\sum_{j=1}^n\frac1{(j-\tfrac12)^2}+H_n^{(2)}
=-16H_{2n}^{(2)}+5H_n^{(2)}.
$$
右端的三角因子等于 $1-5\pi^2t^2/6+O(t^4)$，取负的二次系数即得 (1)。
