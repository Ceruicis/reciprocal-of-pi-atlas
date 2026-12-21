# 孙智伟的 $1/\pi$ 级数对照表（3/4）高次权重、分散题源与无理参数

[返回总表](sun_public_1pi_index_zh.md) · [1–188](sun_register_a_zh.md) · [189–320](sun_register_bc_zh.md) · **321–424** · [425–466](sun_register_h_zh.md)

第 321–424 条，共 104 条。序号对应专题的 ZW 编号，末栏可打开图谱中的公式。

点击原式编号可读证明。每行给出一个等式，核这一栏写出 $U_n$ 的名称与参数，无 $h$ 栏时取 $h(n)=1$。

$$
\sum_{n=0}^{\infty} U_n\frac{h(n)P(n)}{M^n}=\frac{\Lambda}{\pi}.
$$

“校”标出按校正值列出的条目。“替”表示同核替代式。分母 $M$ 包含符号，核自身也可有指数增长。以下用 $C_n=\binom{2n}n$，$J_n=\binom{3n}n$，$L_n=\binom{4n}{2n}$，$T_n(b,c)=[X^n](X^2+bX+c)^n$。有限和的下标默认从 $0$ 到 $n$，越界的二项式系数为零。

## [2110.03651 §7](https://arxiv.org/pdf/2110.03651#page=36) 的高次权重

同一猜想内没有独立编号的式子，以小写字母按排印顺序区分。S 沿用原文。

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

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 321 | [I1S](sun_primed_S_zh.md) | $\mathrm{I}(1,16)$ | $-256$ | $n^{3}$ | $3054600n^{2}-16826114n+11236485$ | $-1952307/5$ | [I1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1S) |
| 322 | [I2S](sun_primed_S_zh.md) | $\mathrm{I}(34,1)$ | $-2^{10}$ | $n^{3}$ | $357600n^{2}-239434n+401075$ | $25983/10$ | [I2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I2S) |
| 323 | [I3S](sun_primed_S_zh.md) | $\mathrm{I}(194,1)$ | $2^{12}$ | $n^{3}$ | $28823880n^{2}-740215234n+3516311133$ | $-152854918/3$ | [I3S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I3S) |
| 324 | [I4S](sun_primed_S_zh.md) | $\mathrm{I}(62,1)$ | $2^{12}$ | $n^{3}$ | $1336776n^{2}-5896258n+4457117$ | $-188698\sqrt{3}/7$ | [I4S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I4S) |
| 325 | [I5a](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $n$ | $12n^{2}-28n-9$ | $-4\sqrt{8+6\sqrt{2}}/3-4\sqrt[4]{2}$ | [I5a](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5a) |
| 326 | [I5b](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $n^{2}$ | $162n^{2}-969n+872$ | $-1951\sqrt{8+6\sqrt{2}}/12+59\sqrt[4]{2}$ | [I5b](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5b) |
| 327 | [I5S](sun_primed_S_zh.md) | $\mathrm{I}(8,-2)$ | $256$ | $n^{3}$ | $31392n^{2}-277274n+594637$ | $-18487\sqrt[4]{2}+90563\sqrt{8+6\sqrt{2}}/12$ | [I5S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I5S) |
| 328 | [II1S](sun_primed_S_zh.md) | $\mathrm{II}(18,6)$ | $972$ | $n^{3}$ | $3401775n^{2}-37884933n+65097406$ | $158875\sqrt{3}$ | [II1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II1S) |
| 329 | [II2S](sun_primed_S_zh.md) | $\mathrm{II}(10,1)$ | $2^{3}\cdot 5^{3}$ | $n^{3}$ | $34073404820n^{2}-166944861551n+136909066683$ | $-3441159450\sqrt{3}/7$ | [II2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II2S) |
| 330 | [II3S](sun_primed_S_zh.md) | $\mathrm{II}(198,1)$ | $2^{3}\cdot 3^{6}$ | $n^{3}$ | $\begin{aligned}&138317121900n^2\\&-11341624063599n\\&+169057291391203\end{aligned}$ | $-1285805325750\sqrt{3}$ | [II3S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II3S) |
| 331 | [II10S](sun_primed_S_zh.md) | $\mathrm{II}(26,729)$ | $2^{9}\cdot 3^{3}$ | $n^{3}$ | $515565n^{2}-1452888n+614707$ | $64 (-532925\sqrt{15}-195423\sqrt{3})/98415$ | [II10S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II10S) |
| 332 | [II11S](sun_primed_S_zh.md) | $\mathrm{II}(70,3645)$ | $-2^{3}\cdot 3^{3}\cdot 5^{2}$ | $n^{3}$ | $1326294n^{2}-4598217n+2285731$ | $-156921310\sqrt{3}/2187-26805514\sqrt{15}/2187$ | [II11S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II11S) |
| 333 | [II12S](sun_primed_S_zh.md) | $\mathrm{II}(40,1458)$ | $-2^{2}\cdot 3^{3}\cdot 5^{3}$ | $n^{3}$ | $4076131815n^{2}-7828831071n+7124292568$ | $\begin{gathered}-841441040275\sqrt{6}/91854\\+15034135300\sqrt{3}/1701\end{gathered}$ | 校 [II12S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II12S) |
| 334 | [II13S](sun_primed_S_zh.md) | $\mathrm{II}(15,-5)$ | $-675$ | $n^{3}$ | $17276571n^{2}-9174528n+19362029$ | $159680563\sqrt{15}/3456$ | [II13S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II13S) |
| 335 | [II14S](sun_primed_S_zh.md) | $\mathrm{II}(18,-3)$ | $-2^{3}\cdot 3^{5}$ | $n^{3}$ | $5837598n^{2}-6981399n+6325061$ | $11336\sqrt{3}$ | [II14S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SII/II14S) |
| 336 | [III5a](sun_primed_S_zh.md) | $\mathrm{III}(7,4096)$ | $-2^{6}\cdot 3^{2}\cdot 7^{2}$ | $n$ | $133120n^{2}-28704n+2669$ | $59325\sqrt{210}/128+304101\sqrt{42}/256$ | [III5a](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III5a) |
| 337 | [III5b](sun_primed_S_zh.md) | $\mathrm{III}(7,4096)$ | $-2^{6}\cdot 3^{2}\cdot 7^{2}$ | $n^{2}$ | $2733056n^{2}-1413552n-1735253$ | $\begin{gathered}1662940503\sqrt{42}/40960\\+87601185\sqrt{210}/4096\end{gathered}$ | 校 [III5b](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III5b) |
| 338 | [III5S](sun_primed_S_zh.md) | $\mathrm{III}(7,4096)$ | $-2^{6}\cdot 3^{2}\cdot 7^{2}$ | $n^{3}$ | $17768990720n^{2}-81509977344n+73509891901$ | $\begin{gathered}-3786559805385\sqrt{210}/131072\\+34279254685557\sqrt{42}/1310720\end{gathered}$ | [III5S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIII/III5S) |
| 339 | [IV1S](sun_primed_S_zh.md) | $\mathrm{IV}(7,1)$ | $-2^{8}\cdot 3^{2}$ | $n^{3}$ | $253607171350n^{2}-231835223289n+295912225514$ | $-7110645399/5$ | [IV1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV1S) |
| 340 | [IV19S](sun_primed_S_zh.md) | $\mathrm{IV}(10,-2)$ | $2^{9}\cdot 3^{2}$ | $n^{3}$ | $220693694n^{2}-1203431385n+1673732470$ | $-20525967\sqrt{6}/4$ | [IV19S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIV/IV19S) |
| 341 | [V1a](sun_primed_S_zh.md) | $\mathrm{V}(62,1)$ | $-2^{12}\cdot 3^{3}\cdot 5^{3}$ | $n$ | $24501204n^{2}+511623432n-17450401$ | $-318713456\sqrt{105}/49$ | 校 [V1a](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SV/V1a) |
| 342 | [V1b](sun_primed_S_zh.md) | $\mathrm{V}(62,1)$ | $-2^{12}\cdot 3^{3}\cdot 5^{3}$ | $n^{2}$ | $1543522869252n^{2}+354135873240n+3269250841643$ | $-11867637235544\sqrt{105}/343$ | [V1b](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SV/V1b) |
| 343 | [V1S](sun_primed_S_zh.md) | $\mathrm{V}(62,1)$ | $-2^{12}\cdot 3^{3}\cdot 5^{3}$ | $n^{3}$ | $\begin{aligned}&41310253635000948n^2\\&-37929668348178936n\\&+56105265685716343\end{aligned}$ | $-127447736489940892\sqrt{105}/2401$ | [V1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SV/V1S) |
| 344 | [V1c](sun_primed_S_zh.md) | $\mathrm{V}(62,1)$ | $-2^{12}\cdot 3^{3}\cdot 5^{3}$ | $n^{2}+1$ | $\begin{aligned}&263893057256556n^2\\&+46715038856064n\\&+6234077522125\end{aligned}$ | $-429939571410644\sqrt{105}/343$ | 校 [V1c](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SV/V1c) |

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 345 | [VI1S](sun_primed_S_zh.md) | $\mathrm{VI}(10,121)$ | $2^{11}\cdot 3^{3}$ | $n^{3}$ | $5939142726n^{2}-50217677843n+47679239989$ | $125366398162515\sqrt{2}/644204$ | [VI1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI1S) |
| 346 | [VI2S](sun_primed_S_zh.md) | $\mathrm{VI}(22,441)$ | $-2^{12}\cdot 5^{3}$ | $n^{3}$ | $\begin{aligned}&182075646906594n^2\\&-658193121766971n\\&+498776294291290\end{aligned}$ | $-317993969514116005\sqrt{5}/64827$ | [VI2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI2S) |
| 347 | [VI3S](sun_primed_S_zh.md) | $\mathrm{VI}(62,9025)$ | $-2^{15}\cdot 3^{6}$ | $n^{3}$ | $\begin{aligned}&29814661986490996566930n^2\\&-138270524135932079678425n\\&+91756685418870140080439\end{aligned}$ | $\begin{gathered}-4804744303864752960811455\sqrt{14}/6859\\-25007139051515570023507921122\sqrt{2}/30008125\end{gathered}$ | [VI3S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVI/VI3S) |
| 348 | [VII1S](sun_primed_S_zh.md) | $\mathrm{VII}(6,2)$ | $450$ | $n^{3}$ | $\begin{aligned}&1717562453635471595698n^2\\&-20741022469043431508721n\\&+29930651775020896516895\end{aligned}$ | $-1525516918799600750400/7$ | [VII1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII1S) |
| 349 | [VII2S](sun_primed_S_zh.md) | $\mathrm{VII}(4,9)$ | $784$ | $n^{3}$ | $\begin{aligned}&761948702208n^2\\&-4717770389584n\\&+2473620838841\end{aligned}$ | $\begin{gathered}-1335421340113\sqrt{3}/729\\-15084860935445\sqrt{6}/46656\end{gathered}$ | [VII2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII2S) |
| 350 | [VII3S](sun_primed_S_zh.md) | $\mathrm{VII}(5,1)$ | $484$ | $n^{3}$ | $\begin{aligned}&25818737554793894400n^2\\&-148156855009332208624n\\&+136699546718553502681\end{aligned}$ | $-861143519145937597955\sqrt{7}/1536$ | [VII3S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII3S) |
| 351 | [VII4S](sun_primed_S_zh.md) | $\mathrm{VII}(7,1)$ | $2^{2}\cdot 23^{2}$ | $n^{3}$ | $\begin{aligned}&60405940502779625588736n^2\\&-194226790034061510982928n\\&+113445302068806184048447\end{aligned}$ | $-675829671880947233751995193\sqrt{7}/2458624$ | [VII4S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII4S) |
| 352 | [VII5S](sun_primed_S_zh.md) | $\mathrm{VII}(3,-3)$ | $-108$ | $n^{3}$ | $23575340288n^{2}-30724817208n+70092391411$ | $83673484461\sqrt{7}/512$ | [VII5S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII5S) |
| 353 | [VII6S](sun_primed_S_zh.md) | $\mathrm{VII}(171,-171)$ | $-2^{2}\cdot 3^{4}\cdot 19\cdot 29^{2}$ | $n^{3}$ | $\begin{aligned}&10084570997509032944421348793965204251648n^2\\&-19349061584246199246547660635419016030648n\\&+10272620865354618637287798800250376143247\end{aligned}$ | $3506889487729535368666818898433157048375\sqrt{7}/1024$ | [VII6S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII6S) |
| 354 | [VII7S](sun_primed_S_zh.md) | $\mathrm{VII}(73,576)$ | $2^{2}\cdot 7^{2}\cdot 31^{2}$ | $n^{3}$ | $\begin{aligned}&8486970607342072180410168982128577900986728448n^2\\&-33680299486772296440807451280403962121626343552n\\&+17329177465492357868335964242267514081171615873\end{aligned}$ | $-1941824970252133568742562638158781654482433600879227\sqrt{6}/28311552$ | [VII7S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVII/VII7S) |
| 355 | [VIII1S](sun_primed_S_zh.md) | $\mathrm{VIII}(4,1,-1)$ | $-50$ | $n^{3}$ | $4158282880n^{2}-22813966696n+40778481375$ | $-29231055627965\sqrt{15}/124416$ | [VIII1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII1S) |
| 356 | [VIII2S](sun_primed_S_zh.md) | $\mathrm{VIII}(7,10,10)$ | $2^{3}\cdot 3^{4}\cdot 5$ | $n^{3}$ | $\begin{aligned}&498872838526220266559278065n^2\\&-7594176317285717732725105481n\\&+15117694789961557184766131894\end{aligned}$ | $-2602848822349382206432377936\sqrt{5}/7$ | [VIII2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII2S) |
| 357 | [VIII3S](sun_primed_S_zh.md) | $\mathrm{VIII}(8,5,-5)$ | $-2\cdot 3^{5}\cdot 5$ | $n^{3}$ | $\begin{aligned}&1921491176698673825280n^2\\&-2877654926621770908536n\\&+2447787507626240957299\end{aligned}$ | $4114638030580119213489\sqrt{15}/7168$ | [VIII3S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII3S) |
| 358 | [VIII4S](sun_primed_S_zh.md) | $\mathrm{VIII}(14,11,-11)$ | $-2^{2}\cdot 3^{3}\cdot 5^{2}\cdot 11$ | $n^{3}$ | $\begin{aligned}&46821333085900052992621725937920n^2\\&-71580243731698230860035196766952n\\&+47098473251985583734378482612735\end{aligned}$ | $237825864689214465834201682328565\sqrt{5}/3584$ | [VIII4S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SVIII/VIII4S) |
| 359 | [IX1S](sun_primed_S_zh.md) | $\mathrm{IX}(14,1,17,16)$ | $2^{6}\cdot 7^{2}$ | $n^{3}$ | $\begin{aligned}&8566416619450156417918110n^2\\&-73211973506397665606012003n\\&+109289868688706912564582106\end{aligned}$ | $-70662375766828100018060759/24$ | [IX1S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIX/IX1S) |
| 360 | [IX2S](sun_primed_S_zh.md) | $\mathrm{IX}(2,81,14,81)$ | $2^{6}\cdot 7^{2}$ | $n^{3}$ | $\begin{aligned}&650373941133830880n^2\\&-11795256486234065124n\\&+5657835264086004473\end{aligned}$ | $\begin{gathered}-196382177074948910696/729\\-324993532337787456395\sqrt{5}/2916\end{gathered}$ | [IX2S](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SIX/IX2S) |

## 同文第 8 节

本节用 $\beta(b,c)=T_n(b,c)\sum_k\binom nk^2\binom{n+k}k$，$Z(b,c)=T_n(b,c)\sum_k\binom nk C_k C_{n-k}$。其余各核为

$$
\begin{aligned}
\mathrm{Do}&=\sum_k\binom nk^2 C_k C_{n-k},&
 Y&=\sum_k\binom nk^4, &
 Cf&=C_n\sum_k\binom nk^3 .
\end{aligned}
$$

$$
\begin{aligned}S(x)&=\sum_k\binom nk^2 T_k(1,x)T_{n-k}(1,x),\\F(x)&=C_n\sum_k\frac{(n+2k)!}{(n-k)!\,(k!)^3}x^{n-k},\\C(x)&=C_n\sum_k\frac{C_k^2 C_{n-k}^2}{\binom nk}x^k\end{aligned}.
$$

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 361 | [8.1(i)a](sun_higher_cubic_zh.md) | $\beta(52,1)$ | $900$ | $n$ | $31642625n^{2}-170395425n-234814102$ | $-498507105$ | [ZW361](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/ZW361) |
| 362 | [8.1(i)b](sun_higher_cubic_zh.md) | $\beta(52,1)$ | $900$ | $n^{2}$ | $\begin{aligned}&4936966494550n^2\\&-65077136905125n\\&+134224328497289\end{aligned}$ | $-64232846618769$ | [ZW362](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/ZW362) |
| 363 | [8.1(i)c](sun_higher_cubic_zh.md) | $\beta(52,1)$ | $900$ | $n^{3}$ | $\begin{aligned}&2822066506655501225n^2\\&-45445823379495456435n\\&+134916193886322618984\end{aligned}$ | $-1002142163415074991$ | [ZW363](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/ZW363) |
| 364 | [8.1(i)d](sun_higher_cubic_zh.md) | $\beta(52,1)$ | $900$ | $n^{2}+1$ | $\begin{aligned}&71236503338400n^2\\&-613367241395375n\\&+111921391484847\end{aligned}$ | $-2512943751517782$ | [ZW364](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/ZW364) |
| 365 | [8.1(i)e](sun_higher_cubic_zh.md) | $\beta(52,1)$ | $900$ | $n^{2}-1$ | $\begin{aligned}&40085552483775n^2\\&-295218039299125n\\&-125724302470098\end{aligned}$ | $-213755454707472$ | [ZW365](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BT/ZW365) |
| 366 | [8.2a](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $-32$ | $n^{2}$ | $9n^{2}-8n-1$ | $4/3$ | [ZW366](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW366) |
| 367 | [8.2b](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $-32$ | $n^{3}$ | $27n^{2}-12n+17$ | $2$ | [ZW367](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW367) |
| 368 | [8.2c](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $-32$ | $n^{4}$ | $51n^{2}-60n+89$ | $-2/3$ | [ZW368](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW368) |
| 369 | [8.2d](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $-32$ | $n^{5}$ | $801n^{2}-796n+1371$ | $-248/3$ | [ZW369](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW369) |
| 370 | [8.2e](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $-32$ | $n^{6}$ | $12339n^{2}-19308n+46729$ | $4886/3$ | [ZW370](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW370) |
| 371 | [8.2f](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $64$ | $n^{3}$ | $15n^{2}-51n+22$ | $-8\sqrt{3}/27$ | [ZW371](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW371) |
| 372 | [8.2g](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $64$ | $n^{4}$ | $110n^{2}-453n+229$ | $-8\sqrt{3}/45$ | [ZW372](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW372) |
| 373 | [8.2h](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $64$ | $n^{5}$ | $1145n^{2}-7119n+8368$ | $7832\sqrt{3}/135$ | [ZW373](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW373) |
| 374 | [8.2i](sun_higher_recurrence_zh.md) | $\mathrm{Do}$ | $64$ | $n^{6}$ | $376560n^{2}-3010921n+4944543$ | $3050552\sqrt{3}/405$ | [ZW374](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DOM/ZW374) |
| 375 | [8.3a](sun_higher_recurrence_zh.md) | $Y$ | $36$ | $n^{3}$ | $1048n^{2}-5526n+2651$ | $-3618\sqrt{15}/625$ | [ZW375](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW375) |
| 376 | [8.3b](sun_higher_recurrence_zh.md) | $Y$ | $-64$ | $n^{3}$ | $304n^{2}-576n+521$ | $-25696\sqrt{15}/151875$ | [ZW376](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW376) |
| 377 | [8.3c](sun_higher_recurrence_zh.md) | $Y$ | $196$ | $n^{3}$ | $157260600n^{2}-373237478n+150818747$ | $-952574\sqrt{7}/5$ | [ZW377](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW377) |
| 378 | [8.3d](sun_higher_recurrence_zh.md) | $Y$ | $-324$ | $n^{3}$ | $1691296n^{2}-3241287n+1756217$ | $20434599\sqrt{5}/20000$ | [ZW378](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW378) |
| 379 | [8.3e](sun_higher_recurrence_zh.md) | $Y$ | $2^{4}\cdot 3^{4}$ | $n^{3}$ | $833112800n^{2}-1793574801n+878937679$ | $-1499005521\sqrt{2}/10240$ | [ZW379](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW379) |
| 380 | [8.3f](sun_higher_recurrence_zh.md) | $Y$ | $2^{4}\cdot 19^{2}$ | $n^{3}$ | $\begin{aligned}&47808294003072n^2\\&-102482715691400n\\&+52422407372915\end{aligned}$ | $-122626206796\sqrt{95}/625$ | [ZW380](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FR4/ZW380) |
| 381 | [8.4(i)a](sun_higher_recurrence_zh.md) | $Cf$ | $96$ | $n^{3}$ | $6700n^{2}-25077n+6239$ | $-5787\sqrt{2}/40$ | [ZW381](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CY6/ZW381) |
| 382 | [8.4(i)b](sun_higher_recurrence_zh.md) | $Cf$ | $-400$ | $n^{3}$ | $100563606n^{2}-179847747n+97593215$ | $642350/3$ | [ZW382](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/CY6/ZW382) |

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 383 | [8.4(ii)a](sun_higher_cubic_zh.md) | $Z(1,1)$ | $32$ | $1$ | $21n^{3}-109n^{2}-26n$ | $16/3+2072\sqrt{5}/375$ | [ZW383](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZW383) |
| 384 | [8.4(ii)b](sun_higher_cubic_zh.md) | $Z(1,1)$ | $32$ | $1$ | $1170n^{4}-14621n^{3}+19673n^{2}$ | $-2118952\sqrt{5}/375-36080/3$ | [ZW384](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZW384) |
| 385 | [8.4(ii)c](sun_higher_cubic_zh.md) | $Z(1,1)$ | $32$ | $1$ | $885285n^{5}-14121391n^{4}+29366404n^{3}$ | $25956152\sqrt{5}/125+6866064/5$ | [ZW385](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/ZT/ZW385) |
| 386 | [8.4(iii)](sun_higher_cubic_zh.md) | $S(25)$ | $-100$ | $n^{3}$ | $148778208n^{2}-813461721n+717359335$ | $-19433301932825/995328$ | [ZW386](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SN/ZW386) |
| 387 | [8.5a](sun_F_square_zh.md) | $F(-324)$ | $2^{4}\cdot 3^{3}\cdot 5$ | $n$ | $3750642n^{2}-27417879n-200413$ | $6028830$ | 校 [ZW387](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW387) |
| 388 | [8.5b](sun_F_square_zh.md) | $F(-324)$ | $2^{4}\cdot 3^{3}\cdot 5$ | $n^{2}$ | $7297838982n^{2}+44777877957n-249182264449$ | $56371645440$ | [ZW388](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW388) |
| 389 | [8.5c](sun_F_square_zh.md) | $F(-324)$ | $2^{4}\cdot 3^{3}\cdot 5$ | $n^{3}$ | $\begin{aligned}&1296246139663698n^2\\&-604571242044753n\\&+1636493480946725\end{aligned}$ | $-56023236343530/7$ | [ZW389](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW389) |
| 390 | [8.5d](sun_F_square_zh.md) | $F(-27/8)$ | $135/2$ | $n$ | $1440n^{2}-10980n-559$ | $12765\sqrt{6}/8+2214\sqrt{15}$ | [ZW390](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW390) |
| 391 | [8.5e](sun_F_square_zh.md) | $F(-27/8)$ | $135/2$ | $n^{2}$ | $6192n^{2}-99894n+37303$ | $-8046\sqrt{15}-506805\sqrt{6}/64$ | [ZW391](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW391) |
| 392 | [8.5f](sun_F_square_zh.md) | $F(-27/8)$ | $135/2$ | $n^{3}$ | $93108288n^{2}-1995628400n+241469595$ | $-1211430405\sqrt{6}/128+83490642\sqrt{15}$ | [ZW392](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/FS/ZW392) |
| 393 | [8.6a](sun_576_square_zh.md) | $C(5)$ | $576$ | $n$ | $68992n^{2}-129336n-9691$ | $28242+42579\sqrt{2}/2$ | [ZW393](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW393) |
| 394 | [8.6b](sun_576_square_zh.md) | $C(5)$ | $576$ | $n^{2}$ | $60781952n^{2}-396958056n+220310929$ | $-74686698-193670109\sqrt{2}/4$ | [ZW394](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW394) |
| 395 | [8.6c](sun_576_square_zh.md) | $C(5)$ | $576$ | $n^{2}+1$ | $25180969856n^{2}-118523107336n-20012768875$ | $-84185864712-167633955909\sqrt{2}/4$ | [ZW395](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW395) |
| 396 | [8.6d](sun_576_square_zh.md) | $C(5)$ | $576$ | $n^{3}$ | $197398592384n^{2}-1384797901272n+855551417353$ | $-34265466450/7+1065581659773\sqrt{2}/56$ | [ZW396](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW396) |
| 397 | [8.6e](sun_576_square_zh.md) | $C(5)$ | $576$ | $n^{4}$ | $\begin{aligned}&5366018489638016n^2\\&-50377737067775448n\\&+54028245883253707\end{aligned}$ | $\begin{gathered}3099204774828846/7\\+127562596302121587\sqrt{2}/112\end{gathered}$ | [ZW397](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SC/ZW397) |

## 讲稿、三重二项式与两个公开问题

第 398 行见[讲稿第 35 页](http://maths.nju.edu.cn/~zwsun/ConjSeriesPi.pdf#page=35)，399–401 见 [2307.03086v6](https://arxiv.org/pdf/2307.03086v6) 和[后稿](https://arxiv.org/pdf/2307.03086)。402、403 见 [MO 495096](https://mathoverflow.net/q/495096)，404、405 见 [MO 492147](https://mathoverflow.net/q/492147) 和 [2505.02767](https://arxiv.org/pdf/2505.02767)。以下用 $B_n=\binom{6n}{3n}$。

$$
\begin{aligned}
 D(x)&=C_n\sum_k C_k^2 C_{n-k}x^{n-k},&
 G_4&=J_n^2\binom{4n}n,\\
 G_{11}&=J_n B_n^2,&
 G_{12}&=\frac{C_n^5}{J_n B_n},\\
 A_3&=\sum_k\binom nk^2\binom{n+k}k^2,&
 \mathrm{Db}(x)&=\sum_{i,j}\binom ni^2\binom nj^2\binom{i+j}i x^{-i-j}.
\end{aligned}
$$

| 序号 | 原式及证明 | 核 | $M$ | $h(n)$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|---|
| 398 | [讲稿 35](sun_75_over_4_square_zh.md) | $D(9/4)$ | $100$ | $1$ | $12n+1$ | $75/4$ | [ZW398](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/BC/ZW398) |
| 399 | [G4](sun_three_binomial_zh.md) | $G_4$ | $729$ | $\frac{1}{2n+1}$ | $66n^{2}+37n+4$ | $27\sqrt{3}/2$ | [DC060](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DCR/DC060) |
| 400 | [G11](sun_three_binomial_zh.md) | $G_{11}$ | $2^{15}$ | $\frac{1}{(3n+1) (3n+2)}$ | $360n^{3}+612n^{2}+230n+15$ | $32\sqrt{2}$ | [DC134](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DCT/DC134) |
| 401 | [G12](sun_three_binomial_zh.md) | $G_{12}$ | $-64$ | $\frac{1}{6n+1}$ | $28n^{2}+10n+1$ | $3$ | [ZW401](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/H56/ZW401) |
| 402 | [MO 1](sun_mo_apery_zh.md) | $A_3$ | $-199-60\sqrt{11}$ | $1$ | $12\sqrt{11}n-13+6\sqrt{11}$ | $3\sqrt{11}+10$ | [ZW402](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP3/ZW402) |
| 403 | [MO 2](sun_mo_apery_zh.md) | $A_3$ | $-1351-780\sqrt{3}$ | $1$ | $76\sqrt{3}n-49+38\sqrt{3}$ | $15\sqrt{3}+26$ | [ZW403](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/AP3/ZW403) |
| 404 | [1.14](sun_double_binomial_zh.md) | $\mathrm{Db}(11)$ | $9$ | $1$ | $7n+1$ | $1815\sqrt{39}/1352$ | [ZW404](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DBL/ZW404) |
| 405 | [1.15](sun_double_binomial_zh.md) | $\mathrm{Db}(18)$ | $16$ | $1$ | $1365n+181$ | $1377\sqrt{2}/2$ | [ZW405](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/DBL/ZW405) |

## [2506.01870 §5](https://arxiv.org/pdf/2506.01870#page=15) 的无理参数

$$
U_3=C_n^2 J_n,\qquad U_4=C_n^2L_n,\qquad U_6=C_n J_n B_n.
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 406 | [5.1](sun_irrational_zh.md) | $U_3$ | $1001754+408969\sqrt{6}$ | $(-99\sqrt{6}+459)n-38\sqrt{6}+108$ | $375/8$ | [ZW406](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW406) |
| 407 | [5.2](sun_irrational_zh.md) | $U_3$ | $8 (-7\sqrt{6}+13)^{2}$ | $(-54\sqrt{6}+364)n-3\sqrt{6}+48$ | $250\sqrt{2}$ | [ZW407](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW407) |
| 408 | [5.3](sun_irrational_zh.md) | $U_3$ | $108 (-5\sqrt{10}+14)^{2}$ | $(-60+210\sqrt{10})n+16+25\sqrt{10}$ | $162\sqrt{6}$ | [ZW408](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW408) |
| 409 | [5.4](sun_irrational_zh.md) | $U_3$ | $(-63\sqrt{3}+114)^{3}$ | $(-5670+5655\sqrt{3})n-108+488\sqrt{3}$ | $11979$ | [ZW409](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW409) |
| 410 | [5.5](sun_irrational_zh.md) | $U_3$ | $108 (-325\sqrt{34}+1876)^{2}$ | $(-210\sqrt{34}+1776840)n+7157\sqrt{34}+125792$ | $215622\sqrt{6}$ | [ZW410](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW410) |
| 411 | [5.6](sun_irrational_zh.md) | $U_3$ | $-15 (333060+20460\sqrt{265})^{2}$ | $(-72345+62403\sqrt{265})n-82795+7049\sqrt{265}$ | $25920\sqrt{15}$ | [ZW411](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K3/ZW411) |
| 412 | [5.7](sun_irrational_zh.md) | $U_4$ | $-15300\sqrt{3}+26856$ | $(-85+160\sqrt{3})n-2+18\sqrt{3}$ | $121\sqrt{3}$ | [ZW412](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW412) |
| 413 | [5.8](sun_irrational_zh.md) | $U_4$ | $-101574\sqrt{2}+143208$ | $(57+352\sqrt{2})n+30+46\sqrt{2}$ | $441/2$ | [ZW413](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW413) |
| 414 | [5.9](sun_irrational_zh.md) | $U_4$ | $(-1071\sqrt{7}+2925)^{2}/2$ | $(-455\sqrt{7}+76160)n+784\sqrt{7}+6728$ | $29241$ | [ZW414](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW414) |
| 415 | [5.10](sun_irrational_zh.md) | $U_4$ | $(1920\sqrt{2}+2736)^{2}$ | $(120\sqrt{2}+760)n-12\sqrt{2}+71$ | $98\sqrt{3}$ | [ZW415](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW415) |
| 416 | [5.11](sun_irrational_zh.md) | $U_4$ | $-(10880\sqrt{3}+18848)^{2}$ | $(-2480\sqrt{3}+6460)n-708\sqrt{3}+1329$ | $968/3$ | [ZW416](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW416) |
| 417 | [5.12](sun_irrational_zh.md) | $U_4$ | $-3072 (-13\sqrt{33}+75)^{2}$ | $(220+260\sqrt{33})n+119+33\sqrt{33}$ | $384\sqrt{3}$ | [ZW417](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW417) |
| 418 | [5.13](sun_irrational_zh.md) | $U_4$ | $-9995065344+1323878400\sqrt{57}$ | $(260\sqrt{57}+83980)n+513\sqrt{57}+7331$ | $18816\sqrt{3}$ | [ZW418](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K4/ZW418) |
| 419 | [5.14](sun_irrational_zh.md) | $U_6$ | $-327201914880+146329141248\sqrt{5}$ | $92158\sqrt{5}n+8000+6965\sqrt{5}$ | $32\sqrt{-4961790\sqrt{5}+113315700}/5$ | [ZW419](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K6/ZW419) |
| 420 | [5.15](sun_irrational_zh.md) | $U_6$ | $-956448000\sqrt{13}+3448440000$ | $20124n+125\sqrt{13}+1339$ | $10\sqrt{-7995\sqrt{13}+2774850}/3$ | [CY3-05](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K6/CY3-05) |
| 421 | [5.16](sun_irrational_zh.md) | $U_6$ | $-16554983445\sqrt{5}/2+37018076625/2$ | $13629n+220\sqrt{5}+1052$ | $3\sqrt{1985568\sqrt{5}+16823175}/2$ | [ZW421](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/K6/ZW421) |

## [2603.29973](https://arxiv.org/pdf/2603.29973#page=4) 的 X 型

$$
\mathrm{X}(b,c,u,v)=C_nT_n(b,c)T_{2n}(u,v).
$$

| 序号 | 原式及证明 | 核 | $M$ | $P(n)$ | $\Lambda$ | 图谱 |
|---:|---|---|---:|---|---|---|
| 422 | [X1](sun_x_square_zh.md) | $\mathrm{X}(1,-12,8,-3)$ | $2^{4}\cdot 19^{2}$ | $24n+5$ | $\sqrt{4560+2774\sqrt{3}}/6$ | [X1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SX/X1) |
| 423 | [X2](sun_x_square_zh.md) | $\mathrm{X}(8,-9,7,-9)$ | $-5^{2}\cdot 17^{2}$ | $585n+136$ | $85\sqrt{255}/6$ | [X2](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SX/X2) |
| 424 | [X3](sun_x_square_zh.md) | $\mathrm{X}(19,-20,9,-5)$ | $-2^{2}\cdot 101^{2}$ | $16n+3$ | $43\sqrt{101}/75$ | [X3](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SX/X3) |
