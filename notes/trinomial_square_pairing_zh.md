# 两个二角配平方与一次权重的 $1/\pi$ 级数

## 六阶循环

令
$$
A_n=\sum_{k=0}^{\lfloor n/2\rfloor}
\binom nk\binom{2k}k\binom{2n-4k}{n-2k}
\quad (1,2,10,32,154,572,\ldots).
$$
则
$$
\boxed{\displaystyle\sum_{n\ge0}\binom{2n}n A_n\frac{6n+1}{32^n}
=\frac{8\sqrt2}{\pi}.}
\tag{1}
$$
同一个核还有以下四条快速公式。式 (1) 从配平方直接证明，表中四行来自已有 Franel 公式的换元。这里的“新”限于本地结果整理，未考证文献优先权。

$$
\sum_{n\ge0}\binom{2n}n A_n\frac{a+bn}{d^n}=\frac C\pi .
$$

| $d$ | $a$ | $b$ | $C$ | $\rho$ |
|---:|---:|---:|---:|---:|
| $2^5\cdot13$ | $157$ | $990$ | $104\sqrt{26}$ | $5/104$ |
| $-2^4\cdot5\cdot11$ | $19$ | $126$ | $11\sqrt{110}/2$ | $-1/44$ |
| $-2^4\cdot11\cdot59$ | $719$ | $6630$ | $649\sqrt{3894}/18$ | $-5/2596$ |
| $2^5\cdot13\cdot37\cdot73$ | $7897919$ | $110039130$ | $280904\sqrt{70226}/3$ | $5/280904$ |

**配平方。** 取 $X=\cos u,\ Y=\cos v,\ Z=\cos(u+v)$。由 $(Z-XY)^2=(1-X^2)(1-Y^2)$ 得
$$
1+2XYZ=X^2+Y^2+Z^2=Z^2+(X+iY)(X-iY).
$$
沿 $X+iY=0$ 右端只剩 $Z^2$。记 $f=(X,Y,Z)$，$\langle\cdot\rangle$ 表示两角在 $[0,2\pi]^2$ 上的平均。球面面积公式给出
$$
\left\langle\frac{\det(f,f_u,f_v)}{|f|^3}\right\rangle
=\frac{\deg(f/|f|)}{\pi}.
\tag{2}
$$
这里 $f$ 处处非零，分子为 $XYZ-1$。北极的两个原像为 $(\pi/2,3\pi/2)$ 和 $(3\pi/2,\pi/2)$，两点的定向都为负，故映射度为 $-2$。

令 $S=8XYZ,\ Q=4-S$。于是
$$
\left\langle\frac{4+Q}{(1-Q/8)^{3/2}}\right\rangle
=\frac{32\sqrt2}{\pi}.
$$
写 $x=e^{2iu},y=e^{-2iv}$，则 $S=|1+x+y|^2-1$，故 $-4\le Q\le5$，可以逐项展开。第 $n$ 项的权重为 $4(2n+1)+16n=4(6n+1)$。

**内和。** 展开
$$
Q=2-x-x^{-1}-(1+x^{-1})y-(1+x)y^{-1}.
$$
先取 $y$ 常数项，再取 $x$ 常数项，得到
$$
\begin{aligned}
\langle Q^n\rangle
&=\sum_{2k\le n}\frac{n!}{k!^2(n-2k)!}
\operatorname{CT}_x(2-x-x^{-1})^{n-2k}(2+x+x^{-1})^k\\
&=\sum_{2k\le n}\frac{n!}{k!^2(n-2k)!}
\frac{(2n-4k)!(2k)!}{(n-2k)!\,k!\,(n-k)!}=A_n.
\end{aligned}
$$
第二步是 $\sin^{2n-4k}u\cos^{2k}u$ 的贝塔积分。这就证明了 (1)。由于 $Q$ 的正最大值为 5 且负部的绝对值至多 4，矩的相邻比趋于 5，整项收敛比为 $20/d$。

**快速公式的来源。** $S=(1+x)(1+1/y)(1+y/x)$，故 $\langle S^n\rangle=F_n=\sum_k\binom nk^3$。若
$$
\sum_{n\ge0}\binom{2n}n F_n\frac{\alpha+\beta n}{(4D)^n}=\frac L\pi,\qquad |D|>8,
$$
把平均值中的 $1-S/D$ 写成 $(1-4/D)(1-Q/(4-D))$，便得
$$
\sum_{n\ge0}\binom{2n}n A_n
\frac{\alpha+(2\beta-4\alpha)/D+\beta n}{[4(4-D)]^n}
=\frac{L(1-4/D)^{3/2}}{\pi}.
$$
表中各行依次取 [六阶循环表](cycles_3_6_zh.md) 的 $D=-100,224$、单轨道配平方 的 $D=2600$ 和 多轨道配平方 的 $D=-280900$。式 (1) 对应 $D=-4$，原 Franel 展开在此发散，以上球面论证直接处理收敛的 $Q$ 展开。

## 两个中心三项式系数

令 $T_n(a)=[z^0](a+z+z^{-1})^n=\sum_{2k\le n}\binom n{2k}\binom{2k}k a^{n-2k}$，$T_n=T_n(1)$。第二个例子为
$$
\boxed{\displaystyle
\sum_{n\ge0}\binom{2n}n\frac{2n+1}{(-60)^n}
\left[16T_n^2-(T_n+T_{n+1})^2\right]=\frac{10\sqrt{15}}\pi.}
\tag{3}
$$

更一般地，设 $a,b>-2$，$C=16-(a-2)(b-2)>(|a|+2)(|b|+2)$，
$U_n(a)=T_{n+1}(a)+(2-a)T_n(a)$。则
$$
\boxed{\displaystyle
\sum_{n\ge0}\binom{2n}n\frac{2n+1}{(-4C)^n}
\left[16T_n(a)T_n(b)-U_n(a)U_n(b)\right]
=\frac{2C^{3/2}}{\pi\sqrt{(a+2)(b+2)}}.}
\tag{4}
$$

取 $s=\cos^2u,\ t=\cos^2v,\ p=(b+2)/4,\ q=(a+2)/4$。配平方为
$$
H=(1-s)(1-t)+ps+qt
=(\sin u\sin v)^2+
(\sqrt p\cos u+i\sqrt q\cos v)(\sqrt p\cos u-i\sqrt q\cos v).
$$
取 $f=(\sqrt p\cos u,\sqrt q\cos v,\sin u\sin v)$。此时 $\det(f,f_u,f_v)=\sqrt{pq}(1-st)$，北极的两个原像均正定向。由 (2)，
$$
\left\langle\frac{1-st}{H^{3/2}}\right\rangle=\frac2{\pi\sqrt{pq}}.
$$
因 $16H=C+(4s-2+a)(4t-2+b)$ 且 $4s-2=2\cos(2u)$，展开后分别对两角取平均即为 (4)。取 $a=b=1$ 得 (3)，其收敛比为 $-3/5$。

原来的有理曲线写法也可直接读出。令 $V=2\cos u,\ W=2\cos v$。沿 $VW+4=\lambda(V+W)$，取 $\lambda^2=4-4pq/(p+q)$，则
$$
H=\frac{(pV-qW)^2}{4(p+q)}.
$$
这是由 $16(1-s)(1-t)=(VW+4)^2-4(V+W)^2$ 得到的。

若取 $a=2$，用 $T_n(2)=\binom{2n}n$ 并将含 $T_{n+1}(b)$ 的一项移位，得到只含一个三项式系数的伴随式
$$
\sum_{n\ge0}\frac{\binom{2n}n^2 T_n(b)}{(-64)^n}
\left[4(b+6)n+8+\frac{b-2}{n+1}\right]=\frac{32}{\pi\sqrt{b+2}},
\qquad -2<b<2.
$$
它保留有理权重，单独列出。

[符号恒等式与精确部分和核验](trinomial_square_pairing.py)
