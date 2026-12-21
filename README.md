# Pi Atlas · 1/π 级数图谱

[打开图谱 · Browse Pi Atlas](https://ceruicis.github.io/reciprocal-of-pi-atlas/) · [推导与脚本](notes/) · [公式数据](atlas.js)

这里按参数族或共同构造整理 **49 组、1,272 条** 关于 $1/\pi$ 的级数。同族特例共用一个入口，可以按编号、参数、权重次数、超几何阶数和收敛速度检索。打开条目可以复制 LaTeX、复制固定链接或导出 JSON。

A bilingual, searchable index of series for $1/\pi$. Each family has a single entry in the index. Its detail view lists individual specializations, exact formulas, and links to the mathematical notes in Chinese.

| Example | Entry | Notes |
|---|---|---|
| Super Catalan numbers · 超 Catalan 数 | [SC05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SC/SC05) | [十条公式](notes/ten_corner_series_zh.md) · [配平方证明](notes/ten_corner_proof_zh.md) |
| Ramanujan · 1103 | [TA165](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/TA165) | [二角配对](notes/ramanujan_1103_two_angle_proof_zh.md) |
| Zhi-Wei Sun · 三项式 | [VII7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVII/VII7) | [角点积分](notes/sun_vii7_square_zh.md) |
| Rational cover · 有理覆盖 | [DC001](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCR/DC001) | [收敛比为 −1/640000 的公式](notes/powered_two_angle_fast_pi_zh.md) |
| Two circles · 双圆 | [HO124](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCU/HO124) | [高阶核](notes/high_order_kernels_zh.md) · [连续参数](notes/circle_hour_families_zh.md) |

## 三项式级数 · Trinomial series

以下 8 组共 127 条。点击编号进入相应的公式族，也可以在图谱中搜索原文式号，例如 `5.24`、`7.11` 或 `9.1`。最近得到的五条 $w_n$ 级数从 [WN06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN06) 排到 [WN10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN10)。

| 族 · Family | 条数 · Count | 示例 · Entry | 证明和通式 · Notes |
|---|---:|---|---|
| $T_n(b,c)^3$ · VI | 37 | [VI1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVI/VI1) | [孙智伟三式](notes/sun_vi_square_zh.md) · [十六条代数取值](notes/sun_vi_search_zh.md) · [五个参数族](notes/sun_vi_rational_zh.md) · [相邻项消元](notes/sun_vi_telescoping_zh.md) |
| $T_n(a,c)T_n(b,d)^2$ · VIII | 7 | [VIII1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVIII/VIII1) | [两条混合式](notes/sun_mixed_45_zh.md) · [另外五条](notes/sun_viii_five_zh.md) |
| $\binom{2n}{n}T_n(a,c)T_{2n}(b,d)$ · X | 8 | [X1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SX/X1) | [三条原式](notes/sun_x_square_zh.md) · [另外五条](notes/sun_x_five_zh.md) |
| Zagier $Z_n$ | 26 | [ZT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/ZT/ZT04) | [原式与伴随式](notes/sun_zagier_zh.md) |
| Franel $f_n$ | 17 | [FT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/FT/FT13) | [十二条原式](notes/sun_franel_zh.md) · [另外五条](notes/franel_five_zh.md) |
| $g_n$ | 13 | [GT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT11) | [二项变换与配平方](notes/sun_gn_zh.md) |
| Apéry $\beta_n$ | 7 | [BT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/BT/BT01) | [原式与伴随式](notes/sun_apery_beta_zh.md) · [另外五条](notes/sun_apery_beta_five_zh.md) |
| $w_n$ | 12 | [WN07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN07) | [原式与边界情形](notes/sun_wn_zh.md) · [另外五条](notes/sun_wn_five_zh.md) |

同一通项在几份笔记中出现时只收一次。例如 [GT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT11) 的证明用到了 [FT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/FT/FT13)，两条公式可以互相跳转。VI 型的通式与系数表在族内展开，只有具体取值计入条数。

Three entries have convergence factor $1$. The **Boundary convergence** filter selects [VI-L](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVI/VI-L), [GT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/GT/GT01) and [WN-R](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/WN/WN-R). The proof notes address ordinary convergence in each case.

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
- 三项式还包括孙智伟清单中 I 至 V 型的 51 条及 VII2、VII7。原文编号和图谱编号都可以检索。
- 总数统计图谱所列的具体取值。不同的条目可能有代数变换关系。文献出处及核验范围见各篇笔记，收录本身不涉及优先权认定。

For a summand $u_n$ the index reports $|\rho|=\limsup |u_n|^{1/n}$ and $-\log_{10}|\rho|$ asymptotic decimal digits per term. Numerical checks help catch transcription errors. See the linked notes for mathematical arguments and the coverage of each computation.

## Files and local use

Open [index.html](index.html) directly in a browser. All assets are local. An HTTP server, package installation and a build step are optional. For a local HTTP preview, run `python -m http.server 8000` from this directory.

- [atlas.js](atlas.js) contains an array of families. Each family has an ID, bilingual names, a representative ID in `pick`, an array of `items`, and common notation. The interface computes counts from these records.
- For hypergeometric records, `A` and `B` list the upper and extra lower parameters. Each side uses direct notation through six entries and a product above six. The denominator always includes $(1)_n^3$. Lists retain multiplicities. `q` stores a signed reduced fraction. Algebraic bases use `argument` with optional `exponent`. Polynomial coefficients in `P` run from constant to leading term, with value $C/\pi$. Explicit weights and right-hand sides use `weight` and `rhs`.
- Other entries use `eq` and optional `defs`. When available, `absRate` stores their exact rational convergence factor. The numeric `rho` is its positive approximation for ranking. Exact integers and fractions stay in strings. JSON exports include a `latex` field with the typeset notation.
- [notation.js](notation.js) generates the displayed equations and copyable LaTeX. [KaTeX 0.16.22](vendor/KaTeX-LICENSE.txt) and its WOFF2 fonts are bundled locally.

## Checks

Run the commands below from the project root. The first uses Node.js and the bundled renderer. The two numerical checks use Python 3.9+ and mpmath. The final two scripts also use SymPy.

```sh
node tests/check.cjs
python tests/check_sums.py
python tests/check_trinomials.py
python notes/ten_corner_series.py --sum
python notes/sun_vii7_square.py
```

The structural test checks IDs, representative entries, notation, parameter counts, prime decompositions, source links and rendering. The first numerical test sums all 960 DC and HO entries. The second reads the TeX of the 127 entries in the table above and recomputes the sums by recurrence. It uses the Shanks transformation for the three boundary cases. The final scripts check the ten corner identities and the VII7 construction.
