# 八至十二阶配平方级数

[图谱中的 76 条公式](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square) · [第一批推导](first/proof.md) · [第二批推导](second/proof.md) · [区间求和](check_sums.py)

每一条公式都写成

$$
\sum_{n=0}^{\infty}
\frac{\prod_{a\in A}(a)_n}{(1)_n^3\prod_{b\in B}(b)_n}
q^nP(n)=\frac{C}{\pi},\quad
|A|=r,\quad |B|=r-3,\quad \deg P=r-2.
$$

阶数 $r$ 指约分后的阶数。参数按重数计。两批的 76 个有符号收敛比给出 57 种不同的 Pochhammer 商。第二批的 R12 与原图谱 [TA055](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/P19/TA055) 相同，沿用原链接。原表编号前加 SQ 即为本表编号。

有理数要求存在素数 $p$ 满足 $p\nmid v_p(q)$，表内给出所有符合条件的赋值。二次无理数单列。合并相邻项的 8 条派生式保留在[独立入口](https://ceruicis.github.io/reciprocal-of-pi-atlas/#atlas/square/paired)，详情页同时标出原式收敛比。每一节按 $|q|$ 递增排列。

## 证书和复算

第一批的 [N 组](first/rational.json) 和 [C 组](first/cover.json) 保留了原表中的 `source_id`。第一批的 [T 组](first/quadratic.json) 按文件顺序从 T01 编到 T20。第二批的 [R 组](second/rational.json) 和 [Q 组](second/quadratic.json) 使用 `id`。R 组派生式的 `parent` 字段给出低阶原式。

使用 Python 3.10 以上版本，安装 SymPy、mpmath 和 python-flint，从仓库根目录运行

```sh
python notes/square/first/rational.py
python notes/square/first/cover.py
python notes/square/first/quadratic.py
python notes/square/second/rational.py
python notes/square/second/quadratic.py
python tests/check_square.py
```

前五个程序检查配平方与权重。最后一个程序比对网页数据、验证赋值条件，并调用区间求和程序。计入尾项界后，每条公式的相对误差均小于 $10^{-100}$。

## 有理数 · 直接配平方 · 33 条

| 图谱链接 | 批次 | 阶数 | $q$ 近似值 | 素数赋值 |
|---|---:|---:|---:|---|
| <a name="sqc01"></a>[SQC01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC01) | 1 | 11 | -5.61122405e-06 | $v_{3}=-7$ |
| <a name="sqc02"></a>[SQC02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC02) | 1 | 11 | 1.69350878e-05 | $v_{3}=-10$ |
| <a name="sqn20"></a>[SQN20](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN20) | 1 | 11 | -5.68136435e-05 | $v_{2}=-29$ |
| <a name="sqc03"></a>[SQC03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC03) | 1 | 9 | -6.89090487e-05 | $v_{3}=-11$ |
| <a name="sqn22"></a>[SQN22](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN22) | 1 | 11 | -0.000157160684 | $v_{2}=-29$ |
| <a name="sqn23"></a>[SQN23](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN23) | 1 | 11 | 0.000444175831 | $v_{3}=-7$ |
| <a name="sqn24"></a>[SQN24](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN24) | 1 | 11 | -0.000616467486 | $v_{3}=-5$ |
| <a name="sqn25"></a>[SQN25](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN25) | 1 | 11 | -0.000826908584 | $v_{3}=-10$ |
| <a name="sqn27"></a>[SQN27](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN27) | 1 | 11 | -0.000974170842 | $v_{2}=-27$ |
| <a name="sqn29"></a>[SQN29](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN29) | 1 | 11 | -0.00152960605 | $v_{2}=-23$ |
| <a name="sqn32"></a>[SQN32](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN32) | 1 | 11 | -0.00209311235 | $v_{2}=-11$ |
| <a name="sqr06"></a>[SQR06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR06) | 2 | 12 | 0.0140378286 | $v_{3}=5,\ v_{5}=-13$ |
| <a name="sqn36"></a>[SQN36](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN36) | 1 | 11 | -0.0159998013 | $v_{2}=-25$ |
| <a name="sqn37"></a>[SQN37](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN37) | 1 | 11 | -0.0193710244 | $v_{2}=-11$ |
| <a name="sqr08"></a>[SQR08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR08) | 2 | 12 | 0.0281412728 | $v_{3}=-23$ |
| <a name="sqr09"></a>[SQR09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR09) | 2 | 12 | -0.0303065201 | $v_{3}=-11$ |
| <a name="sqc05"></a>[SQC05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC05) | 1 | 8 | 0.0322841968 | $v_{3}=-13$ |
| <a name="sqc06"></a>[SQC06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC06) | 1 | 10 | 0.0357627869 | $v_{3}=1$ |
| <a name="sqn08"></a>[SQN08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN08) | 1 | 10 | 0.13122 | $v_{3}=8$ |
| <a name="sqn50"></a>[SQN50](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN50) | 1 | 11 | -0.133483887 | $v_{3}=7$ |
| <a name="sqr12"></a>[SQR12 = TA055](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/P19/TA055) | 2 | 10 | 0.162158644 | $v_{2}=33,\ v_{19}=-10$ |
| <a name="sqn65"></a>[SQN65](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN65) | 1 | 12 | 0.175249354 | $v_{2}=-23$ |
| <a name="sqc10"></a>[SQC10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC10) | 1 | 9 | 0.219231193 | $v_{3}=-14$ |
| <a name="sqc11"></a>[SQC11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC11) | 1 | 10 | 0.227552729 | $v_{3}=-14$ |
| <a name="sqn10"></a>[SQN10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN10) | 1 | 10 | 0.249387735 | $v_{2}=-19$ |
| <a name="sqr13"></a>[SQR13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR13) | 2 | 12 | -0.251506143 | $v_{3}=-4$ |
| <a name="sqn67"></a>[SQN67](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN67) | 1 | 12 | 0.286804696 | $v_{3}=10$ |
| <a name="sqr14"></a>[SQR14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR14) | 2 | 12 | 0.318823269 | $v_{2}=-45$ |
| <a name="sqr15"></a>[SQR15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQR15) | 2 | 11 | 0.441782892 | $v_{3}=2$ |
| <a name="sqn54"></a>[SQN54](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN54) | 1 | 11 | -0.515565625 | $v_{3}=11$ |
| <a name="sqc08"></a>[SQC08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQC08) | 1 | 9 | 0.5625 | $v_{3}=2$ |
| <a name="sqn76"></a>[SQN76](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN76) | 1 | 12 | 0.828777047 | $v_{2}=-33$ |
| <a name="sqn79"></a>[SQN79](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQV/SQN79) | 1 | 12 | 0.930834735 | $v_{2}=-15$ |

## 有理数 · 合并相邻项 · 8 条

| 图谱链接 | 批次 | 阶数 | $q$ 近似值 | 素数赋值 |
|---|---:|---:|---:|---|
| <a name="sqr01"></a>[SQR01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR01) | 2 | 12 | 1.07657836e-05 | $v_{13}=-14$ |
| <a name="sqr02"></a>[SQR02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR02) | 2 | 8 | 0.000284765625 | $v_{5}=-4$ |
| <a name="sqr03"></a>[SQR03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR03) | 2 | 12 | 0.00259285269 | $v_{3}=14$ |
| <a name="sqr04"></a>[SQR04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR04) | 2 | 12 | 0.00360137265 | $v_{3}=-14,\ v_{5}=8,\ v_{13}=-14$ |
| <a name="sqr05"></a>[SQR05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR05) | 2 | 8 | 0.00639467 | $v_{3}=2,\ v_{7}=-8$ |
| <a name="sqr07"></a>[SQR07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR07) | 2 | 10 | 0.0243590214 | $v_{3}=-16$ |
| <a name="sqr10"></a>[SQR10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR10) | 2 | 12 | 0.0330850036 | $v_{7}=-16$ |
| <a name="sqr11"></a>[SQR11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQP/SQR11) | 2 | 8 | 0.0403763957 | $v_{3}=-10$ |

## 二次无理数 · 35 条

| 图谱链接 | 批次 | 阶数 | $q$ 近似值 | 二次域 |
|---|---:|---:|---:|---|
| <a name="sqt08"></a>[SQT08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT08) | 1 | 12 | 5.20518147e-09 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt05"></a>[SQT05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT05) | 1 | 11 | -1.33287069e-06 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq01"></a>[SQQ01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ01) | 2 | 10 | 4.20116227e-06 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt02"></a>[SQT02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT02) | 1 | 9 | -4.33384043e-06 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq02"></a>[SQQ02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ02) | 2 | 12 | 3.00780057e-05 | $\mathbb Q(\sqrt{6})$ |
| <a name="sqq03"></a>[SQQ03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ03) | 2 | 11 | -6.75341893e-05 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqt06"></a>[SQT06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT06) | 1 | 11 | -7.62710438e-05 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq04"></a>[SQQ04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ04) | 2 | 9 | 9.44920772e-05 | $\mathbb Q(\sqrt{6})$ |
| <a name="sqt07"></a>[SQT07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT07) | 1 | 11 | -0.000291960376 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq05"></a>[SQQ05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ05) | 2 | 8 | 0.000724266777 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq06"></a>[SQQ06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ06) | 2 | 12 | 0.000846836638 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt13"></a>[SQT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT13) | 1 | 8 | 0.00332723564 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt01"></a>[SQT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT01) | 1 | 8 | 0.0043610743 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq07"></a>[SQQ07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ07) | 2 | 10 | -0.00481814445 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqt12"></a>[SQT12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT12) | 1 | 12 | 0.00693181303 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt15"></a>[SQT15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT15) | 1 | 11 | -0.00827929536 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt16"></a>[SQT16](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT16) | 1 | 11 | -0.0178082963 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt03"></a>[SQT03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT03) | 1 | 9 | 0.0192725778 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq08"></a>[SQQ08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ08) | 2 | 8 | 0.0214724888 | $\mathbb Q(\sqrt{17})$ |
| <a name="sqt17"></a>[SQT17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT17) | 1 | 11 | -0.0246915619 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt11"></a>[SQT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT11) | 1 | 9 | -0.0291494101 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt09"></a>[SQT09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT09) | 1 | 12 | 0.0458871371 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt04"></a>[SQT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT04) | 1 | 10 | 0.103392615 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq09"></a>[SQQ09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ09) | 2 | 12 | 0.159137378 | $\mathbb Q(\sqrt{13})$ |
| <a name="sqt10"></a>[SQT10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT10) | 1 | 12 | -0.168191484 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq10"></a>[SQQ10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ10) | 2 | 12 | 0.288809008 | $\mathbb Q(\sqrt{6})$ |
| <a name="sqq11"></a>[SQQ11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ11) | 2 | 11 | -0.390212534 | $\mathbb Q(\sqrt{5})$ |
| <a name="sqq12"></a>[SQQ12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ12) | 2 | 8 | 0.401181378 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt18"></a>[SQT18](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT18) | 1 | 11 | -0.604957846 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt14"></a>[SQT14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT14) | 1 | 10 | 0.714956419 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq13"></a>[SQQ13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ13) | 2 | 8 | 0.835803233 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqt19"></a>[SQT19](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT19) | 1 | 11 | -0.838786254 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq14"></a>[SQQ14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ14) | 2 | 9 | 0.907312915 | $\mathbb Q(\sqrt{6})$ |
| <a name="sqt20"></a>[SQT20](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQT20) | 1 | 12 | 0.950948452 | $\mathbb Q(\sqrt{2})$ |
| <a name="sqq15"></a>[SQQ15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#f/SQQ/SQQ15) | 2 | 12 | 0.977248746 | $\mathbb Q(\sqrt{2})$ |
