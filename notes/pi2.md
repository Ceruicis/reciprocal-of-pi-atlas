# 1/π² 超几何级数附录 · Hypergeometric supplement

[原表](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2) · [原表数据](../pi2-data.js) · [五分参数补充族](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/quintic) · [补充数据](../pi2-quintic.js) · [补充超几何级数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more) · [有限和系数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/finite) · [独立核验](../tests/check_pi2.py)

原表共 38 条。按有符号的相邻项比值 $q$ 筛选，要求 $0<|q|<1$。有理数按最简分数计算，须有奇素数 $p$ 使 $p\nmid v_p(q)$。另一类取实二次无理数。收敛的共轭分支分别列出，权重与右端逐支核验。每条只含一个 Pochhammer 商和一个关于 $n$ 的多项式。

| 收敛比 | 已证 | 猜想 | 合计 |
|---|---:|---:|---:|
| 有理数 | 13 | 1 | 14 |
| 二次无理数 | 21 | 3 | 24 |
| 合计 | 34 | 4 | 38 |

原表保留原编号、权重和右端。五分参数 WZ 族的 28 条、另 6 条超几何级数、4 条有限和公式分别计数和导出。

## 记号

三张超几何表的条目都写成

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
| N15、C | [四维球面证明](pi2/four-series.pdf)第 2–4、5–6 页。映射度依次为 $-2,2$。核验脚本见 [N15](https://github.com/Ceruicis/pi-series-notes/blob/7f9a996b3bc32f2ff8fc406955e4ac9505770c69/sphere-series/atlas/n15.py) 和 [C](https://github.com/Ceruicis/pi-series-notes/blob/7f9a996b3bc32f2ff8fc406955e4ac9505770c69/sphere-series/atlas/jacobians.py)。 |
| N18、D | [五维球面证明](pi2/four-series.pdf)第 7 页给出共同积分公式，第 8–9、10–11 页分别求得映射度 $2,-2$。附[源码与核验](https://github.com/Ceruicis/pi-series-notes/tree/7f9a996b3bc32f2ff8fc406955e4ac9505770c69/sphere-series/atlas)。 |
| F±、H−、I±、L−、P± | [五分参数 WZ 恒等式](pi2/quintic-wz.pdf)统一证明这 8 条和下面的补充族。第 1 页列出原表的归一化，第 4 页式 (7) 给出一般权重。 |
| A、E±、G±、J±、K− | [A](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/A_zh.md)、[E](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/E_zh.md)、[G 与 J](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/GJ_zh.md)、[K−](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/K_minus_zh.md) 的四维球面证明。 |
| M±、N± | [M](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/M_zh.md) 由亏格 2 曲线上的一对共轭点取留数。[N](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/N_zh.md) 用[六维球面积分](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/suspension_zh.md)求映射度。 |
| O− | [沿有理曲线的微分恒等式](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/O_zh.md)把双重级数的求值化为奇点首项和 Stokes 积分。[核验脚本](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/oproof.py)重算差分证书。 |

原表仍为猜想的 4 条是 **AG5、B+、B− 和 Q**。B± 的[二重积分约化](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/twins_zh.md)证明了系数恒等式，积分的特殊值仍待求出。以下说明编号来源。

- AG5 为黄金比猜想，见 [Zudilin 式 (8)](https://arxiv.org/pdf/2602.06679#page=2)。
- N15、N18 来自 Stokes–Hodge 搜索表。A、B±、C、D、E±、F± 来自其后续搜索。B 至 F 的权重最初依据原参数用整数关系重建。B+ 对应 $(984-440\sqrt5)/3125$，这里的加号沿用权重参数 $t=+\sqrt5$ 的约定。
- G 至 Q 来自奇素数赋值与二次参数搜索主表的 17 条。原表的 $P_s(hn+j_0)$ 已统一展开为 $n$ 的多项式。J、M、N、P 两支的右端倍数分别为 $(-3,1)$、$(-1,7)$、$(1,-3)$、$(-1,1)$。
- 从阶乘改写时要将核的初项归一到 1。例如 Q 的原阶乘商在 $n=0$ 时等于 $1/(2!4!6!7!)$，故 Pochhammer 形式的右端乘以 $2!4!6!7!$。C 和 D 的相应因子为 $48$ 和 $241920$。

## 五分参数 WZ 补充族

取互素整数 $a\ge1,b\ge0$，要求 $b/a<\sqrt{2\sqrt5-1}$。令 $\epsilon=\pm1$，从下列有符号的表中删去零，逐对约去互为相反数的项。

$$
M=(5a,5(a+b),5(a-b),-a,-(a+b),-(a-b),-2a,-2a-b,-2a+b,-3a-b,-3a+b).
$$

$$
q=\left(\frac{625-275\epsilon\sqrt5}{2\cdot5^{15}}\right)^a\prod_{m\in M}|m|^m.
$$

对每个 $m$，将 $j/|m|$（$1\le j\le|m|$）按 $m$ 的正负分别列到上下两侧，按重数约分。上侧为 $A$，下侧留下五个 $1$ 和一组分数 $U$。将 $U$ 中每个数加一得到图谱的 $B$。参数个数为 $r$ 时，权重是 $r-3$ 次多项式。公式页可展开全部参数。

当 $1\le a\le 6$ 时，共有 36 个分支满足 $0<q<1$。[证明仓库](https://github.com/Ceruicis/pi-series-notes/tree/7f9a996b3bc32f2ff8fc406955e4ac9505770c69/quintic-wz)给出 36 条的系数对及[生成程序](https://github.com/Ceruicis/pi-series-notes/blob/7f9a996b3bc32f2ff8fc406955e4ac9505770c69/quintic-wz/generate.py)。编号中末尾的正负号代表 $\epsilon$。下表的倍数同时乘在生成程序输出的等式两边，即得原表的公式。

| 原编号 | 生成编号 | 阶数 | 倍数 |
|---|---|---:|---:|
| I−、I+ | V1_0+、V1_0− | 12 | $25\sqrt5$ |
| H− | V1_1+ | 12 | $50$ |
| F−、F+ | V2_1+、V2_1− | 16 | $\sqrt5/5$ |
| L− | V2_3+ | 24 | $625$ |
| P− | V3_1+ | 24 | $1$ |
| P+ | V3_1− | 24 | $-1$ |

余下 28 条归入[补充族](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/quintic)，保留生成程序的归一化。T36a 是 [V3_5+](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/quintic/V3_5+) 的别名，两个编号指向同一条公式。两个仓库并排放置时，在图谱根目录执行 `python ../pi-series-notes/quintic-wz/verify.py .` 可以精确比对 36 条公式的参数、收敛比、全部权重系数和右端。

## 六条补充超几何级数

[这张表](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more)保留单个 Pochhammer 商的形式。T24a 来自补充候选表。其余五个有理点都不满足原表的奇素数赋值条件，故[数据](../pi2-more.js)中对应的 `vp` 为空数组。WZ 步长另存于 `step`。

| 编号 | 收敛比 $q$ | 证明 |
|---|---|---|
| [W1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/W1) | $1/64$ | [一次 WZ 对](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/linear_pair_zh.md) 的 $(1,1)$ 方向 |
| [W2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/W2) | $-5^5/2^{19}$ | 同一对的 $(1,2)$ 方向 |
| [T0](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/T0) | $16/729$ | 同一对的 $(1,3)$ 方向，另有[独立证书](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/T0_WZ_zh.md)，只计一次 |
| [T24a](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/T24a) | $16(\sqrt2-1)^{16}/5^{10}$ | [四维球面](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/T24a_zh.md)上的映射度为 2 |
| [MN1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/MN1) | $-2^{32}/(3^{15}5^5)$ | [第一组 WZ 公式](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/mn_wz_zh.md) 的 $(1,5)$ 方向 |
| [MN2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more/MN2) | $-2^{24}/(3^{15}5^5)$ | [第二组 WZ 公式](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/mn2_wz_zh.md) 的 $(1,4)$ 方向 |

MN1、MN2 与原表 M±、N± 共用二十五阶核。[连续参数公式](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/mn_shift_zh.md)和[一次 WZ 对的平移式](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/linear_shift_zh.md)随各自的证明收录。

## 四条有限和公式

[独立页面](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/finite)列出二项式变换、切比雪夫变换，以及同一整数列在两个参数点的求值。[公式数据](../pi2-finite.js)中，$q$ 指完整通项的相邻项比值极限。FS2 按一个族计，整数参数 $m\ge2$。FS3、FS4 的比值分别为 $7/10,-3/4$。参见[证明](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/finite_pullbacks_zh.md)与[核验程序](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/verify_finite_pullbacks.py)。证明中式 (6) 给出了系数渐近式的负号。

## 数值核验

在仓库根目录运行 `python tests/check_pi2.py`。脚本使用 Python 标准库，以整数区间计算平方根、$\pi$ 与通项。设 $u_n$ 是不含多项式的通项，$m=\deg P$。这里的上参数均小于 1，下参数均至少为 1，故 $|u_{n+1}|\le |q u_n|$。若 $r=|q|(1+1/N)^m<1$，则

$$
\left|\sum_{n=N}^\infty u_nP(n)\right|
\le \frac{|u_N|N^m\sum_{j=0}^m|p_j|}{1-r}.
$$

原表 38 条、五分参数族 28 条及 6 条补充超几何级数的绝对和相对误差上界均小于 $10^{-100}$。这个检验用于发现转录与归一化错误。证明状态取决于独立的数学推导。

[完整核验](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/verify_all.py)会在临时目录内重新生成 9 份证书。若两个仓库并排放置，安装[所需依赖](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/requirements.txt)后，可从图谱根目录运行下列命令，精确核对本批 13 条原表公式与 6 条补充公式。

~~~sh
python ../pi-series-notes/sphere-series/atlas-more/check_atlas.py .
~~~

## Reading the data

The original list contains 14 rational and 24 real quadratic ratios. A reduced rational ratio qualifies when some odd prime $p$ satisfies $p\nmid v_p(q)$. All entries have $0<|q|<1$. Each hypergeometric record contains one Pochhammer quotient and a polynomial in $n$. The five unit parameters are implicit in B. P and P1 store the rational and radical parts of the coefficients in ascending order. For qParts equal to $[a,b]$ the ratio is $a+b\sqrt d$, with $d$ in radicand. The pair $[c,e]$ in constant represents $c\sqrt e$.

The original 38 entries include 34 with proofs and four conjectures (AG5, B± and Q). The latter carry a question mark in the equation and in the LaTeX export. The [sphere-degree paper](pi2/four-series.pdf) proves N15, C, N18 and D. The [quintic WZ paper](pi2/quintic-wz.pdf) proves F±, H−, I±, L− and P± and gives an infinite family. The eight original normalizations are recorded in the table above. The [sphere-degree and residue manuscripts](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/README.md) prove A, E±, G±, J±, K−, M±, N± and O−.

The other 28 convergent cases with $a\le6$ appear in a [separate list](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/quintic). Its filters, totals and JSON export are independent. The field `direction` stores $[a,b,\epsilon]$. The script above compares all 36 formulas with the proof data by exact arithmetic.

[Six additional hypergeometric series](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more) include T24a and five WZ evaluations outside the odd-prime condition. The interval test checks the transcription of all 72 hypergeometric records to 100 decimal places. The [four finite-sum formulas](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/finite) have their own proofs and checks. For these formulas the limiting ratio includes the growth of the finite-sum coefficient.
