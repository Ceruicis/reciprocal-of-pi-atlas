# 1/π² 超几何级数附录 · Hypergeometric supplement

[浏览附录](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2) · [精确参数](../pi2-data.js) · [独立核验](../tests/check_pi2.py)

附录共 38 条。按有符号的相邻项比值 $q$ 筛选，要求 $0<|q|<1$。有理数按最简分数计算，须有奇素数 $p$ 使 $p\nmid v_p(q)$。另一类取实二次无理数。收敛的共轭分支分别列出，权重与右端逐支核验。每条只含一个 Pochhammer 商和一个关于 $n$ 的多项式。

| 收敛比 | 已证 | 猜想 | 合计 |
|---|---:|---:|---:|
| 有理数 | 9 | 5 | 14 |
| 二次无理数 | 0 | 24 | 24 |
| 合计 | 9 | 29 | 38 |

## 记号

所有条目都写成

$$
\sum_{n=0}^\infty
\frac{\prod_{a\in A}(a)_n}{(1)_n^5\prod_{b\in B}(b)_n}
q^n P(n)=\frac{C}{\pi^2}.
$$

$A,B$ 是保留重数的参数列。空积为 $1$。短参数列使用 $(a,b,\ldots)_n=(a)_n(b)_n\cdots$。有理数 $q$ 的分子、分母分别在绝对值达到 1000 时分解质因数。例如 $729/15625$ 写为 $729/5^6$，此时 $v_5(q)=-6$。$-1024/3125$ 只有一个非零的奇素数赋值 $v_5=-5$，故被筛去。

数据中的 P 和 P1 按 $n$ 的幂次从低到高排列。若 $d$ 为 radicand，则 $p_j=P_j+P1_j\sqrt d$，缺省的 P1 全为零。qParts 保存 $q=a+b\sqrt d$ 的有理系数 $[a,b]$，rho 为 $|q|$ 的小数近似。constant 保存 $[c,e]$，即 $C=c\sqrt e$。任意精度整数与分数均用字符串保存。

## 出处与证明状态

“已证”表示下面的公开手稿给出了推导。每个详情页链接到相应的公式或定理。这里的标签只记录证明稿的可用性，同行评审状态另计。

| 编号 | 公式及证明 |
|---|---|
| AG、G2401、G80 | [五维球面映射度证明](https://github.com/Ceruicis/pi-series-notes/tree/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/sphere-series/papers)。有理参数亦见 [Cohen–Guillera 的表](https://arxiv.org/pdf/2101.12592#page=10)。 |
| G48 | [三维环面通量](https://github.com/Ceruicis/pi-series-notes/blob/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/torus-flux/g48.tex)。 |
| N05、N06、N07 | [Chow 的第 III、IV、V 式](https://mathoverflow.net/questions/514194/are-these-ramanujan-like-formulas-for-1-pi2-new)，证明依次见球面映射度手稿中的 [360](https://github.com/Ceruicis/pi-series-notes/blob/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/sphere-series/papers/c360.tex)、[16807](https://github.com/Ceruicis/pi-series-notes/blob/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/sphere-series/papers/c16807.tex)、[3993](https://github.com/Ceruicis/pi-series-notes/blob/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/sphere-series/papers/c3993.tex)。 |
| N08、N09 | [七分与十四分参数的共同证明](https://github.com/Ceruicis/pi-series-notes/blob/feedc33e7b7e52dedbe1f15dff71e7e0b7f958ce/period-pairing/sphere-degree/n08-n09.tex)。二者共用 $7^7/(2^2\cdot13^7)$，上参数不同。 |

以下条目按猜想收录。编号沿用各批搜索的记录。

- AG5 为黄金比猜想，见 [Zudilin 式 (8)](https://arxiv.org/pdf/2602.06679#page=2)。
- N15、N18 来自 Stokes–Hodge 搜索表的数值候选。A、B±、C、D、E±、F± 来自其后续搜索。B 至 F 的权重依据原参数用整数关系重建。E± 和 F± 的归一化取自分别求和的结果。B+ 对应 $(984-440\sqrt5)/3125$，这里的加号沿用权重参数 $t=+\sqrt5$ 的约定。
- G 至 Q 来自奇素数赋值与二次参数搜索主表的 17 条。原表的 $P_s(hn+j_0)$ 已统一展开为 $n$ 的多项式。J、M、N、P 两支的右端倍数分别为 $(-3,1)$、$(-1,7)$、$(1,-3)$、$(-1,1)$。
- 从阶乘改写时要将核的初项归一到 1。例如 Q 的原阶乘商在 $n=0$ 时等于 $1/(2!4!6!7!)$，故 Pochhammer 形式的右端乘以 $2!4!6!7!$。C 和 D 的相应因子为 $48$ 和 $241920$。

## 数值核验

在仓库根目录运行 `python tests/check_pi2.py`。脚本使用 Python 标准库，以整数区间计算平方根、$\pi$ 与通项。设 $u_n$ 是不含多项式的通项，$m=\deg P$。这里的上参数均小于 1，下参数均至少为 1，故 $|u_{n+1}|\le |q u_n|$。若 $r=|q|(1+1/N)^m<1$，则

$$
\left|\sum_{n=N}^\infty u_nP(n)\right|
\le \frac{|u_N|N^m\sum_{j=0}^m|p_j|}{1-r}.
$$

38 条的绝对和相对误差上界均小于 $10^{-100}$。这个检验用于发现转录与归一化错误。证明状态取决于独立的数学推导。

## Reading the data

The supplement contains 14 rational and 24 real quadratic ratios. A reduced rational ratio qualifies when some odd prime $p$ satisfies $p\nmid v_p(q)$. All entries have $0<|q|<1$. Each record contains one Pochhammer quotient and a polynomial in $n$. The five unit parameters are implicit in B. P and P1 store the rational and radical parts of the coefficients in ascending order. For qParts equal to $[a,b]$ the ratio is $a+b\sqrt d$, with $d$ in radicand. The pair $[c,e]$ in constant represents $c\sqrt e$.

The nine entries marked “Proved” link to proof manuscripts. The other 29 carry a question mark in the equation and the LaTeX export. The numerical test uses integer intervals and the tail bound above. It checks the transcription to 100 decimal places. Each conjugate branch is evaluated separately.
