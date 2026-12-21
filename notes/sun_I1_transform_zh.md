# 从 I1 得到一条二项变换式

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

以 [1102.5649v47，Example 5.1](https://arxiv.org/pdf/1102.5649v47) 为例。设 $a_n=\binom{2n}nT_n(1,16)$，$a_n^*=\sum_{k=0}^n(-1)^k\binom nk a_k$。则
$$
\sum_{n\ge0}(48n+11)\binom{2n}n\frac{a_n^*}{260^n}
=\frac{39\sqrt{65}}{8\pi}.
$$
这条可由[第 128 条 I1](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun/SI/I1) 直接推出。令 $A(x)=\sum_{n\ge0}\binom{2n}na_nx^n$，以 $a_n^*$ 代 $a_n$ 得 $B(x)$。换序后用二项式定理得
$$
B(x)=\frac1{\sqrt{1-4x}}A\!\left(\frac{-x}{1-4x}\right).
$$
因 $|a_n|\le36^n$，在 $x=1/260$ 附近绝对收敛。取 $\theta_x=x\,d/dx$，于是
$$
\left[(48\theta_x+11)B(x)\right]_{x=1/260}
=\frac{\sqrt{65}}8\frac{13}8
\left[(30\theta_y+7)A(y)\right]_{y=-1/256}
=\frac{\sqrt{65}}8\frac{13}8\frac{24}{\pi}.
$$
