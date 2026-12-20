# 一条五参数的组合数级数

$$
\boxed{\displaystyle
\sum_{n=0}^\infty
\frac{(\tfrac12)_n^3(\tfrac14,\tfrac34)_n}
     {(1)_n^3(\tfrac23,\tfrac43)_n\,9^n}
\sum_{k=0}^n\binom nk
\frac{(2n+\tfrac12)_k}{(3n+2)_k}
\frac{200n^2+48nk+94n+9}{3^k}
=\frac{32}{\pi}.}
$$

取 $a=x^2(3+x)/4$，使 $1-a=(1-x)(1+x/2)^2$。记 $c_n=(1/2)_n/n!$，$b_n(t)=c_nt^n\sqrt{1-t}$。因 $\sum b_n(t)=1$，函数
$$
F(x)=\sum_{m\ge n\ge0}b_m(1-x)b_n(a)
$$
满足 $F(0+)=1,\ F(1-)=0$，分别由 $F\ge b_0(a)$ 和 $F\le b_0(a)+1-b_0(1-x)$ 得到。

在 $0<x<1$ 上利用 $t(1-t)b_n'=nb_n-(n+1)b_{n+1}$，沿两个指标求和只留下对角项。令 $p=(1-x)a$，$w_n=p^n/\sqrt{x(1-x)}$，则
$$
-F'(x)=\sum_{n\ge0}c_n^2w_n
\left[n(1+x/2)+\tfrac32(n+\tfrac12)x^2\right].
$$
括号乘 $w_n$ 等于
$$
\frac{52n+9-(28n+9)x}{16}w_n
-\frac38\frac d{dx}\big[x(1-x)(3+x)w_n\big].
$$
原式各项非负，可逐项积分，全导数在两端的贡献为零。展开 $(3+x)^n$，用
$$
\int_0^1 x^{2n+k-1/2}(1-x)^{n-1/2}
[52n+9-(28n+9)x]\,dx
=\frac{\pi(\tfrac12)_{2n+k}(\tfrac12)_n}{2(3n+k+1)!}
(200n^2+48nk+94n+9)
$$
即得所求。整项收敛比为 $\max_{[0,1]}p=(207-33\sqrt{33})/128$。
