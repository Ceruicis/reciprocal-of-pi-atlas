# 孙智伟的 $1/\pi$ 级数对照表（2/4）带撇式、组合数与混合三项式

[返回总表](sun_public_1pi_index_zh.md) · [1–188](sun_register_a_zh.md) · **189–320** · [321–424](sun_register_de_zh.md) · [425–466](sun_register_h_zh.md)

第 189–320 条，共 132 条。序号对应专题的 ZW 编号，末栏可打开图谱中的公式。

点击原式编号可读证明。每行给出一个等式，核这一栏写出 $U_n$ 的名称与参数，无 $h$ 栏时取 $h(n)=1$。

$$
\sum_{n=0}^{\infty} U_n\frac{h(n)P(n)}{M^n}=\frac{\Lambda}{\pi}.
$$

“校”标出按校正值列出的条目。“替”表示同核替代式。分母 $M$ 包含符号，核自身也可有指数增长。以下用 $C_n=\binom{2n}n$，$J_n=\binom{3n}n$，$L_n=\binom{4n}{2n}$，$T_n(b,c)=[X^n](X^2+bX+c)^n$。有限和的下标默认从 $0$ 到 $n$，越界的二项式系数为零。

## [1911.05456](https://arxiv.org/pdf/1911.05456) 中的带撇式和新增三项式

$$
\begin{array}{c|l}
\text{型}&U_n\\\hline
\mathrm I(b,c)&C_n^2 T_n(b,c)\\
\mathrm{II}(b,c)&C_n J_n T_n(b,c)\\
\mathrm{III}(b,c)&C_n L_n T_n(b,c)\\
\mathrm{IV}(b,c)&C_n^2 T_{2n}(b,c)\\
\mathrm{V}(b,c)&C_n J_n T_{3n}(b,c)\\
\mathrm{VI}(b,c)&T_n(b,c)^3\\
\mathrm{VII}(b,c)&C_n T_n(b,c)^2\\
\mathrm{VIII}(t,b,c)&T_n(t,1)T_n(b,c)^2\\
\mathrm{IX}(b,c,u,v)&C_n T_n(b,c) T_n(u,v)
\end{array}
$$

编号上的撇号沿用原文。最后一型用于本卷第 313、314 行。

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 189 | [I1′](sun_primed_S_zh.md) | $\mathrm{I}(1,16)$ | $-256$ | $\frac{n}{n+1}$ | $50n+1$ | $8/3$ | [I1p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1p) |
| 190 | [I1″](sun_primed_S_zh.md) | $\mathrm{I}(1,16)$ | $-256$ | $\frac{1}{(2n-1)^{2}}$ | $100n^{2}-4n-7$ | $-24$ | [I1pp](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1pp) |
| 191 | [I2′](sun_primed_S_zh.md) | $\mathrm{I}(34,1)$ | $-2^{10}$ | $\frac{n}{n+1}$ | $30n+23$ | $-20/3$ | [I2p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I2p) |
| 192 | [I2″](sun_primed_S_zh.md) | $\mathrm{I}(34,1)$ | $-2^{10}$ | $\frac{1}{(2n-1)^{2}}$ | $36n^{2}-12n+1$ | $-6$ | [I2pp](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I2pp) |
| 193 | [I3′](sun_primed_S_zh.md) | $\mathrm{I}(194,1)$ | $2^{12}$ | $\frac{n}{n+1}$ | $110n+103$ | $304$ | [I3p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I3p) |
| 194 | [I3″](sun_primed_S_zh.md) | $\mathrm{I}(194,1)$ | $2^{12}$ | $\frac{1}{(2n-1)^{2}}$ | $20n^{2}+28n-11$ | $-6$ | [I3pp](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I3pp) |
| 195 | [I4′](sun_primed_S_zh.md) | $\mathrm{I}(62,1)$ | $2^{12}$ | $\frac{n}{n+1}$ | $238n+263$ | $112\sqrt{3}/3$ | [I4p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I4p) |
| 196 | [I4″](sun_primed_S_zh.md) | $\mathrm{I}(62,1)$ | $2^{12}$ | $\frac{1}{(2n-1)^{2}}$ | $44n^{2}+4n-5$ | $-4\sqrt{3}$ | [I4pp](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I4pp) |
| 197 | [I5](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $1$ | $6n+1$ | $2\sqrt{8+6\sqrt{2}}$ | [I5](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5) |
| 198 | [I5′](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $\frac{n}{n+1}$ | $2n+3$ | $-16\sqrt[4]{2}/3+2\sqrt{8+6\sqrt{2}}$ | [I5p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5p) |
| 199 | [I5″](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $\frac{1}{(2n-1)^{2}}$ | $4n^{2}+2n-1$ | $-3\sqrt[4]{2}/4$ | [I5pp](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5pp) |
| 200 | [II1′](sun_primed_S_zh.md) | $\mathrm{II}(18,6)$ | $972$ | $\frac{n}{n+1}$ | $3n+4$ | $63\sqrt{3}/40$ | [II1p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II1p) |
| 201 | [II2′](sun_primed_S_zh.md) | $\mathrm{II}(10,1)$ | $2^{3}\cdot 5^{3}$ | $\frac{n}{n+1}$ | $91n+107$ | $275\sqrt{3}/18$ | [II2p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II2p) |
| 202 | [II3′](sun_primed_S_zh.md) | $\mathrm{II}(198,1)$ | $2^{3}\cdot 3^{6}$ | $\frac{n}{n+1}$ | $195n+83$ | $9423\sqrt{3}/10$ | [II3p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II3p) |
| 203 | [II4′](sun_primed_S_zh.md) | $\mathrm{II}(970,1)$ | $2^{3}\cdot 3^{3}\cdot 5^{3}$ | $\frac{n}{n+1}$ | $483n-419$ | $6550\sqrt{3}$ | [II4p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II4p) |
| 204 | [II5′](sun_primed_S_zh.md) | $\mathrm{II}(730,729)$ | $2^{3}\cdot 3^{3}\cdot 5^{3}$ | $\frac{n}{n+1}$ | $666n+757$ | $3475\sqrt{3}/4$ | [II5p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II5p) |
| 205 | [II6′](sun_primed_S_zh.md) | $\mathrm{II}(102,1)$ | $2^{3}\cdot 3^{3}\cdot 17^{3}$ | $\frac{n}{n+1}$ | $8427573n+8442107$ | $125137\sqrt{6}/20$ | [II6p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II6p) |
| 206 | [II7′](sun_primed_S_zh.md) | $\mathrm{II}(198,1)$ | $2^{3}\cdot 3^{6}\cdot 11^{3}$ | $\frac{n}{n+1}$ | $959982231n+960422503$ | $5335011\sqrt{3}/20$ | [II7p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II7p) |
| 207 | [II10′](sun_primed_S_zh.md) | $\mathrm{II}(26,729)$ | $2^{9}\cdot 3^{3}$ | $\frac{n}{n+1}$ | $99n+1$ | $-688\sqrt{3}+4624\sqrt{15}/15$ | [II10p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II10p) |
| 208 | [II11′](sun_primed_S_zh.md) | $\mathrm{II}(70,3645)$ | $-2^{3}\cdot 3^{3}\cdot 5^{2}$ | $\frac{n}{n+1}$ | $45n+1$ | $-157\sqrt{15}/6+115\sqrt{3}/2$ | [II11p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II11p) |
| 209 | [II12′](sun_primed_S_zh.md) | $\mathrm{II}(40,1458)$ | $-2^{2}\cdot 3^{3}\cdot 5^{3}$ | $\frac{n}{n+1}$ | $252n-1$ | $-21475\sqrt{6}/24+2525\sqrt{3}/2$ | [II12p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II12p) |
| 210 | [II13](sun_primed_S_zh.md) | $\mathrm{II}(15,-5)$ | $-675$ | $1$ | $9n+2$ | $7\sqrt{15}/8$ | [II13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II13) |
| 211 | [II13′](sun_primed_S_zh.md) | $\mathrm{II}(15,-5)$ | $-675$ | $\frac{n}{n+1}$ | $45n+31$ | $-19\sqrt{15}/8$ | [II13p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II13p) |
| 212 | [II14](sun_primed_S_zh.md) | $\mathrm{II}(18,-3)$ | $-2^{3}\cdot 3^{5}$ | $1$ | $39n+7$ | $9\sqrt{3}$ | [II14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II14) |
| 213 | [II14′](sun_primed_S_zh.md) | $\mathrm{II}(18,-3)$ | $-2^{3}\cdot 3^{5}$ | $\frac{n}{n+1}$ | $312n+263$ | $-45\sqrt{3}/2$ | [II14p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II14p) |
| 214 | [III1′](sun_primed_S_zh.md) | $\mathrm{III}(52,1)$ | $2^{2}\cdot 3^{2}\cdot 11^{2}$ | $\frac{n}{n+1}$ | $17n+18$ | $77\sqrt{33}/12$ | [III1p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III1p) |
| 215 | [III2′](sun_primed_S_zh.md) | $\mathrm{III}(110,1)$ | $-2^{10}\cdot 3^{2}$ | $\frac{n}{n+1}$ | $4n+3$ | $-\sqrt{6}/3$ | [III2p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III2p) |
| 216 | [III3′](sun_primed_S_zh.md) | $\mathrm{III}(98,1)$ | $2^{8}\cdot 7^{2}$ | $\frac{n}{n+1}$ | $8n+9$ | $154\sqrt{21}/135$ | [III3p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III3p) |
| 217 | [III4′](sun_primed_S_zh.md) | $\mathrm{III}(257,256)$ | $2^{6}\cdot 3^{2}\cdot 11^{2}$ | $\frac{n}{n+1}$ | $3568n+4027$ | $869\sqrt{66}/10$ | [III4p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III4p) |
| 218 | [III5′](sun_primed_S_zh.md) | $\mathrm{III}(7,4096)$ | $-2^{6}\cdot 3^{2}\cdot 7^{2}$ | $\frac{n}{n+1}$ | $144n+1$ | $-2723\sqrt{210}/60+2443\sqrt{42}/24$ | [III5p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III5p) |
| 219 | [III6′](sun_primed_S_zh.md) | $\mathrm{III}(322,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}$ | $\frac{n}{n+1}$ | $3496n+3709$ | $182\sqrt{7}$ | [III6p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III6p) |
| 220 | [III7′](sun_primed_S_zh.md) | $\mathrm{III}(1442,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}$ | $\frac{n}{n+1}$ | $286n+229$ | $1113\sqrt{210}/20$ | [III7p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III7p) |
| 221 | [III8′](sun_primed_S_zh.md) | $\mathrm{III}(898,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}$ | $\frac{n}{n+1}$ | $8426n+8633$ | $703\sqrt{114}/20$ | [III8p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III8p) |
| 222 | [III9′](sun_primed_S_zh.md) | $\mathrm{III}(12098,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}$ | $\frac{n}{n+1}$ | $1608n+79$ | $67849\sqrt{399}/105$ | [III9p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III9p) |
| 223 | [III10′](sun_primed_S_zh.md) | $\mathrm{III}(10402,1)$ | $2^{8}\cdot 3^{2}\cdot 7^{2}\cdot 31^{2}$ | $\frac{n}{n+1}$ | $134328722n+134635283$ | $93961\sqrt{434}/4$ | [III10p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III10p) |
| 224 | [III12′](sun_primed_S_zh.md) | $\mathrm{III}(39202,1)$ | $2^{8}\cdot 3^{2}\cdot 19^{2}\cdot 43^{2}$ | $\frac{n}{n+1}$ | $39600310408n+39624469807$ | $1334161\sqrt{817}$ | [III12p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III12p) |
| 225 | [IV1′](sun_primed_S_zh.md) | $\mathrm{IV}(7,1)$ | $-2^{8}\cdot 3^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $356n^{2}+288n+7$ | $-304/3$ | [IV1p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV1p) |
| 226 | [IV2′](sun_primed_S_zh.md) | $\mathrm{IV}(62,1)$ | $-2^{10}\cdot 3^{2}\cdot 5^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $172n^{2}+141n-1$ | $-80/3$ | [IV2p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV2p) |
| 227 | [IV3′](sun_primed_S_zh.md) | $\mathrm{IV}(322,1)$ | $-2^{14}\cdot 3^{4}\cdot 5^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $782n^{2}+771n+19$ | $-90$ | [IV3p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV3p) |
| 228 | [IV4′](sun_primed_S_zh.md) | $\mathrm{IV}(10,1)$ | $2^{10}\cdot 3^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $34n^{2}+45n+5$ | $-20\sqrt{2}/3$ | [IV4p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV4p) |
| 229 | [IV5′](sun_primed_S_zh.md) | $\mathrm{IV}(38,1)$ | $2^{8}\cdot 3^{2}\cdot 5^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $106n^{2}+193n+27$ | $-10\sqrt{6}$ | [IV5p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV5p) |
| 230 | [IV6′](sun_primed_S_zh.md) | $\mathrm{IV}(198,1)$ | $2^{10}\cdot 5^{4}\cdot 7^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $214166n^{2}+221463n+7227$ | $-9240\sqrt{6}$ | [IV6p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV6p) |
| 231 | [IV7′](sun_primed_S_zh.md) | $\mathrm{IV}(18,1)$ | $2^{12}\cdot 5^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $112n^{2}+126n+9$ | $-6\sqrt{15}$ | [IV7p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV7p) |
| 232 | [IV8′](sun_primed_S_zh.md) | $\mathrm{IV}(30,1)$ | $2^{14}\cdot 7^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $926n^{2}+995n+55$ | $-60\sqrt{7}$ | [IV8p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV8p) |
| 233 | [IV9′](sun_primed_S_zh.md) | $\mathrm{IV}(110,1)$ | $2^{12}\cdot 3^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $1136n^{2}+2962n+503$ | $-90\sqrt{7}$ | [IV9p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV9p) |
| 234 | [IV10′](sun_primed_S_zh.md) | $\mathrm{IV}(322,1)$ | $2^{16}\cdot 3^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $5488n^{2}+8414n+901$ | $-294\sqrt{7}$ | [IV10p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV10p) |
| 235 | [IV11′](sun_primed_S_zh.md) | $\mathrm{IV}(198,1)$ | $2^{8}\cdot 5^{4}\cdot 7^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $170n^{2}+193n+11$ | $-6\sqrt{14}$ | [IV11p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV11p) |
| 236 | [IV12′](sun_primed_S_zh.md) | $\mathrm{IV}(102,1)$ | $2^{10}\cdot 5^{4}\cdot 13^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $104386n^{2}+108613n+4097$ | $-2040\sqrt{39}$ | [IV12p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV12p) |
| 237 | [IV13′](sun_primed_S_zh.md) | $\mathrm{IV}(1298,1)$ | $2^{8}\cdot 3^{4}\cdot 5^{4}\cdot 13^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $7880n^{2}+8217n+259$ | $-144\sqrt{26}$ | [IV13p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV13p) |
| 238 | [IV14′](sun_primed_S_zh.md) | $\mathrm{IV}(1298,1)$ | $2^{8}\cdot 3^{6}\cdot 13^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $6152n^{2}+45391n+9989$ | $-663\sqrt{3}$ | [IV14p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV14p) |
| 239 | [IV15′](sun_primed_S_zh.md) | $\mathrm{IV}(4898,1)$ | $2^{8}\cdot 3^{2}\cdot 5^{4}\cdot 17^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $147178n^{2}+2018049n+471431$ | $-3740\sqrt{51}$ | [IV15p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV15p) |
| 240 | [IV16′](sun_primed_S_zh.md) | $\mathrm{IV}(5778,1)$ | $2^{8}\cdot 5^{2}\cdot 19^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $1979224n^{2}+5771627n+991993$ | $-73872\sqrt{10}$ | [IV16p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV16p) |
| 241 | [IV17′](sun_primed_S_zh.md) | $\mathrm{IV}(5778,1)$ | $2^{8}\cdot 5^{2}\cdot 17^{4}\cdot 19^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $233656n^{2}+239993n+5827$ | $-4080\sqrt{19}$ | [IV17p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV17p) |
| 242 | [IV18′](sun_primed_S_zh.md) | $\mathrm{IV}(54758,1)$ | $2^{10}\cdot 3^{4}\cdot 5^{2}\cdot 13^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $5890798n^{2}+32372979n+6727511$ | $-600704\sqrt{95}/9$ | [IV18p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV18p) |
| 243 | [IV19′](sun_primed_S_zh.md) | $\mathrm{IV}(10,-2)$ | $2^{9}\cdot 3^{2}$ | $\frac{1}{(n+1) (2n-1)}$ | $148n^{2}+272n+43$ | $-28\sqrt{6}$ | [IV19p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV19p) |
| 244 | [IV20′](sun_primed_S_zh.md) | $\mathrm{IV}(238,-14)$ | $2^{11}\cdot 3^{4}\cdot 7$ | $\frac{1}{(n+1) (2n-1)}$ | $3332n^{2}+17056n+3599$ | $-744\sqrt{2}$ | [IV20p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV20p) |
| 245 | [IV21′](sun_primed_S_zh.md) | $\mathrm{IV}(9918,-19)$ | $-2^{8}\cdot 19\cdot 43^{4}$ | $\frac{1}{(n+1) (2n-1)}$ | $11511872n^{2}+10794676n+72929$ | $-390354\sqrt{7}$ | [IV21p](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV21p) |

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 246 | [VIII1](sun_mixed_45_zh.md) | $\mathrm{VIII}(4,1,-1)$ | $-50$ | $40n+13$ | $55\sqrt{15}/9$ | [VIII1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII1) |
| 247 | [VIII2](sun_mixed_45_zh.md) | $\mathrm{VIII}(7,10,10)$ | $2^{3}\cdot 3^{4}\cdot 5$ | $1435n+113$ | $1452\sqrt{5}$ | [VIII2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII2) |
| 248 | [VIII3](sun_viii34_square_zh.md) | $\mathrm{VIII}(8,5,-5)$ | $-2\cdot 3^{5}\cdot 5$ | $840n+197$ | $189\sqrt{15}/2$ | [VIII3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII3) |
| 249 | [VIII4](sun_viii34_square_zh.md) | $\mathrm{VIII}(14,11,-11)$ | $-2^{2}\cdot 3^{3}\cdot 5^{2}\cdot 11$ | $39480n+7321$ | $6795\sqrt{5}$ | [VIII4](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII4) |

## 同文第 5–9 节

在这五组中，核为下列数列之一乘 $T_n(b,c)$。例如 $Z(1,1)$ 表示 $Z_nT_n(1,1)$。

$$
\begin{aligned}
Z_n&=\sum_k\binom nk C_k C_{n-k},&
 f_n&=\sum_k\binom nk^3,\\
g_n&=\sum_k\binom nk^2 C_k,&
\beta_n&=\sum_k\binom nk^2\binom{n+k}k,\\
w_n&=\sum_{3j\le n}(-1)^j 3^{n-3j}\binom n{3j}\binom{3j}j C_j .
\end{aligned}
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 250 | [5.1](sun_zagier_zh.md) | $Z(1,1)$ | $32$ | $5n+1$ | $16/3+8\sqrt{5}/3$ | 校 [ZT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT01) |
| 251 | [5.2](sun_zagier_zh.md) | $Z(1,16)$ | $-252$ | $21n+5$ | $6\sqrt{7}$ | [ZT02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT02) |
| 252 | [5.3](sun_zagier_zh.md) | $Z(1,-2)$ | $36$ | $3n+1$ | $3$ | [ZT03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT03) |
| 253 | [5.4](sun_zagier_zh.md) | $Z(14,1)$ | $192$ | $n$ | $8/3$ | [ZT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT04) |
| 254 | [5.5](sun_zagier_zh.md) | $Z(14,1)$ | $-192$ | $30n+11$ | $12$ | [ZT05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT05) |
| 255 | [5.6](sun_zagier_zh.md) | $Z(22,1)$ | $480$ | $15n+1$ | $6\sqrt{10}$ | [ZT06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT06) |
| 256 | [5.7](sun_zagier_zh.md) | $Z(26,1)$ | $-672$ | $7n+2$ | $2\sqrt{21}/3$ | [ZT07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT07) |
| 257 | [5.8](sun_zagier_zh.md) | $Z(34,1)$ | $2^{7}\cdot 3^{2}$ | $21n+2$ | $18$ | [ZT08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT08) |
| 258 | [5.9](sun_zagier_zh.md) | $Z(62,1)$ | $640$ | $30n-7$ | $160$ | [ZT09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT09) |
| 259 | [5.10](sun_zagier_zh.md) | $Z(98,1)$ | $-2^{7}\cdot 3\cdot 5^{2}$ | $195n+34$ | $80$ | [ZT10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT10) |
| 260 | [5.11](sun_zagier_zh.md) | $Z(106,1)$ | $2^{5}\cdot 3^{3}\cdot 13$ | $195n+22$ | $27\sqrt{13}$ | [ZT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT11) |
| 261 | [5.12](sun_zagier_zh.md) | $Z(142,1)$ | $-2^{5}\cdot 3^{2}\cdot 5$ | $42n+17$ | $33\sqrt{5}/5$ | [ZT12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT12) |
| 262 | [5.13](sun_zagier_zh.md) | $Z(194,1)$ | $2^{8}\cdot 7$ | $2n-1$ | $56/3$ | [ZT13](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT13) |
| 263 | [5.14](sun_zagier_zh.md) | $Z(194,1)$ | $-2^{8}\cdot 3\cdot 7^{2}$ | $1785n+254$ | $672$ | [ZT14](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT14) |
| 264 | [5.15](sun_zagier_zh.md) | $Z(202,1)$ | $2^{5}\cdot 3\cdot 5^{2}\cdot 17$ | $210n+23$ | $15\sqrt{34}$ | [ZT15](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT15) |
| 265 | [5.16](sun_zagier_zh.md) | $Z(254,1)$ | $2^{9}\cdot 3^{2}$ | $210n-1$ | $288$ | [ZT16](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT16) |
| 266 | [5.17](sun_zagier_zh.md) | $Z(502,1)$ | $2^{5}\cdot 5^{2}\cdot 7$ | $21n-5$ | $105\sqrt{2}/2$ | [ZT17](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT17) |
| 267 | [5.18](sun_zagier_zh.md) | $Z(1154,1)$ | $-2^{7}\cdot 17^{2}$ | $7410n+1849$ | $2992$ | [ZT18](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT18) |
| 268 | [5.19](sun_zagier_zh.md) | $Z(1442,1)$ | $2^{5}\cdot 5\cdot 19^{2}$ | $1326n+101$ | $2014\sqrt{5}/5$ | [ZT19](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT19) |
| 269 | [5.20](sun_zagier_zh.md) | $Z(2498,1)$ | $2^{6}\cdot 5^{2}\cdot 13$ | $78n-131$ | $2600$ | [ZT20](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT20) |
| 270 | [5.21](sun_zagier_zh.md) | $Z(5474,1)$ | $-2^{5}\cdot 3^{2}\cdot 37^{2}$ | $62985n+11363$ | $7659\sqrt{10}$ | [ZT21](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT21) |
| 271 | [5.22](sun_zagier_zh.md) | $Z(6082,1)$ | $2^{6}\cdot 3^{2}\cdot 5\cdot 13^{2}$ | $358530n+33883$ | $176280$ | [ZT22](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT22) |
| 272 | [5.23](sun_zagier_zh.md) | $Z(9602,1)$ | $2^{6}\cdot 5^{2}\cdot 7^{2}$ | $510n-1523$ | $33320$ | [ZT23](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT23) |
| 273 | [5.24](sun_zagier_zh.md) | $Z(10402,1)$ | $2^{5}\cdot 3^{2}\cdot 5^{2}\cdot 13$ | $570n-457$ | $1590\sqrt{13}$ | [ZT24](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZT24) |

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 274 | [6.1](sun_franel_zh.md) | $f(4,-2)$ | $-48$ | $3n+1$ | $4\sqrt{2}/3$ | [FT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT01) |
| 275 | [6.2](sun_franel_zh.md) | $f(8,-2)$ | $-288$ | $99n+23$ | $39\sqrt{2}$ | [FT02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT02) |
| 276 | [6.3](sun_franel_zh.md) | $f(8,1)$ | $480$ | $105n+17$ | $92\sqrt{5}/3$ | [FT03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT03) |
| 277 | [6.4](sun_franel_zh.md) | $f(47,1)$ | $441$ | $45n-2$ | $483\sqrt{5}/4$ | [FT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT04) |
| 278 | [6.5](sun_franel_zh.md) | $f(194,1)$ | $-2^{4}\cdot 3\cdot 7^{2}$ | $165n+46$ | $112\sqrt{5}/3$ | [FT05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT05) |
| 279 | [6.6](sun_franel_zh.md) | $f(482,1)$ | $2^{5}\cdot 3\cdot 11^{2}$ | $42n+5$ | $374\sqrt{2}/15$ | [FT06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT06) |
| 280 | [6.7](sun_franel_zh.md) | $f(898,1)$ | $2^{6}\cdot 5^{2}\cdot 7$ | $990n+31$ | $680\sqrt{7}$ | [FT07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT07) |
| 281 | [6.8](sun_franel_zh.md) | $f(1454,1)$ | $-2^{4}\cdot 7\cdot 11^{2}$ | $585n+172$ | $110\sqrt{7}$ | [FT08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT08) |
| 282 | [6.9](sun_franel_zh.md) | $f(2114,1)$ | $2^{6}\cdot 3\cdot 23^{2}$ | $90n+11$ | $92\sqrt{15}/7$ | [FT09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT09) |
| 283 | [6.10](sun_franel_zh.md) | $f(2302,1)$ | $-2^{9}\cdot 3^{2}\cdot 23$ | $94185n+17014$ | $8520\sqrt{23}$ | [FT10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT10) |
| 284 | [6.11](sun_franel_zh.md) | $f(4354,1)$ | $-2^{9}\cdot 11^{2}$ | $5355n+1381$ | $968\sqrt{7}$ | [FT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT11) |
| 285 | [6.12](sun_franel_zh.md) | $f(16898,1)$ | $2^{8}\cdot 11\cdot 13^{2}$ | $210n+23$ | $2912\sqrt{231}/297$ | [FT12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FT/FT12) |
| 286 | [7.1](sun_gn_zh.md) | $g(7,-8)$ | $-81$ | $8n+3$ | $9\sqrt{3}/4$ | [GT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT01) |
| 287 | [7.2](sun_gn_zh.md) | $g(31,-32)$ | $-3^{2}\cdot 11^{2}$ | $4n+1$ | $33/16$ | [GT02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT02) |
| 288 | [7.3](sun_gn_zh.md) | $g(52,1)$ | $540$ | $7n-1$ | $30\sqrt{3}$ | [GT03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT03) |
| 289 | [7.4](sun_gn_zh.md) | $g(65,64)$ | $3^{4}\cdot 7^{2}$ | $20n+3$ | $63\sqrt{3}/8$ | [GT04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT04) |
| 290 | [7.5](sun_gn_zh.md) | $g(178,1)$ | $-2^{2}\cdot 3^{2}\cdot 5\cdot 11$ | $280n+93$ | $20\sqrt{33}$ | [GT05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT05) |
| 291 | [7.6](sun_gn_zh.md) | $g(502,1)$ | $2^{3}\cdot 3^{2}\cdot 5^{2}\cdot 7$ | $176n+15$ | $25\sqrt{42}$ | [GT06](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT06) |
| 292 | [7.7](sun_gn_zh.md) | $g(970,1)$ | $2^{2}\cdot 3^{3}\cdot 11^{2}$ | $560n-23$ | $693\sqrt{3}$ | [GT07](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT07) |
| 293 | [7.8](sun_gn_zh.md) | $g(2158,1)$ | $2^{4}\cdot 3^{3}\cdot 5\cdot 7^{2}$ | $12880n+1353$ | $4410\sqrt{3}$ | [GT08](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT08) |
| 294 | [7.9](sun_gn_zh.md) | $g(2252,1)$ | $-2\cdot 3^{2}\cdot 5\cdot 7^{2}\cdot 23$ | $299n+59$ | $735\sqrt{115}/64$ | [GT09](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT09) |
| 295 | [7.10](sun_gn_zh.md) | $g(4048,1)$ | $-2\cdot 3^{2}\cdot 5^{2}\cdot 7\cdot 17$ | $385n+118$ | $2415\sqrt{17}/64$ | [GT10](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT10) |
| 296 | [7.11](sun_gn_zh.md) | $g(10582,1)$ | $2^{3}\cdot 3^{3}\cdot 23^{2}$ | $385n-114$ | $15939\sqrt{3}/16$ | [GT11](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT11) |
| 297 | [7.12](sun_gn_zh.md) | $g(17498,1)$ | $2^{2}\cdot 3^{6}\cdot 5^{2}\cdot 7$ | $16016n+1273$ | $14175\sqrt{3}/2$ | [GT12](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/GT/GT12) |

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 298 | [8.1](sun_apery_beta_zh.md) | $\beta(52,1)$ | $900$ | $145n+9$ | $285$ | [BT01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/BT01) |
| 299 | [9.1](sun_wn_zh.md) | $w(14,-1)$ | $100$ | $13n+3$ | $30\sqrt{2}$ | [WN01](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN01) |
| 300 | [9.2](sun_wn_zh.md) | $w(18,1)$ | $108$ | $14n+5$ | $27\sqrt{3}$ | [WN02](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN02) |
| 301 | [9.3](sun_wn_zh.md) | $w(44,-2)$ | $486$ | $19n+2$ | $81\sqrt{3}/4$ | [WN03](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN03) |
| 302 | [9.4](sun_wn_zh.md) | $w(52,1)$ | $-675$ | $91n+32$ | $45\sqrt{3}/2$ | [WN04](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN04) |
| 303 | [9.5](sun_wn_zh.md) | $w(110,1)$ | $756$ | $182n+37$ | $315\sqrt{3}$ | [WN05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WN/WN05) |

## [2009.04379](https://arxiv.org/pdf/2009.04379) 的补充清单

$$
\begin{aligned}W(x)&=\sum_k\binom{n+k}{2k}C_k^2 C_{n-k}x^k,\\F(x)&=C_n\sum_k\frac{(n+2k)!}{(n-k)!\,(k!)^3}x^{n-k},\\C(x)&=C_n\sum_k\frac{C_k^2 C_{n-k}^2}{\binom nk}x^k\end{aligned}.
$$

第 316 行中 $v=\sqrt[3]{145+30\sqrt6}+\sqrt[3]{145-30\sqrt6}$，取实立方根。该文 (5.1)、(5.2) 与[第一卷](sun_register_a_zh.md)第 112、113 行重复。第 320 行见[SC05 的换核](sun_old_super_catalan_zh.md)。

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 304 | [1.7](sun_W_2020_zh.md) | $W(-1/8)$ | $6$ | $4n+1$ | $\sqrt{72+42\sqrt{3}}$ | [ZW304](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW304) |
| 305 | [1.8](sun_W_2020_zh.md) | $W(-49/12)$ | $-108$ | $392n+65$ | $387\sqrt{3}$ | [ZW305](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW305) |
| 306 | [1.9](sun_W_2020_zh.md) | $W(63/16)$ | $112$ | $168n+23$ | $1652\sqrt{3}/9$ | [ZW306](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW306) |
| 307 | [1.10](sun_W_2020_zh.md) | $W(-405/64)$ | $-320$ | $1512n+257$ | $1184\sqrt{35}/5$ | [ZW307](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW307) |
| 308 | [1.11](sun_W_2020_zh.md) | $W(25/4)$ | $324$ | $56n+9$ | $1134\sqrt{35}/125$ | [ZW308](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW308) |
| 309 | [1.12](sun_W_2020_zh.md) | $W(-625/9)$ | $-2^{4}\cdot 3^{4}$ | $13000n-1811$ | $49356\sqrt{39}/5$ | [ZW309](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW309) |
| 310 | [1.13](sun_W_2020_zh.md) | $W(900/13)$ | $2^{2}\cdot 5^{2}\cdot 13$ | $9360n-1343$ | $21515\sqrt{39}/3$ | [ZW310](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW310) |
| 311 | [1.14](sun_W_2020_zh.md) | $W(-83521/361)$ | $-2^{4}\cdot 19^{2}$ | $56355n+2443$ | $4669535\sqrt{2}/68$ | [ZW311](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW311) |
| 312 | [1.15](sun_W_2020_zh.md) | $W(1156/5)$ | $2^{2}\cdot 5\cdot 17^{2}$ | $5928n+253$ | $28951\sqrt{2}/4$ | [ZW312](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/WP/ZW312) |
| 313 | [IX1](sun_vii_ix_complete_zh.md) | $\mathrm{IX}(14,1,17,16)$ | $2^{6}\cdot 7^{2}$ | $4290n+367$ | $5390$ | [IX1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIX/IX1) |
| 314 | [IX2](sun_vii_ix_complete_zh.md) | $\mathrm{IX}(2,81,14,81)$ | $2^{6}\cdot 7^{2}$ | $540n+137$ | $980/3+686\sqrt{5}/3$ | [IX2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIX/IX2) |
| 315 | [5.3](sun_F_square_zh.md) | $F(-324)$ | $-2^{6}\cdot 3^{3}$ | $6n+1$ | $24\sqrt{375+120\sqrt{10}}/25$ | [ZW315](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW315) |
| 316 | [5.4](sun_F_square_zh.md) | $F(-20)$ | $-160$ | $4n+1$ | $\sqrt{30(v+10)}/5$ | [ZW316](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW316) |
| 317 | [5.5](sun_F_square_zh.md) | $F(-2160)$ | $2^{10}\cdot 3^{3}$ | $1290n+289$ | $96\sqrt{15}$ | [ZW317](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW317) |
| 318 | [5.6](sun_F_square_zh.md) | $F(12096)$ | $2^{11}\cdot 3^{3}\cdot 5$ | $804n+49$ | $120\sqrt{15}$ | [ZW318](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW318) |
| 319 | [5.7](sun_F_square_zh.md) | $F(-27/8)$ | $135/2$ | $24n+5$ | $15\sqrt{6}/2+6\sqrt{15}$ | 校 [ZW319](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW319) |
| 320 | [5.8](sun_576_square_zh.md) | $C(-25/16)$ | $576$ | $182n+31$ | $189/2$ | [SC05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/SC05) |
