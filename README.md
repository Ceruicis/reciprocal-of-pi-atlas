# Pi Atlas · 1/π 级数图谱

[打开图谱 · Browse Pi Atlas](https://ceruicis.github.io/reciprocal-of-pi-atlas/) · [推导与脚本](notes/) · [公式数据](atlas.js)

这里按参数族或共同构造整理 **41 组、1,145 条** 关于 $1/\pi$ 的级数。同族特例共用一个入口，可以按编号、参数、权重次数、超几何阶数和收敛速度检索。打开条目可以复制 LaTeX、复制固定链接或导出 JSON。

A bilingual, searchable index of series for $1/\pi$. Each family has a single entry in the index. Its detail view lists individual specializations, exact formulas, and links to the mathematical notes in Chinese.

| Example | Entry | Notes |
|---|---|---|
| Super Catalan numbers · 超 Catalan 数 | [SC05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SC/SC05) | [十条公式](notes/ten_corner_series_zh.md) · [配平方证明](notes/ten_corner_proof_zh.md) |
| Ramanujan · 1103 | [TA165](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/K4/TA165) | [二角配对](notes/ramanujan_1103_two_angle_proof_zh.md) |
| Zhi-Wei Sun · 三项式 | [VII7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SVII/VII7) | [角点积分](notes/sun_vii7_square_zh.md) |
| Rational cover · 有理覆盖 | [DC001](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCR/DC001) | [收敛比为 −1/640000 的公式](notes/powered_two_angle_fast_pi_zh.md) |
| Two circles · 双圆 | [HO124](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/DCU/HO124) | [高阶核](notes/high_order_kernels_zh.md) · [连续参数](notes/circle_hour_families_zh.md) |

## 收录口径

- 双圆原表有 836 条，另有 124 条高阶特例。含 U 类证明的 736 条与这 124 条共用双圆参数族入口。原表中的多条证明编号保留为搜索别名。
- 二角表的重合项沿用双圆编号。三个连续参数通式随族列出。三至六阶循环按核归类，三阶和四阶同时可从超几何分类访问。
- 三项式采用孙智伟清单中的编号，包含 I 至 V 型的 51 条及 VII2、VII7。另有超 Catalan 数、Apéry 数、Franel 数和组合数内和。
- 总数统计图谱所列的具体取值。不同的条目可能有代数变换关系。文献出处及核验范围见各篇笔记，收录本身不涉及优先权认定。

For a summand $u_n$ the index reports $|\rho|=\limsup |u_n|^{1/n}$ and $-\log_{10}|\rho|$ asymptotic decimal digits per term. Numerical checks help catch transcription errors. See the linked notes for mathematical arguments and the coverage of each computation.

## Files and local use

Open [index.html](index.html) directly in a browser. All assets are local. An HTTP server, package installation and a build step are optional. For a local HTTP preview, run `python -m http.server 8000` from this directory.

- [atlas.js](atlas.js) contains an array of families. Each family has an ID, bilingual names, a representative ID in `pick`, an array of `items`, and common notation. The interface computes counts from these records.
- The exact equation is stored in `eq` with any additional `defs`, or as `A`, `B`, `q`, `P`, `C`. In the latter representation the summand is $q^n(A)_n P(n)/((1)_n^3(B)_n)$ and the value is $C/\pi$. The comma-separated integer coefficients of `P` run from constant to leading term. Exact integers and fractions are stored as strings. The numeric field `rho` is a positive approximation for ranking.
- [notation.js](notation.js) generates the displayed equations and copyable LaTeX. [KaTeX 0.16.22](vendor/KaTeX-LICENSE.txt) and its WOFF2 fonts are bundled locally.

## Checks

Run the commands below from the project root. The first uses Node.js and the bundled renderer. The second needs Python and mpmath. The last two require SymPy and mpmath.

```sh
node tests/check.cjs
python tests/check_sums.py
python notes/ten_corner_series.py --sum
python notes/sun_vii7_square.py
```

The structural test checks unique IDs, representative entries, notation, parameter counts, source links and formula rendering. The numerical test independently sums all 960 DC and HO entries. The final scripts check the ten corner identities and the VII7 construction.
