# 第 5 版的 III13′ 与同一核上的替代式

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[1911.05456v5，猜想 III13′](https://arxiv.org/pdf/1911.05456v5#page=12)比[第 6 版](https://arxiv.org/pdf/1911.05456v6)多出一条。这条原式不成立。下面先给初等反证，再给同一组参数下由周期计算得到的替代式。替代式的权重与常数由本稿求得，未归到孙智伟名下。[权重唯一性的证明](sun_weight_uniqueness_zh.md)进一步说明，保留原来的权重时，右端不可能是任何代数数除以 $\pi$。

写
$$
T_n(b,1)=[x^n](x^2+bx+1)^n,\qquad
U_n=\frac{\binom{2n}n\binom{4n}{2n}T_n(23990402,1)}{39216^{2n}},\qquad
L(A,B)=\sum_{n\ge0}\frac{n(An+B)}{n+1}U_n .
$$
这里 $\binom{2n}{n+1}=n\binom{2n}n/(n+1)$。因为 $64\cdot23990404<39216^2$，以下均绝对收敛。

## 原文的数值不可能成立

原式为 $L(710798,-540521)=5742041\sqrt{2451}/\pi$。设 $q=64\cdot23990402/39216^2$。由 $T_n(b,1)\ge b^n$ 和
$$
b_n=\frac{n\binom{2n}n\binom{4n}{2n}}{64^n},\qquad
\frac{b_{n+1}}{b_n}=1+\frac{3}{16n(n+1)},\qquad b_9>\frac{11}{50},
$$
得到 $nU_n\ge(11/50)q^n$ 对 $n\ge9$ 成立。前面各项非负，而 $q^9/(1-q)>604$，$\sum_{n\ge9}q^n/(n+1)<-\log(1-q)/q<7$。所以
$$
L(710798,-540521)>
\frac{11}{50}\big(710798\cdot604-1251319\cdot7\big)
>92000000>\frac{5742041\sqrt{2451}}{\pi}.
$$
最后一步只需 $\sqrt{2451}<50$ 和 $\pi>3.14$。

## 同一核上的解

[成对配平方](sun_pairing_I_V_zh.md)给出了下列两条输入的另一证法。III13 取 $(N_+,N_-,b_*)=(17,6,2)$，[程序](sun_pairing_I_V_check_zh.md)直接从这两个次数恢复配方和参数导数。

沿用[带撇式的证明](sun_primed_S_zh.md)，在 $b=23990402,\ z=64/39216^2$ 取值。写
$$
G(z,b)=\sum_{n\ge0}\binom{2n}n\binom{4n}{2n}T_n(b,1)(z/64)^n,\qquad
\theta=z\partial_z.
$$
[III13 的互补周期关系](sun_periods_zh.md)及其关于 $b$ 的导数给出
$$
\begin{aligned}
(3080\theta-58871)G&=\frac{17974\sqrt{2451}}{\pi},\\
\partial_bG&=\frac{823}{419054463520}G+\frac1{24009996}\theta G .
\end{aligned}
$$
设 $F(w)={}_2F_1(1/4,3/4;1;w)$。核 $G$ 是 $F(z(b+2\cos\phi))$ 的角平均。直接比较 $F$ 的系数可知，把第 $n$ 项除以 $n+1$ 相当于把 $F$ 换成 $16(1-w)F'(w)/3$。故
$$
L(A,B)=A\theta G+(B-A)\left(G-\frac{16}3(z^{-1}\partial_bG-\theta G)\right).
$$
代入上式，让 $G,\theta G$ 的系数之比为 $-58871:3080$。约去公因子得到 $(A,B)=(255838792,-7097090237)$，对应乘数为 $35983077/385$。于是
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(255838792n-7097090237)\binom{2n}{n+1}\binom{4n}{2n}T_n(23990402,1)}
{39216^{2n}}=\frac{58796347818\sqrt{2451}}{35\pi}.}
$$

下列片段直接调用[计算附录](sun_primed_S_check_zh.md)的代数曲线算法，复算 $\partial_bG$ 以及替代式的比例。

```python
from pathlib import Path
s=Path("sun_primed_S_check_zh.md").read_text(encoding="utf-8").split(chr(96)*3+'python')[1]
exec(s[:s.index("tested={")])
PP["III13'"]=[[255838792,-7097090237],"58796347818*sqrt(2451)/35"]
assert check("III13")==['823/419054463520','1/24009996',[["III13'",'35983077/385']]]
```
