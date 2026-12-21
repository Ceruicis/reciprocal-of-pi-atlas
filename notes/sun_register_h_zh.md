# 孙智伟的 $1/\pi$ 级数对照表（4/4）预印本旧版补遗

[返回总表](sun_public_1pi_index_zh.md) · [1–188](sun_register_a_zh.md) · [189–320](sun_register_bc_zh.md) · [321–424](sun_register_de_zh.md) · **425–466**

第 425–466 条，共 42 条。序号对应专题的 ZW 编号，末栏可打开图谱中的公式。

点击原式编号可读证明。每行给出一个等式，核这一栏写出 $U_n$ 的名称与参数，无 $h$ 栏时取 $h(n)=1$。

$$
\sum_{n=0}^{\infty} U_n\frac{h(n)P(n)}{M^n}=\frac{\Lambda}{\pi}.
$$

“校”标出按校正值列出的条目。“替”表示同核替代式。分母 $M$ 包含符号，核自身也可有指数增长。以下用 $C_n=\binom{2n}n$，$J_n=\binom{3n}n$，$L_n=\binom{4n}{2n}$，$T_n(b,c)=[X^n](X^2+bX+c)^n$。有限和的下标默认从 $0$ 到 $n$，越界的二项式系数为零。

## [1102.5649v4](https://arxiv.org/pdf/1102.5649v4) 和 [v9](https://arxiv.org/pdf/1102.5649v9)

$$
D(x)=C_n\sum_k C_k^2 C_{n-k}x^{n-k},\qquad
 t=\sum_k \binom nk^2\binom{n+k}k\binom{2k}n.
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 425 | [v4 2.11](sun_cooper_history_zh.md) | $D(4)$ | $128$ | $n$ | $\sqrt{2}$ | [ZW425](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW425) |
| 426 | [v4 2.13](sun_cooper_history_zh.md) | $D(4)$ | $576$ | $8n+1$ | $9/2$ | [ZW426](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW426) |
| 427 | [v4 2.14](sun_cooper_history_zh.md) | $D(4)$ | $-2^{6}\cdot 3^{2}\cdot 7$ | $8n+1$ | $9\sqrt{7}/8$ | [ZW427](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW427) |
| 428 | [v9 4.2](sun_cooper_history_zh.md) | $t$ | $-64$ | $39n+10$ | $64\sqrt{7}/7$ | [ZW428](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CO/ZW428) |
| 429 | [v9 4.3](sun_cooper_history_zh.md) | $t$ | $125$ | $21n+4$ | $125/8$ | [ZW429](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CO/ZW429) |
| 430 | [v9 4.4](sun_cooper_history_zh.md) | $t$ | $-2^{3}\cdot 11^{3}$ | $11895n+1286$ | $10648\sqrt{7}/7$ | [ZW430](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CO/ZW430) |

## [1102.5649v19](https://arxiv.org/pdf/1102.5649v19#page=9) 的卷积

$$
\mathcal Y(d)=\sum_{k=0}^n\frac{(a)_k(b)_k}{(k!)^2}
\frac{(1-a)_{n-k}(1-b)_{n-k}}{((n-k)!)^2},\qquad
a=\frac1{2d},\quad b=\frac12-a.
$$

第 437、438 行的右端在原文中互换。

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 431 | [v19 4.13](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(3)$ | $-16$ | $6n+1$ | $96\sqrt{51}/289$ | [ZW431](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW431) |
| 432 | [v19 4.14](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(3)$ | $-16/9$ | $50n+19$ | $32\sqrt{3}/3$ | [ZW432](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW432) |
| 433 | [v19 4.15](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(3)$ | $125/4$ | $363n+38$ | $75\sqrt{15}/2$ | [ZW433](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW433) |
| 434 | [v19 4.16](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(3)$ | $-2^{10}$ | $150n+13$ | $6144\sqrt{123}/1681$ | [ZW434](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW434) |
| 435 | [v19 4.17](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(3)$ | $-2^{4}\cdot 5^{6}$ | $16854n+985$ | $1500000\sqrt{267}/7921$ | [ZW435](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW435) |
| 436 | [v19 4.24](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $-4$ | $4n+1$ | $16\sqrt{5}/25$ | [ZW436](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW436) |
| 437 | [v19 4.25](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $9$ | $16n+1$ | $3\sqrt{6}$ | 校 [ZW437](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW437) |
| 438 | [v19 4.26](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $-48$ | $196n+23$ | $64$ | 校 [ZW438](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW438) |
| 439 | [v19 4.27](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $81/32$ | $49n-9$ | $81/2$ | [ZW439](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW439) |
| 440 | [v19 4.28](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $81$ | $32n+3$ | $81\sqrt{10}/25$ | [ZW440](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW440) |
| 441 | [v19 4.29](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(4)$ | $-324$ | $100n+9$ | $1296\sqrt{13}/169$ | [ZW441](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW441) |
| 442 | [v19 4.36](sun_early_cauchy_history_zh.md) | $\mathcal{Y}(6)$ | $-512$ | $27n+2$ | $512\sqrt{19}/361$ | [ZW442](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW442) |

## [1103.4325v1](https://arxiv.org/pdf/1103.4325v1#page=10) 的四次 Franel 数

$$
Y=\sum_k\binom nk^4.
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 443 | [四次 1](sun_fourth_franel_history_zh.md) | $Y$ | $-20$ | $3n+1$ | $5/2$ | [ZW443](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW443) |
| 444 | [四次 2](sun_fourth_franel_history_zh.md) | $Y$ | $-64$ | $4n+1$ | $32\sqrt{15}/45$ | [ZW444](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW444) |
| 445 | [四次 3](sun_fourth_franel_history_zh.md) | $Y$ | $196$ | $60n+11$ | $14\sqrt{7}$ | [ZW445](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW445) |
| 446 | [四次 4](sun_fourth_franel_history_zh.md) | $Y$ | $-324$ | $17n+3$ | $81\sqrt{5}/20$ | [ZW446](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW446) |
| 447 | [四次 5](sun_fourth_franel_history_zh.md) | $Y$ | $2^{4}\cdot 3^{4}$ | $130n+18$ | $81\sqrt{2}/2$ | [ZW447](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW447) |
| 448 | [四次 6](sun_fourth_franel_history_zh.md) | $Y$ | $2^{4}\cdot 19^{2}$ | $408n+47$ | $76\sqrt{95}/5$ | [ZW448](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW448) |

## [1911.05456v7](https://arxiv.org/pdf/1911.05456v7#page=31) 的卷积

$$
S(x)=\sum_k\binom nk^2 T_k(1,x)T_{n-k}(1,x).
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 449 | [v7 4.1](sun_Sn_history_square_zh.md) | $S(-6)$ | $24$ | $7n+3$ | $15\sqrt{2}/2$ | [ZW449](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW449) |
| 450 | [v7 4.2](sun_Sn_history_square_zh.md) | $S(7)$ | $-28$ | $12n+5$ | $6\sqrt{7}$ | [ZW450](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW450) |
| 451 | [v7 4.3](sun_Sn_history_square_zh.md) | $S(-20)$ | $80$ | $84n+29$ | $24\sqrt{15}$ | [ZW451](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW451) |
| 452 | [v7 4.4](sun_Sn_history_square_zh.md) | $S(25)$ | $-100$ | $3n+1$ | $25/8$ | [ZW452](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW452) |
| 453 | [v7 4.5](sun_Sn_history_square_zh.md) | $S(-56)$ | $224$ | $228n+67$ | $80\sqrt{7}$ | [ZW453](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW453) |
| 454 | [v7 4.6](sun_Sn_history_square_zh.md) | $S(169)$ | $-676$ | $399n+101$ | $2535/8$ | [ZW454](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW454) |
| 455 | [v7 4.7](sun_Sn_history_square_zh.md) | $S(-650)$ | $2^{3}\cdot 5^{2}\cdot 13$ | $2604n+563$ | $850\sqrt{39}/3$ | [ZW455](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW455) |
| 456 | [v7 4.8](sun_Sn_history_square_zh.md) | $S(1519)$ | $-2^{2}\cdot 7^{2}\cdot 31$ | $39468n+7817$ | $4410\sqrt{31}$ | [ZW456](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW456) |
| 457 | [v7 4.9](sun_Sn_history_square_zh.md) | $S(-2450)$ | $2^{3}\cdot 5^{2}\cdot 7^{2}$ | $41667n+7879$ | $40425\sqrt{6}/4$ | [ZW457](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW457) |
| 458 | [v7 4.10](sun_Sn_history_square_zh.md) | $S(70225)$ | $-2^{2}\cdot 5^{2}\cdot 53^{2}$ | $74613n+10711$ | $1615175/48$ | [ZW458](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW458) |

## [2506.01870v4](https://arxiv.org/pdf/2506.01870v4#page=7) 的无理参数

$$
U_4=C_n^2 L_n.
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 459 | [2.11](sun_irrational_history_zh.md) | $U_4$ | $9 (-208\sqrt{2}+300)^{4}$ | $(-8840+1012440\sqrt{2})n+50087+72132\sqrt{2}$ | $282534\sqrt{3}$ | [ZW459](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW459) |
| 460 | [2.12](sun_irrational_history_zh.md) | $U_4$ | $(-80640\sqrt{10}+255024)^{2}$ | $(-440\sqrt{10}+3680)n+25\sqrt{10}+272$ | $810\sqrt{14}$ | [ZW460](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW460) |
| 461 | [2.14](sun_irrational_history_zh.md) | $U_4$ | $(-32\sqrt{6}+84)^{4}$ | $(-280\sqrt{6}+9240)n+139\sqrt{6}+828$ | $3249\sqrt{2}$ | [CY4-06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/CY4-06) |
| 462 | [2.16](sun_irrational_history_zh.md) | $U_4$ | $(480\sqrt{65}+3876)^{4}$ | $(421850+1036830\sqrt{65})n-400375+80067\sqrt{65}$ | $974169\sqrt{10}/4$ | [ZW462](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW462) |
| 463 | [2.17](sun_irrational_history_zh.md) | $U_4$ | $361 (4080\sqrt{2}+5772)^{4}$ | $(218280\sqrt{2}+27724840)n-869892\sqrt{2}+1877581$ | $466578\sqrt{19}$ | [ZW463](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW463) |
| 464 | [2.19](sun_irrational_history_zh.md) | $U_4$ | $-3 (-343821600+25843168\sqrt{177})^{2}$ | $(1438420+1898208780\sqrt{177})n+604473269+90848259\sqrt{177}$ | $3287606784\sqrt{3}$ | [ZW464](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW464) |

## [1911.05456v4](https://arxiv.org/pdf/1911.05456v4) 和 [v5](https://arxiv.org/pdf/1911.05456v5) 中另外两处

$$
\begin{aligned}
w(b,c)&=T_n(b,c)\sum_{3j\le n}(-1)^j3^{n-3j}\binom n{3j}\binom{3j}j C_j,\\
\mathrm{III}(b,c)&=C_n L_n T_n(b,c)
\end{aligned}.
$$

第 465 行条件收敛。第 466 行列出同核替代式。原文等式的反证与新权重的推导见[专稿](sun_III13_prime_history_zh.md)。

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 465 | [v4 R](sun_wn_zh.md) | $w(10,-2)$ | $54$ | $1$ | $2n+1$ | $9\sqrt{3}/2$ | [WN-R](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN-R) |
| 466 | [v5 III13′](sun_III13_prime_history_zh.md) | $\mathrm{III}(23990402,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}\cdot 43^{2}$ | $\frac{n}{n+1}$ | $255838792n-7097090237$ | $58796347818\sqrt{2451}/35$ | 替 [III13r](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III13r) |
