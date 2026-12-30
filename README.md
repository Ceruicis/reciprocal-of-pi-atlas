# Pi Atlas · 1/π 级数图谱

[打开图谱 · Browse Pi Atlas](https://ceruicis.github.io/reciprocal-of-pi-atlas/) · [1/π² 附录](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2) · [推导与脚本](notes/) · [孙智伟专题](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun) · [基础数据](atlas.js) · [专题数据](sun.js)

这里按参数族或共同构造整理 **71 组、1,773 条** 关于 $1/\pi$ 的级数。同族特例共用一个入口，可以按编号、参数、权重次数、超几何阶数和收敛速度检索。打开条目可以复制 LaTeX、复制固定链接或导出 JSON。

A bilingual, searchable index of series for $1/\pi$. Each family has a single entry in the index. Its detail view lists individual specializations, exact formulas, and links to the mathematical notes in Chinese.

| Example | Entry | Notes |
|---|---|---|
| Super Catalan numbers · 超 Catalan 数 | [SC05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SC/SC05) | [十条公式](notes/ten_corner_series_zh.md) · [配平方证明](notes/ten_corner_proof_zh.md) |
| Ramanujan · 1103 | [TA165](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/TA165) | [二角配对](notes/ramanujan_1103_two_angle_proof_zh.md) |
| Zhi-Wei Sun · 三项式 | [VII7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVII/VII7) | [角点积分](notes/sun_vii7_square_zh.md) |
| Rational cover · 有理覆盖 | [DC001](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCR/DC001) | [收敛比为 −1/640000 的公式](notes/powered_two_angle_fast_pi_zh.md) |
| Two circles · 双圆 | [HO124](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCU/HO124) | [高阶核](notes/high_order_kernels_zh.md) · [连续参数](notes/circle_hour_families_zh.md) |

## 1/π² 附录 · Supplement

[原表](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2)保留 **38 条** 超几何级数，**34 条已证，4 条猜想**。仍待证明的是 AG5、B+、B− 和 Q。14 条有理收敛比满足对某个奇素数 $p$ 有 $p\nmid v_p(q)$，其余 24 条取二次无理数。详见[记号、出处与核验](notes/pi2.md)和[精确数据](pi2-data.js)。

[球面映射度与留数证明](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/README_zh.md)覆盖 A、E±、G±、J±、K−、M±、N±、O− 共 13 条。[四条球面公式](notes/pi2/four-series.pdf)给出 N15、N18、C、D。[五分参数 WZ 证明](notes/pi2/quintic-wz.pdf)给出 F±、H−、I±、L−、P± 和一个无穷族。

| 单独计数 · Separate lists | 已证 · Proved | 数据 · Data | 证明 · Proofs |
|---|---:|---|---|
| [五分参数 WZ 族 · Quintic WZ](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/quintic) | 28 | [pi2-quintic.js](pi2-quintic.js) | [通式](notes/pi2/quintic-wz.pdf) |
| [补充超几何级数 · Further hypergeometric series](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/more) | 6 | [pi2-more.js](pi2-more.js) | [T24a](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/T24a_zh.md) · [三个斜率](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/linear_pair_zh.md) · [MN1](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/mn_wz_zh.md) · [MN2](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/mn2_wz_zh.md) |
| [有限和系数 · Finite-sum coefficients](https://ceruicis.github.io/reciprocal-of-pi-atlas/#pi2/finite) | 4 | [pi2-finite.js](pi2-finite.js) | [三组变换](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/finite_pullbacks_zh.md) |

The original $1/\pi^2$ list has 34 proved entries and four conjectures. The [new manuscripts and certificates](https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/README.md) cover 13 of the original 38. Each of the three additional groups above has its own count and JSON export. T0 has two proofs and counts once. All four lists are separate from the 1,773 series for $1/\pi$.

## 高阶配平方 · Higher-order square completions

[查看全部 76 条](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square) · [公式与证书索引](notes/square/README.md) · [第一批证明](notes/square/first/proof.md) · [第二批证明](notes/square/second/proof.md)

| 收敛比 | 直接式 | 派生式 | 例子 |
|---|---:|---:|---|
| [有理数，存在素数 $p\nmid v_p(q)$](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square/vp) | 33 | [8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square/paired) | [SQC01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC01) · [SQR01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR01) |
| [二次无理数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square/quadratic) | 35 | 0 | [SQT08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT08) · [SQQ01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ01) |

两批共 46 + 30 条，阶数 $r$ 为 8 至 12，权重次数为 $r-2$。SQR12 与 [TA055](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/P19/TA055) 共用一条记录。八条派生式把原式的第 $2n$ 项与第 $2n+1$ 项合并，详情页列出原比值 $q_0$ 和新比值 $q=q_0^2$。

The 76 evaluations share 57 distinct Pochhammer quotients. For quadratic ratios the strings in `qParts` specify $q=a+b\sqrt d$ with $d$ stored as `radicand`. The two coefficient lists `P` and `P1` give the rational and radical parts of the weight in ascending order. For rational ratios, `square.vp` lists all pairs $(p,v_p(q))$ satisfying the condition.

## 孙智伟专题 · Zhi-Wei Sun collection

[专题页](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)按 40 个公式族整理 **494 条** 无对数级数。[证明索引](notes/sun_public_1pi_index_zh.md)提供论文、式号与推导的对照。可输入 `1102.5649 3.28`、`III13′`、`ZW494` 等，也可在专题页选择文献。专题与总图谱共用同一批记录。

| 范围 | 条数 | 例子 |
|---|---:|---|
| [早期清单](notes/sun_register_a_zh.md) | 188 | [Apéry 多项式](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW001) · [Pochhammer 卷积](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW080) |
| [带撇式及混合三项式](notes/sun_register_bc_zh.md) | 132 | [I1′](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1p) · [IX1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIX/IX1) |
| [高次权重和代数参数](notes/sun_register_de_zh.md) | 104 | [Domb 数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW366) · [五阶超几何式](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/H56/ZW401) |
| [早期预印本版本](notes/sun_register_h_zh.md) | 42 | [Cooper 数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CO/ZW428) · [三项式卷积](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW458) |
| [对照式与推论](notes/sun_public_1pi_index_zh.md#补充表) | 28 | [对偶式](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K6/CY3-04) · [二阶调和数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/HM/ZW494) |

专题沿用已有的 126 个条目，新增 368 条。通项仅差整体倍数的写法归并，能由消项或变换互相推出的不同通项各自保留。13 个校正值与 1 个同核替代式单独标注，均已计入表中。[III13r](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III13r) 是旧版 III13′ 的替代式，[说明](notes/sun_III13_prime_history_zh.md)给出反证与新权重。

The collection includes Sun’s conjectures, earlier versions, dual evaluations and corollaries. A paper and an equation number together narrow a search. Links connect 20 pairs of real algebraic arguments. The flags for corrections and the replacement refer to the cited versions. The collection makes no claim of priority.

## 三项式级数 · Trinomial series

[查看本批 47 个三项式公式](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivv) · [既有的 18 条 IVG 级数](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivg) · [IVG 配平方证明与换元表](notes/iv_geometric_zh.md)

本批取 $T_m(b,c)=[x^m](x^2+bx+c)^m$，级数的权重和底数写成 $(A+Bn)/M^n$。每条的 $b,c,M,A,B$ 都是有理数或同一个实二次域中的数。右端为 $C/\pi$，部分 $C$ 是四次代数数，详情页标明了次数。原式与齐次缩放共用一个编号。

| 编号 | 核 | 公式数 | 新增条目 | 证明和核验 |
|---|---|---:|---:|---|
| [IVQ](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivq) | $\binom{2n}{n}^2T_{2n}(b,c)$ | 12 | 12 | [二次参数表](notes/trinomial/iv/proof.md) · [程序](notes/trinomial/iv/verify.py) |
| [IVD](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/ivd) | $\binom{2n}{n}^2T_{2n}(2,1)$ | 15 | 8 | [对角特例](notes/trinomial/iv/diagonal.md) · [程序](notes/trinomial/iv/diagonal.py) |
| [VG](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/vg) | $\binom{2n}{n}\binom{3n}{n}T_{3n}(b,c)$ | 20 | 20 | [公式](notes/trinomial/v/README.md) · [配平方证明](notes/trinomial/v/proof.md) · [程序](notes/trinomial/v/verify.py) |

SIV 族共 82 条，SV 族共 25 条。对角情形有 $T_{2n}(2,1)=\binom{4n}{2n}$，其中七条沿用 K4 族原编号。例如 [IVD01 与 ZW489](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/ZW489) 共用一页，两种写法均可复制。前一批 IVG 中的十个换元式也保留了与起始式的双向链接。

Search for IVV to see all 47 evaluations. Seven diagonal cases share K4 entries, which include the alternative trinomial formula in the JSON export. The other 40 have individual entries in SIV or SV.

下表另列 8 组，共 144 条。点击编号进入相应的公式族，也可以在图谱中搜索原文式号，例如 `5.24`、`7.11` 或 `9.1`。另有五条 $w_n$ 级数从 [WN06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN06) 排到 [WN10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN10)。

| 族 · Family | 条数 · Count | 示例 · Entry | 证明和通式 · Notes |
|---|---:|---|---|
| $T_n(b,c)^3$ · VI | 40 | [VI1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVI/VI1) | [孙智伟三式](notes/sun_vi_square_zh.md) · [十六条代数取值](notes/sun_vi_search_zh.md) · [五个参数族](notes/sun_vi_rational_zh.md) · [相邻项消元](notes/sun_vi_telescoping_zh.md) |
| $T_n(a,c)T_n(b,d)^2$ · VIII | 13 | [VIII1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVIII/VIII1) | [两条混合式](notes/sun_mixed_45_zh.md) · [另外五条](notes/sun_viii_five_zh.md) |
| $\binom{2n}{n}T_n(a,c)T_{2n}(b,d)$ · X | 8 | [X1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SX/X1) | [三条原式](notes/sun_x_square_zh.md) · [另外五条](notes/sun_x_five_zh.md) |
| Zagier $Z_n$ | 29 | [ZT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/ZT/ZT04) | [原式与伴随式](notes/sun_zagier_zh.md) |
| Franel $f_n$ | 17 | [FT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/FT/FT13) | [十二条原式](notes/sun_franel_zh.md) · [另外五条](notes/franel_five_zh.md) |
| $g_n$ | 13 | [GT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT11) | [二项变换与配平方](notes/sun_gn_zh.md) |
| Apéry $\beta_n$ | 12 | [BT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/BT/BT01) | [原式与伴随式](notes/sun_apery_beta_zh.md) · [另外五条](notes/sun_apery_beta_five_zh.md) |
| $w_n$ | 12 | [WN07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN07) | [原式与边界情形](notes/sun_wn_zh.md) · [另外五条](notes/sun_wn_five_zh.md) |

同一通项在几份笔记中出现时只收一次。例如 [GT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT11) 的证明用到了 [FT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/FT/FT13)，两条公式可以互相跳转。VI 型的通式与系数表在族内展开，只有具体取值计入条数。

Four entries have convergence factor $1$. The **Boundary convergence** filter selects [ZW056](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW056), [VI-L](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVI/VI-L), [GT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT01) and [WN-R](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN-R). The proof notes address ordinary convergence in each case.

## 公式记号

超几何级数统一写成 Pochhammer 商。上下参数分别处理，每个列表至多六项时直接列出，有相同参数时合并成幂。更长的列表用乘积号，重复项按重数计算。下参数中固定的三个 $1$ 单列为 $(1)_n^3$。例如 Ramanujan 的公式写作

$$
\sum_{n=0}^{\infty}
\frac{(1/4,1/2,3/4)_n}{(1)_n^3}
\left(\frac{1}{3^8\cdot11^4}\right)^n(26390n+1103)
=\frac{9801\sqrt2}{4\pi}.
$$

有理收敛比先约分，分子和分母分别在达到四位数时分解为质因数幂的乘积。中心二项式系数写成 $\binom{2n}{n}$，内和中按对应下标展开。

## 收录口径

- 双圆原表有 836 条，另有 124 条高阶特例。含 U 类证明的 736 条与这 124 条共用双圆参数族入口。原表中的多条证明编号保留为搜索别名。
- 二角表的重合项沿用双圆编号。三个连续参数通式随族列出。三至六阶循环按核归类，三阶和四阶同时可从超几何分类访问。
- 三项式按 I 至 X 型及与各组合数的乘积归类。同族可含一次权重、高次权重和有理函数权重。后者显示分子和分母的次数，筛选时另列。
- 总数统计图谱所列的具体取值。不同的条目可能有代数变换关系。文献出处及核验范围见各篇笔记，收录本身不涉及优先权认定。

For a summand $u_n$ the index reports $|\rho|=\limsup |u_n|^{1/n}$ and $-\log_{10}|\rho|$ asymptotic decimal digits per term. Numerical checks help catch transcription errors. See the linked notes for mathematical arguments and the coverage of each computation.

## Files and local use

Open [index.html](index.html) directly in a browser. All assets needed to display the formulas are local. Source links open the proof notes on GitHub or the cited papers. An HTTP server, package installation and a build step are optional. For a local HTTP preview, run `python -m http.server 8000` from this directory.

- [atlas.js](atlas.js) contains an array of families. Each family has an ID, bilingual names, a representative ID in `pick`, an array of `items`, and common notation. The original 1,272 entries retain their IDs and links.
- [sun.js](sun.js) supplies source locations and specializations. [collection.js](collection.js) adds 19 families, attaches provenance to existing rows and inserts each additional record once. The topic page, full index, LaTeX and JSON exports all read this merged catalogue.
- For hypergeometric records, `A` and `B` list the upper and extra lower parameters. Each side uses direct notation through six entries and a product above six. The denominator always includes $(1)_n^3$. Lists retain multiplicities. `q` stores a signed reduced fraction. Algebraic bases use `argument` with optional `exponent`. Polynomial coefficients in `P` run from constant to leading term, with value $C/\pi$. Explicit weights and right-hand sides use `weight` and `rhs`.
- Other entries use `eq` and optional `defs`. When available, `absRate` stores their exact rational convergence factor. The numeric `rho` is its positive approximation for ranking. Exact integers and fractions stay in strings. JSON exports include a `latex` field with the typeset notation.
- [notation.js](notation.js) generates the displayed equations and copyable LaTeX. [KaTeX 0.16.22](vendor/KaTeX-LICENSE.txt) and its WOFF2 fonts are bundled locally.

## Checks

Run the commands below from the project root. Use Node.js for the structural check and Python 3.10+ with mpmath, SymPy and python-flint for the numerical and algebraic checks. Run the code in trusted copies of the notes, since the Sun check uses Python definitions from their code blocks.

```sh
node tests/check.cjs
node tests/check_pi2.cjs
python tests/check_pi2.py
python tests/check_sums.py
python tests/check_trinomials.py
python notes/iv_geometric_verify.py
python notes/trinomial/iv/verify.py
python notes/trinomial/iv/diagonal.py
python notes/trinomial/v/verify.py
python tests/check_sun.py
python tests/check_square.py
python notes/ten_corner_series.py --sum
python notes/sun_vii7_square.py
```

The structural test checks IDs, representative entries, notation, parameter counts, prime decompositions, source links and rendering. The first numerical test sums all 960 DC and HO entries. The trinomial test reads the TeX of the 127 original entries in eight families, all 18 IVG formulas and all 47 IVQ, IVD and VG formulas, then recomputes the sums by recurrence. It uses the Shanks transformation for the three original boundary cases. The IV and V scripts check the rational maps, the transformations and the interval bounds. The Sun check compares the new formulas with the reference tables, checks the 126 linked IDs and 494 rates, and evaluates all 28 additional sums. See [the interval verification](notes/sun_public_1pi_intervals_zh.md) for the first 466 values, including ZW056. The square-completion check compares all 76 records with the certificates and runs interval summation with a tail bound. The final scripts check the ten corner identities and the VII7 construction.
