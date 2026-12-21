# 孙智伟的 $1/\pi$ 级数对照表（1/4）早期清单与七种三项式

[返回总表](sun_public_1pi_index_zh.md) · **1–188** · [189–320](sun_register_bc_zh.md) · [321–424](sun_register_de_zh.md) · [425–466](sun_register_h_zh.md)

第 1–188 条，共 188 条。序号对应专题的 ZW 编号，末栏可打开图谱中的公式。

点击原式编号可读证明。每行给出一个等式，核这一栏写出 $U_n$ 的名称与参数，无 $h$ 栏时取 $h(n)=1$。

$$
\sum_{n=0}^{\infty} U_n\frac{h(n)P(n)}{M^n}=\frac{\Lambda}{\pi}.
$$

“校”标出按校正值列出的条目。“替”表示同核替代式。分母 $M$ 包含符号，核自身也可有指数增长。以下用 $C_n=\binom{2n}n$，$J_n=\binom{3n}n$，$L_n=\binom{4n}{2n}$，$T_n(b,c)=[X^n](X^2+bX+c)^n$。有限和的下标默认从 $0$ 到 $n$，越界的二项式系数为零。

本卷依据 [1102.5649v47](https://arxiv.org/pdf/1102.5649v47)。举例说，第 1 行展开为
$$
\sum_{n\ge0}\frac{13n+4}{(-12)^n}\binom{2n}n
\sum_{k=0}^n\binom nk^2\binom{n+k}k(-1/8)^k
=\frac{9\sqrt2}{2\pi}.
$$

## 猜想 2

$$
\begin{aligned}
 A(x)&=C_n\sum_k\binom nk^2\binom{n+k}k x^k,\\
 B(x)&=C_n\sum_k\binom nk C_k C_{n-k}x^{n-k},\\
 D(x)&=C_n\sum_k C_k^2 C_{n-k}x^{n-k}.
\end{aligned}
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 1 | [2.1](sun_early_apery_zh.md) | $A(-1/8)$ | $-12$ | $13n+4$ | $9\sqrt{2}/2$ | [ZW001](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW001) |
| 2 | [2.2](sun_early_apery_zh.md) | $A(-1/32)$ | $-36$ | $290n+61$ | $99\sqrt{2}$ | [ZW002](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW002) |
| 3 | [2.3](sun_early_apery_zh.md) | $A(1/64)$ | $60$ | $962n+137$ | $252\sqrt{5}$ | [ZW003](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW003) |
| 4 | [2.4](sun_early_36_square_zh.md) | $B(16)$ | $400$ | $12n+1$ | $25$ | [ZW004](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW004) |
| 5 | [2.5](sun_early_36_square_zh.md) | $B(-16)$ | $-384$ | $10n+1$ | $8\sqrt{6}$ | [ZW005](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW005) |
| 6 | [2.6](sun_early_36_square_zh.md) | $B(64)$ | $-2^{9}\cdot 7$ | $170n+37$ | $64\sqrt{14}/3$ | [ZW006](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW006) |
| 7 | [2.7](sun_early_36_square_zh.md) | $B(-64)$ | $2^{4}\cdot 3^{2}\cdot 5^{2}$ | $476n+103$ | $225$ | [ZW007](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW007) |
| 8 | [2.8](sun_early_36_square_zh.md) | $B(64)$ | $2^{4}\cdot 17^{2}$ | $140n+19$ | $289/3$ | [ZW008](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW008) |
| 9 | [2.9](sun_early_36_square_zh.md) | $B(-64)$ | $-2^{9}\cdot 3^{2}$ | $1190n+163$ | $576\sqrt{2}$ | [ZW009](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZP/ZW009) |
| 10 | [2.10](sun_early_36_square_zh.md) | $D(4)$ | $72$ | $n-1$ | $9$ | [ZW010](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW010) |
| 11 | [2.11](sun_early_36_square_zh.md) | $D(4)$ | $-192$ | $4n+1$ | $\sqrt{3}$ | [ZW011](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW011) |
| 12 | [2.12](sun_early_36_square_zh.md) | $D(6)$ | $100$ | $n-2$ | $50/3$ | [ZW012](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW012) |
| 13 | [2.13](sun_early_36_square_zh.md) | $D(-8)$ | $-192$ | $n$ | $3/2$ | [ZW013](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW013) |
| 14 | [2.14](sun_early_36_square_zh.md) | $D(12)$ | $256$ | $6n-1$ | $8\sqrt{3}$ | [ZW014](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW014) |
| 15 | [2.15](sun_early_36_square_zh.md) | $D(-14)$ | $-225$ | $17n-224$ | $1800$ | [ZW015](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW015) |
| 16 | [2.16](sun_early_36_square_zh.md) | $D(18)$ | $289$ | $15n-256$ | $2312$ | [ZW016](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW016) |
| 17 | [2.17](sun_early_36_square_zh.md) | $D(-32)$ | $-576$ | $20n-11$ | $90$ | [ZW017](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW017) |
| 18 | [2.18](sun_early_36_square_zh.md) | $D(-32)$ | $-2^{9}\cdot 3$ | $10n+1$ | $3\sqrt{6}$ | [ZW018](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW018) |
| 19 | [2.19](sun_early_36_square_zh.md) | $D(36)$ | $640$ | $3n-2$ | $5\sqrt{10}$ | [ZW019](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW019) |
| 20 | [2.20](sun_early_36_square_zh.md) | $D(36)$ | $2^{6}\cdot 5^{2}$ | $12n+1$ | $75/8$ | [ZW020](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW020) |
| 21 | [2.21](sun_early_36_square_zh.md) | $D(-60)$ | $2^{6}\cdot 7^{2}$ | $24n+5$ | $49\sqrt{3}/8$ | [ZW021](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW021) |
| 22 | [2.22](sun_early_36_square_zh.md) | $D(64)$ | $-2^{10}\cdot 3$ | $14n+3$ | $6$ | [ZW022](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW022) |
| 23 | [2.23](sun_early_36_square_zh.md) | $D(-192)$ | $-2^{6}\cdot 7^{2}$ | $20n-67$ | $490$ | [ZW023](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW023) |
| 24 | [2.24](sun_early_36_square_zh.md) | $D(196)$ | $2^{7}\cdot 5^{2}$ | $7n-24$ | $125\sqrt{2}$ | [ZW024](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW024) |
| 25 | [2.25](sun_early_36_square_zh.md) | $D(-392)$ | $-2^{6}\cdot 3^{2}\cdot 11$ | $5n-32$ | $495/2$ | [ZW025](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW025) |
| 26 | [2.26](sun_early_36_square_zh.md) | $D(396)$ | $2^{8}\cdot 5^{2}$ | $66n-427$ | $1000\sqrt{11}$ | [ZW026](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW026) |
| 27 | [2.27](sun_early_36_square_zh.md) | $D(-896)$ | $-2^{11}\cdot 3^{2}$ | $34n-7$ | $54\sqrt{2}$ | [ZW027](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW027) |
| 28 | [2.28](sun_early_36_square_zh.md) | $D(900)$ | $2^{6}\cdot 17^{2}$ | $24n-5$ | $867/16$ | [ZW028](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW028) |

## 猜想 3

$$
\begin{aligned}W(x)&=\sum_k\binom{n+k}{2k}C_k^2 C_{n-k}x^k,\\
 f_\pm(x)&=C_n x^{-n}\sum_k\binom nk^2\binom{2k}n(\pm x^2)^k,\\
 \tilde g(x)&=C_n\sum_k\binom nk^2 C_k x^k,\\
 o&=\sum_k\binom nk\binom{2k}n C_k C_{n-k}3^{2k-n}
\end{aligned}.
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 29 | [3.1](sun_early_franel_zh.md) | $W(-1/8)$ | $-8$ | $8n+3$ | $28\sqrt{3}/9$ | [ZW029](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW029) |
| 30 | [3.2](sun_early_franel_zh.md) | $W(1/12)$ | $12$ | $8n+1$ | $26\sqrt{3}/3$ | [ZW030](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW030) |
| 31 | [3.3](sun_early_franel_zh.md) | $W(-1/16)$ | $-16$ | $24n+7$ | $8\sqrt{3}$ | [ZW031](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW031) |
| 32 | [3.4](sun_early_franel_zh.md) | $W(1/20)$ | $20$ | $360n+51$ | $210\sqrt{3}$ | [ZW032](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW032) |
| 33 | [3.5](sun_early_franel_zh.md) | $W(-1/28)$ | $-28$ | $21n+5$ | $63\sqrt{2}/8$ | [ZW033](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW033) |
| 34 | [3.6](sun_early_franel_zh.md) | $W(1/32)$ | $32$ | $7n+1$ | $11\sqrt{2}/3$ | [ZW034](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW034) |
| 35 | [3.7](sun_early_franel_zh.md) | $W(-1/100)$ | $-100$ | $195n+31$ | $275\sqrt{6}/8$ | [ZW035](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW035) |
| 36 | [3.8](sun_early_franel_zh.md) | $W(1/104)$ | $104$ | $39n+5$ | $91\sqrt{6}/12$ | [ZW036](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW036) |
| 37 | [3.9](sun_early_franel_zh.md) | $W(-1/196)$ | $-196$ | $2856n+383$ | $637\sqrt{3}$ | [ZW037](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW037) |
| 38 | [3.10](sun_early_franel_zh.md) | $W(1/200)$ | $200$ | $14280n+1681$ | $3350\sqrt{3}$ | [ZW038](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW038) |
| 39 | [3.11](sun_early_franel_zh.md) | $f_+(6)$ | $240$ | $19n+3$ | $35\sqrt{6}/4$ | [ZW039](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW039) |
| 40 | [3.12](sun_early_franel_zh.md) | $f_+(14)$ | $289$ | $135n+8$ | $6647/14$ | [ZW040](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW040) |
| 41 | [3.13](sun_early_franel_zh.md) | $f_+(14)$ | $2^{4}\cdot 5^{2}\cdot 7$ | $297n+41$ | $325\sqrt{14}/8$ | [ZW041](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW041) |
| 42 | [3.14](sun_early_franel_zh.md) | $f_+(21)$ | $576$ | $770n+79$ | $468\sqrt{7}$ | [ZW042](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW042) |
| 43 | [3.15](sun_early_franel_zh.md) | $f_+(36)$ | $2^{4}\cdot 3^{2}\cdot 5^{2}\cdot 13$ | $209627n+22921$ | $58275\sqrt{26}/4$ | [ZW043](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW043) |
| 44 | [3.16](sun_early_franel_zh.md) | $f_+(45)$ | $2^{8}\cdot 3^{2}$ | $322n+41$ | $3456\sqrt{7}/35$ | [ZW044](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW044) |
| 45 | [3.17](sun_early_franel_zh.md) | $f_+(76)$ | $2^{4}\cdot 5\cdot 17^{2}\cdot 19$ | $205868n+18903$ | $1112650\sqrt{19}/81$ | [ZW045](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW045) |
| 46 | [3.18](sun_early_franel_zh.md) | $f_+(175)$ | $-2^{4}\cdot 43^{2}$ | $8851815n+1356374$ | $1349770\sqrt{7}$ | [ZW046](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW046) |
| 47 | [3.19](sun_early_franel_zh.md) | $f_+(300)$ | $2^{4}\cdot 3^{3}\cdot 13$ | $12980n-2303$ | $34398\sqrt{3}$ | [ZW047](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW047) |
| 48 | [3.20](sun_early_franel_zh.md) | $f_+(1156)$ | $2^{4}\cdot 5\cdot 19^{2}$ | $1391n+21$ | $229957\sqrt{10}/324$ | [ZW048](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW048) |
| 49 | [3.21](sun_early_franel_zh.md) | $f_+(1176)$ | $2^{4}\cdot 3\cdot 5^{2}\cdot 17$ | $68572n-34329$ | $82450\sqrt{51}$ | [ZW049](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW049) |
| 50 | [3.22](sun_early_franel_zh.md) | $f_+(12321)$ | $2^{5}\cdot 3^{2}\cdot 5\cdot 13^{2}$ | $930886n-159493$ | $5636826\sqrt{95}/19$ | [ZW050](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW050) |
| 51 | [3.23](sun_early_franel_zh.md) | $f_-(15/16)$ | $48$ | $182n+51$ | $552/5$ | [ZW051](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW051) |
| 52 | [3.24](sun_early_franel_zh.md) | $f_-(8)$ | $480$ | $1054n+233$ | $520$ | [ZW052](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW052) |
| 53 | [3.25](sun_early_franel_zh.md) | $f_-(18)$ | $2^{7}\cdot 3^{2}\cdot 5$ | $224434n+32849$ | $93600$ | [ZW053](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW053) |
| 54 | [3.26](sun_early_franel_zh.md) | $f_-(9/8)$ | $-48$ | $170n+41$ | $78\sqrt{6}$ | [ZW054](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW054) |
| 55 | [3.27](sun_early_franel_zh.md) | $f_-(225/16)$ | $-288$ | $15470n+1063$ | $37044\sqrt{2}$ | [ZW055](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FP/ZW055) |
| 56 | [3.28](sun_early_franel_zh.md) | $\tilde g(-20)$ | $324$ | $16n+5$ | $189/25$ | [ZW056](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW056) |
| 57 | [3.29](sun_early_franel_zh.md) | $o$ | $64$ | $21n+1$ | $64$ | [ZW057](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/OC/ZW057) |
| 58 | [3.11′](sun_early_franel_zh.md) | $\tilde g(36)$ | $2^{2}\cdot 19^{2}$ | $720n+113$ | $2527\sqrt{15}/12$ | [ZW058](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW058) |
| 59 | [3.12′](sun_early_franel_zh.md) | $\tilde g(196)$ | $2\cdot 3^{4}\cdot 5^{2}$ | $17n+1$ | $15525\sqrt{7}/686$ | [ZW059](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW059) |
| 60 | [3.13′](sun_early_franel_zh.md) | $\tilde g(196)$ | $2^{2}\cdot 3^{4}\cdot 11^{2}$ | $3920n+541$ | $42471\sqrt{7}/56$ | [ZW060](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW060) |
| 61 | [3.14′](sun_early_franel_zh.md) | $\tilde g(441)$ | $2^{2}\cdot 5^{2}\cdot 11^{2}$ | $2352n+241$ | $39325\sqrt{3}/18$ | [ZW061](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW061) |
| 62 | [3.15′](sun_early_franel_zh.md) | $\tilde g(1296)$ | $2^{2}\cdot 11^{2}\cdot 59^{2}$ | $18139680n+1983409$ | $109091059\sqrt{2}/24$ | [ZW062](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW062) |
| 63 | [3.17′](sun_early_franel_zh.md) | $\tilde g(5776)$ | $2^{2}\cdot 3^{6}\cdot 107^{2}$ | $944607040n+86734691$ | $1071111195\sqrt{95}/38$ | [ZW063](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW063) |
| 64 | [3.18′](sun_early_franel_zh.md) | $\tilde g(30625)$ | $-2^{2}\cdot 3^{4}\cdot 19\cdot 29^{2}$ | $35819000n+5488597$ | $3315222\sqrt{19}$ | [ZW064](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW064) |
| 65 | [3.24′](sun_early_franel_zh.md) | $\tilde g(-64)$ | $2^{2}\cdot 31^{2}$ | $5440n+1201$ | $12493\sqrt{15}/18$ | [ZW065](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW065) |
| 66 | [3.25′](sun_early_franel_zh.md) | $\tilde g(-324)$ | $2^{2}\cdot 7^{2}\cdot 23^{2}$ | $1505520n+220333$ | $1684865\sqrt{5}/6$ | [ZW066](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GP/ZW066) |

## 猜想 4

对 $s=1/d$，用表中相应的一对 $(a,b)$ 定义

$$
\sum_{k=0}^n\frac{(a)_k(b)_k}{(k!)^2}
\frac{(1-a)_{n-k}(1-b)_{n-k}}{((n-k)!)^2},\qquad
\begin{array}{c|c}
\text{核}&(a,b)\\\hline
\mathcal U(d)&(s,s)\\
\mathcal V(d)&(1/2,s)\\
\mathcal Y(d)&(s/2,(1-s)/2)\\
\mathcal Z(d)&(s/2,(1+s)/2)
\end{array}
$$

这里的 $(a)_k$ 是上升阶乘。已把原文核中与 $n$ 有关的几何因子并入 $M$。

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 67 | [4.1](sun_early_cauchy_zh.md) | $\mathcal{U}(3)$ | $9$ | $8n+1$ | $3\sqrt{3}$ | [ZW067](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW067) |
| 68 | [4.2](sun_early_cauchy_zh.md) | $\mathcal{V}(3)$ | $4/3$ | $2n-1$ | $16\sqrt{3}/3$ | [ZW068](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW068) |
| 69 | [4.3](sun_early_cauchy_zh.md) | $\mathcal{V}(3)$ | $-4$ | $10n+3$ | $16\sqrt{3}/5$ | [ZW069](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW069) |
| 70 | [4.4](sun_early_cauchy_zh.md) | $\mathcal{V}(3)$ | $5$ | $8n+1$ | $4\sqrt{3}$ | [ZW070](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW070) |
| 71 | [4.5](sun_early_cauchy_zh.md) | $\mathcal{V}(3)$ | $-27$ | $168n+29$ | $324\sqrt{3}/7$ | [ZW071](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW071) |
| 72 | [4.6](sun_early_cauchy_zh.md) | $\mathcal{V}(3)$ | $28$ | $162n+23$ | $48\sqrt{3}$ | [ZW072](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW072) |
| 73 | [4.7](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $9/8$ | $n-2$ | $6\sqrt{3}$ | [ZW073](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW073) |
| 74 | [4.8](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $-3$ | $16n+5$ | $8$ | [ZW074](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW074) |
| 75 | [4.9](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $4$ | $12n+1$ | $32/3$ | [ZW075](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW075) |
| 76 | [4.10](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $-49/32$ | $81n+32$ | $14\sqrt{7}$ | [ZW076](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW076) |
| 77 | [4.11](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $81/32$ | $n$ | $162\sqrt{7}/343$ | 校 [ZW077](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW077) |
| 78 | [4.12](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $-80$ | $324n+43$ | $128$ | [ZW078](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW078) |
| 79 | [4.13](sun_early_cauchy_zh.md) | $\mathcal{V}(4)$ | $81$ | $320n+39$ | $648/5$ | [ZW079](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW079) |
| 80 | [4.14](sun_early_cauchy_zh.md) | $\mathcal{Y}(3)$ | $2$ | $3n-1$ | $3\sqrt{6}/2$ | [ZW080](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW080) |
| 81 | [4.15](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $5/4$ | $3n-2$ | $3\sqrt{15}$ | [ZW081](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW081) |
| 82 | [4.16](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $25/9$ | $32n+1$ | $50\sqrt{3}/3$ | [ZW082](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW082) |
| 83 | [4.17](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $-25/2$ | $81n+13$ | $75\sqrt{3}/4$ | [ZW083](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW083) |
| 84 | [4.18](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $17$ | $96n+11$ | $6\sqrt{51}$ | [ZW084](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW084) |
| 85 | [4.19](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $-121/4$ | $15n+2$ | $363\sqrt{15}/250$ | [ZW085](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW085) |
| 86 | [4.20](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $81$ | $160n+17$ | $162\sqrt{3}/5$ | 校 [ZW086](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW086) |
| 87 | [4.21](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $5^{2}\cdot 41$ | $6144n+527$ | $150\sqrt{123}$ | [ZW087](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW087) |
| 88 | [4.22](sun_early_cauchy_zh.md) | $\mathcal{Z}(3)$ | $53^{2}\cdot 89$ | $1500000n+87659$ | $16854\sqrt{267}$ | [ZW088](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW088) |
| 89 | [4.23](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $5$ | $16n+1$ | $4\sqrt{5}$ | [ZW089](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW089) |
| 90 | [4.24](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $25/16$ | $3n-1$ | $25\sqrt{3}/9$ | [ZW090](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW090) |
| 91 | [4.25](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $-8$ | $6n+1$ | $8\sqrt{6}/9$ | [ZW091](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW091) |
| 92 | [4.26](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $-49/32$ | $81n+23$ | $49/2$ | [ZW092](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW092) |
| 93 | [4.27](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $49$ | $192n+19$ | $196/3$ | [ZW093](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW093) |
| 94 | [4.28](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $-80$ | $162n+17$ | $16\sqrt{10}$ | [ZW094](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW094) |
| 95 | [4.29](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $325$ | $1296n+113$ | $100\sqrt{13}$ | [ZW095](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW095) |
| 96 | [4.30](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $-2^{5}\cdot 3\cdot 5^{2}$ | $4802n+361$ | $800\sqrt{2}$ | [ZW096](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW096) |
| 97 | [4.31](sun_early_cauchy_zh.md) | $\mathcal{Z}(4)$ | $-2^{3}\cdot 5^{2}\cdot 7^{2}$ | $162n+11$ | $9800\sqrt{22}/1331$ | [ZW097](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW097) |
| 98 | [4.32](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $-121/4$ | $125n+13$ | $121\sqrt{3}/6$ | [ZW098](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW098) |
| 99 | [4.33](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $189/64$ | $125n-8$ | $27\sqrt{7}$ | [ZW099](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW099) |
| 100 | [4.34](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $-98/27$ | $125n+24$ | $49\sqrt{2}/2$ | [ZW100](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW100) |
| 101 | [4.35](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $513$ | $512n+37$ | $27\sqrt{19}$ | [ZW101](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW101) |
| 102 | [4.36](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $539/27$ | $512n+39$ | $49\sqrt{11}$ | [ZW102](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW102) |
| 103 | [4.37](sun_early_cauchy_zh.md) | $\mathcal{Z}(6)$ | $-1323/8$ | $1331n+109$ | $1323/4$ | [ZW103](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CP/ZW103) |

## 猜想 5 和 6

这里的 $F(x)$ 包括外层的 $C_n$。第 114、115 行沿用猜想 2 的 $A(x)$。

$$
\begin{aligned}F(x)&=C_n\sum_k\frac{(n+2k)!}{(n-k)!\,(k!)^3}x^{n-k},\\
 \mathcal P(x)&=C_n\sum_k C_k^2\binom{k}{n-k}x^{n-k},\\
 C(x)&=C_n\sum_k\frac{C_k^2 C_{n-k}^2}{\binom nk}x^k\end{aligned}.
$$

第 118、119、124 行在图谱中的形式见[超 Catalan 数换核](sun_old_super_catalan_zh.md)。

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 104 | [5.1](sun_F_square_zh.md) | $F(-9)$ | $81$ | $7n+2$ | $9\sqrt{3}/5$ | [ZW104](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW104) |
| 105 | [5.2](sun_F_square_zh.md) | $F(-20)$ | $400$ | $9n+2$ | $4$ | [ZW105](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW105) |
| 106 | [5.3](sun_F_square_zh.md) | $F(36)$ | $2^{4}\cdot 3^{4}$ | $95n+13$ | $18\sqrt{15}$ | [ZW106](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW106) |
| 107 | [5.4](sun_F_square_zh.md) | $F(-64)$ | $2^{12}$ | $310n+49$ | $32\sqrt{15}$ | [ZW107](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW107) |
| 108 | [5.5](sun_F_square_zh.md) | $F(196)$ | $2^{4}\cdot 7^{4}$ | $495n+53$ | $70\sqrt{7}$ | [ZW108](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW108) |
| 109 | [5.6](sun_F_square_zh.md) | $F(-324)$ | $2^{4}\cdot 3^{8}$ | $13685n+1474$ | $1944\sqrt{5}$ | [ZW109](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW109) |
| 110 | [5.7](sun_F_square_zh.md) | $F(1296)$ | $2^{8}\cdot 3^{8}$ | $3245n+268$ | $1215\sqrt{2}/2$ | [ZW110](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW110) |
| 111 | [5.8](sun_F_square_zh.md) | $F(5776)$ | $2^{8}\cdot 19^{4}$ | $6420n+443$ | $1292\sqrt{95}/9$ | [ZW111](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW111) |
| 112 | [5.9](sun_F_square_zh.md) | $F(-324)$ | $2^{4}\cdot 3^{3}\cdot 5$ | $357n+103$ | $90$ | [ZW112](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW112) |
| 113 | [5.10](sun_F_square_zh.md) | $F(486)$ | $3^{6}\cdot 5$ | $n$ | $10/3$ | [ZW113](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW113) |
| 114 | [6.1](sun_early_apery_zh.md) | $A(-27)$ | $676$ | $114n+31$ | $338\sqrt{3}/11$ | [ZW114](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW114) |
| 115 | [6.2](sun_early_apery_zh.md) | $A(27)$ | $784$ | $930n+143$ | $980\sqrt{3}$ | [ZW115](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP/ZW115) |
| 116 | [6.3](sun_early_36_square_zh.md) | $\mathcal P(-7)$ | $64$ | $14n+3$ | $16\sqrt{7}/3$ | [ZW116](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW116) |
| 117 | [6.4](sun_early_36_square_zh.md) | $\mathcal P(14)$ | $169$ | $255n+56$ | $2028/7$ | [ZW117](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW117) |
| 118 | [6.5](sun_early_36_square_zh.md) | $\mathcal P(21)$ | $400$ | $308n+59$ | $250\sqrt{7}/3$ | [SC06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/SC06) |
| 119 | [6.6](sun_early_36_square_zh.md) | $\mathcal P(45)$ | $2^{4}\cdot 11^{2}$ | $1932n+295$ | $363\sqrt{7}$ | [SC02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/SC02) |
| 120 | [6.7](sun_early_36_square_zh.md) | $\mathcal P(-175)$ | $2^{8}\cdot 11^{2}$ | $890358n+97579$ | $116160\sqrt{7}$ | [ZW120](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW120) |
| 121 | [6.8](sun_early_36_square_zh.md) | $\mathcal P(-196)$ | $384$ | $130n+41$ | $112$ | [ZW121](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW121) |
| 122 | [6.9](sun_early_36_square_zh.md) | $\mathcal P(196)$ | $-400$ | $46n+13$ | $175\sqrt{6}/9$ | [ZW122](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW122) |
| 123 | [6.10](sun_early_36_square_zh.md) | $\mathcal P(-396)$ | $784$ | $510n+143$ | $294\sqrt{2}$ | [ZW123](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW123) |
| 124 | [6.11](sun_early_36_square_zh.md) | $\mathcal P(396)$ | $-800$ | $42n+11$ | $75/2$ | [SC11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/SC11) |
| 125 | [6.12](sun_early_36_square_zh.md) | $\mathcal P(-39204)$ | $2^{6}\cdot 5^{2}\cdot 7^{2}$ | $1848054n+309217$ | $970200$ | [ZW125](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW125) |
| 126 | [6.13](sun_early_36_square_zh.md) | $\mathcal P(39204)$ | $-2^{4}\cdot 13^{2}\cdot 29$ | $171465n+28643$ | $16731\sqrt{29}$ | [ZW126](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW126) |
| 127 | [6.14](sun_576_square_zh.md) | $C(5)$ | $576$ | $28n+5$ | $9\sqrt{2}+18$ | [ZW127](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW127) |

## I–VII 型三项式

$$
\begin{array}{c|l}
\text{型}&U_n\\\hline
\mathrm I(b,c)&C_n^2 T_n(b,c)\\
\mathrm{II}(b,c)&C_n J_n T_n(b,c)\\
\mathrm{III}(b,c)&C_n L_n T_n(b,c)\\
\mathrm{IV}(b,c)&C_n^2 T_{2n}(b,c)\\
\mathrm{V}(b,c)&C_n J_n T_{3n}(b,c)\\
\mathrm{VI}(b,c)&T_n(b,c)^3\\
\mathrm{VII}(b,c)&C_n T_n(b,c)^2
\end{array}
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 128 | [I1](sun_periods_zh.md) | $\mathrm{I}(1,16)$ | $-256$ | $30n+7$ | $24$ | [I1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1) |
| 129 | [I2](sun_periods_zh.md) | $\mathrm{I}(34,1)$ | $-2^{10}$ | $30n+7$ | $12$ | [I2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I2) |
| 130 | [I3](sun_periods_zh.md) | $\mathrm{I}(194,1)$ | $2^{12}$ | $30n-1$ | $80$ | [I3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I3) |
| 131 | [I4](sun_periods_zh.md) | $\mathrm{I}(62,1)$ | $2^{12}$ | $42n+5$ | $16\sqrt{3}$ | [I4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I4) |
| 132 | [II1](sun_periods_zh.md) | $\mathrm{II}(18,6)$ | $972$ | $15n+2$ | $45\sqrt{3}/4$ | [II1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II1) |
| 133 | [II2](sun_periods_zh.md) | $\mathrm{II}(10,1)$ | $2^{3}\cdot 5^{3}$ | $91n+12$ | $75\sqrt{3}/2$ | [II2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II2) |
| 134 | [II3](sun_periods_zh.md) | $\mathrm{II}(198,1)$ | $2^{3}\cdot 3^{6}$ | $15n-4$ | $135\sqrt{3}/2$ | [II3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II3) |
| 135 | [II4](sun_periods_zh.md) | $\mathrm{II}(970,1)$ | $2^{3}\cdot 3^{3}\cdot 5^{3}$ | $42n-41$ | $525\sqrt{3}$ | [II4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II4) |
| 136 | [II5](sun_periods_zh.md) | $\mathrm{II}(730,729)$ | $2^{3}\cdot 3^{3}\cdot 5^{3}$ | $18n+1$ | $25\sqrt{3}$ | [II5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II5) |
| 137 | [II6](sun_periods_zh.md) | $\mathrm{II}(102,1)$ | $2^{3}\cdot 3^{3}\cdot 17^{3}$ | $6930n+559$ | $1445\sqrt{6}/2$ | [II6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II6) |
| 138 | [II7](sun_periods_zh.md) | $\mathrm{II}(198,1)$ | $2^{3}\cdot 3^{6}\cdot 11^{3}$ | $222105n+15724$ | $114345\sqrt{3}/4$ | [II7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II7) |
| 139 | [II8](sun_periods_zh.md) | $\mathrm{II}(39202,1)$ | $2^{3}\cdot 3^{3}\cdot 17^{3}$ | $390n-3967$ | $56355\sqrt{3}$ | [II8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II8) |
| 140 | [II9](sun_periods_zh.md) | $\mathrm{II}(287298,1)$ | $2^{3}\cdot 3^{6}\cdot 11^{3}$ | $210n-7157$ | $114345\sqrt{3}$ | [II9](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II9) |
| 141 | [II10](sun_periods_zh.md) | $\mathrm{II}(26,729)$ | $2^{9}\cdot 3^{3}$ | $45n+7$ | $8\sqrt{15}/3+8\sqrt{3}$ | [II10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II10) |
| 142 | [II11](sun_periods_zh.md) | $\mathrm{II}(70,3645)$ | $-2^{3}\cdot 3^{3}\cdot 5^{2}$ | $9n+2$ | $\sqrt{15}/6+5\sqrt{3}/2$ | [II11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II11) |
| 143 | [II12](sun_periods_zh.md) | $\mathrm{II}(40,1458)$ | $-2^{2}\cdot 3^{3}\cdot 5^{3}$ | $63n+11$ | $25\sqrt{3}/4+25\sqrt{6}/3$ | [II12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II12) |
| 144 | [III1](sun_periods_zh.md) | $\mathrm{III}(52,1)$ | $2^{2}\cdot 3^{2}\cdot 11^{2}$ | $85n+2$ | $33\sqrt{33}$ | [III1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III1) |
| 145 | [III2](sun_periods_zh.md) | $\mathrm{III}(110,1)$ | $-2^{10}\cdot 3^{2}$ | $28n+5$ | $3\sqrt{6}$ | [III2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III2) |
| 146 | [III3](sun_periods_zh.md) | $\mathrm{III}(98,1)$ | $2^{8}\cdot 7^{2}$ | $40n+3$ | $70\sqrt{21}/9$ | [III3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III3) |
| 147 | [III4](sun_periods_zh.md) | $\mathrm{III}(257,256)$ | $2^{6}\cdot 3^{2}\cdot 11^{2}$ | $80n+9$ | $11\sqrt{66}/2$ | [III4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III4) |
| 148 | [III5](sun_periods_zh.md) | $\mathrm{III}(7,4096)$ | $-2^{6}\cdot 3^{2}\cdot 7^{2}$ | $80n+13$ | $21\sqrt{42}/8+7\sqrt{210}/4$ | [III5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III5) |
| 149 | [III6](sun_periods_zh.md) | $\mathrm{III}(322,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}$ | $760n+71$ | $126\sqrt{7}$ | [III6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III6) |
| 150 | [III7](sun_periods_zh.md) | $\mathrm{III}(1442,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}$ | $10n-1$ | $7\sqrt{210}/4$ | [III7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III7) |
| 151 | [III8](sun_periods_zh.md) | $\mathrm{III}(898,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}$ | $770n+69$ | $95\sqrt{114}/4$ | [III8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III8) |
| 152 | [III9](sun_periods_zh.md) | $\mathrm{III}(12098,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}$ | $280n-139$ | $95\sqrt{399}$ | [III9](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III9) |
| 153 | [III10](sun_periods_zh.md) | $\mathrm{III}(10402,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}\cdot 31^{2}$ | $84370n+6011$ | $3689\sqrt{434}/4$ | [III10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III10) |
| 154 | [III11](sun_periods_zh.md) | $\mathrm{III}(1684802,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}\cdot 31^{2}$ | $8840n-50087$ | $7378\sqrt{8463}$ | [III11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III11) |
| 155 | [III12](sun_periods_zh.md) | $\mathrm{III}(39202,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}\cdot 43^{2}$ | $11657240n+732103$ | $80883\sqrt{817}$ | [III12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III12) |
| 156 | [III13](sun_periods_zh.md) | $\mathrm{III}(23990402,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}\cdot 43^{2}$ | $3080n-58871$ | $17974\sqrt{2451}$ | [III13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III13) |
| 157 | [IV1](sun_periods_zh.md) | $\mathrm{IV}(7,1)$ | $-2^{8}\cdot 3^{2}$ | $26n+5$ | $48/5$ | [IV1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV1) |
| 158 | [IV2](sun_periods_zh.md) | $\mathrm{IV}(62,1)$ | $-2^{10}\cdot 3^{2}\cdot 5^{2}$ | $340n+59$ | $120$ | [IV2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV2) |
| 159 | [IV3](sun_periods_zh.md) | $\mathrm{IV}(322,1)$ | $-2^{14}\cdot 3^{4}\cdot 5^{2}$ | $13940n+1559$ | $4320$ | [IV3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV3) |
| 160 | [IV4](sun_periods_zh.md) | $\mathrm{IV}(10,1)$ | $2^{10}\cdot 3^{2}$ | $8n+1$ | $10\sqrt{2}/3$ | [IV4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV4) |
| 161 | [IV5](sun_periods_zh.md) | $\mathrm{IV}(38,1)$ | $2^{8}\cdot 3^{2}\cdot 5^{2}$ | $10n+1$ | $15\sqrt{6}/4$ | [IV5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV5) |
| 162 | [IV6](sun_periods_zh.md) | $\mathrm{IV}(198,1)$ | $2^{10}\cdot 5^{4}\cdot 7^{4}$ | $14280n+899$ | $1155\sqrt{6}$ | [IV6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV6) |
| 163 | [IV7](sun_periods_zh.md) | $\mathrm{IV}(18,1)$ | $2^{12}\cdot 5^{2}$ | $120n+13$ | $12\sqrt{15}$ | [IV7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV7) |
| 164 | [IV8](sun_periods_zh.md) | $\mathrm{IV}(30,1)$ | $2^{14}\cdot 7^{2}$ | $21n+2$ | $5\sqrt{7}/2$ | [IV8](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV8) |
| 165 | [IV9](sun_periods_zh.md) | $\mathrm{IV}(110,1)$ | $2^{12}\cdot 3^{4}$ | $56n+3$ | $30\sqrt{7}$ | [IV9](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV9) |
| 166 | [IV10](sun_periods_zh.md) | $\mathrm{IV}(322,1)$ | $2^{16}\cdot 3^{4}$ | $56n+5$ | $72\sqrt{7}/5$ | [IV10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV10) |
| 167 | [IV11](sun_periods_zh.md) | $\mathrm{IV}(198,1)$ | $2^{8}\cdot 5^{4}\cdot 7^{2}$ | $10n+1$ | $25\sqrt{14}/24$ | [IV11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV11) |
| 168 | [IV12](sun_periods_zh.md) | $\mathrm{IV}(102,1)$ | $2^{10}\cdot 5^{4}\cdot 13^{2}$ | $195n+14$ | $85\sqrt{39}/12$ | [IV12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV12) |
| 169 | [IV13](sun_periods_zh.md) | $\mathrm{IV}(1298,1)$ | $2^{8}\cdot 3^{4}\cdot 5^{4}\cdot 13^{2}$ | $3230n+263$ | $675\sqrt{26}/4$ | [IV13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV13) |
| 170 | [IV14](sun_periods_zh.md) | $\mathrm{IV}(1298,1)$ | $2^{8}\cdot 3^{6}\cdot 13^{2}$ | $520n-111$ | $1326\sqrt{3}$ | [IV14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV14) |
| 171 | [IV15](sun_periods_zh.md) | $\mathrm{IV}(4898,1)$ | $2^{8}\cdot 3^{2}\cdot 5^{4}\cdot 17^{2}$ | $280n-149$ | $330\sqrt{51}$ | [IV15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV15) |
| 172 | [IV16](sun_periods_zh.md) | $\mathrm{IV}(5778,1)$ | $2^{8}\cdot 5^{2}\cdot 19^{4}$ | $78n-1$ | $741\sqrt{10}/20$ | [IV16](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV16) |
| 173 | [IV17](sun_periods_zh.md) | $\mathrm{IV}(5778,1)$ | $2^{8}\cdot 5^{2}\cdot 17^{4}\cdot 19^{2}$ | $57720n+3967$ | $2890\sqrt{19}$ | [IV17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV17) |
| 174 | [IV18](sun_periods_zh.md) | $\mathrm{IV}(54758,1)$ | $2^{10}\cdot 3^{4}\cdot 5^{2}\cdot 13^{4}$ | $1615n-314$ | $1989\sqrt{95}/4$ | [IV18](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV18) |
| 175 | [IV19](sun_periods_zh.md) | $\mathrm{IV}(10,-2)$ | $2^{9}\cdot 3^{2}$ | $34n+5$ | $12\sqrt{6}$ | [IV19](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV19) |
| 176 | [IV20](sun_periods_zh.md) | $\mathrm{IV}(238,-14)$ | $2^{11}\cdot 3^{4}\cdot 7$ | $130n+1$ | $288\sqrt{2}$ | [IV20](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV20) |
| 177 | [IV21](sun_periods_zh.md) | $\mathrm{IV}(9918,-19)$ | $-2^{8}\cdot 19\cdot 43^{4}$ | $2380n+299$ | $860\sqrt{7}/3$ | [IV21](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV21) |
| 178 | [V1](sun_periods_zh.md) | $\mathrm{V}(62,1)$ | $-2^{12}\cdot 3^{3}\cdot 5^{3}$ | $1638n+277$ | $44\sqrt{105}$ | [V1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SV/V1) |
| 179 | [VI1](sun_vi_square_zh.md) | $\mathrm{VI}(10,121)$ | $2^{11}\cdot 3^{3}$ | $66n+17$ | $540\sqrt{2}/11$ | [VI1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI1) |
| 180 | [VI2](sun_vi_square_zh.md) | $\mathrm{VI}(22,441)$ | $-2^{12}\cdot 5^{3}$ | $126n+31$ | $880\sqrt{5}/21$ | [VI2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI2) |
| 181 | [VI3](sun_vi_square_zh.md) | $\mathrm{VI}(62,9025)$ | $-2^{15}\cdot 3^{6}$ | $3990n+1147$ | $40608\sqrt{2}/95+16848\sqrt{14}/19$ | [VI3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI3) |
| 182 | [VII1](sun_vii_ix_complete_zh.md) | $\mathrm{VII}(6,2)$ | $450$ | $221n+28$ | $2700/7$ | [VII1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII1) |
| 183 | [VII2](sun_vii2_square_zh.md) | $\mathrm{VII}(4,9)$ | $784$ | $24n+5$ | $49\sqrt{3}/9+49\sqrt{6}/9$ | [VII2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII2) |
| 184 | [VII3](sun_vii_ix_complete_zh.md) | $\mathrm{VII}(5,1)$ | $484$ | $560n+71$ | $605\sqrt{7}/3$ | [VII3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII3) |
| 185 | [VII4](sun_vii_ix_complete_zh.md) | $\mathrm{VII}(7,1)$ | $2^{2}\cdot 23^{2}$ | $3696n+445$ | $1587\sqrt{7}/2$ | [VII4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII4) |
| 186 | [VII5](sun_vii_ix_complete_zh.md) | $\mathrm{VII}(3,-3)$ | $-108$ | $56n+19$ | $9\sqrt{7}$ | [VII5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII5) |
| 187 | [VII6](sun_vii_ix_complete_zh.md) | $\mathrm{VII}(171,-171)$ | $-2^{2}\cdot 3^{4}\cdot 19\cdot 29^{2}$ | $450296n+53323$ | $113535\sqrt{7}/2$ | [VII6](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII6) |
| 188 | [VII7](sun_vii7_square_zh.md) | $\mathrm{VII}(73,576)$ | $2^{2}\cdot 7^{2}\cdot 31^{2}$ | $2800512n+435257$ | $10406669\sqrt{6}/12$ | [VII7](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII7) |
