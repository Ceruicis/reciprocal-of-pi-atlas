# Ramanujan 的 $1103$ 级数的二角配对证明

记 $(a)_n$ 为升阶乘。要证

$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}
\frac{26390n+1103}{(3^{8}\cdot 11^{4})^n}
=\frac{9801\sqrt2}{4\pi}.}
$$

令 $G=(1+x)y-x+1$，$X=x-x^{-1}$，$Y=y-y^{-1}$，$Z=X+Y$，并取

$$
A=x^3-x^{-3}=X^3+3X,\qquad C=y^3-y^{-3}=Y^3+3Y .
$$

在 $G=0$ 上，$y=(x-1)/(x+1)$ 给出 $XY=-4$，从而 $AC=-196-12Z^2$、$A+C=Z^3+15Z$。于是

$$
\begin{aligned}
S&=(x^6+x^{-6})(y^6+y^{-6})
=(AC-2)^2+2(A+C)^2\\
&=198^2+2Z^2(Z^2+51)^2 .
\end{aligned}
$$

取 $D=198^2=4\cdot99^2$、$F=A+C+36Z$、$B=D-S$、$Q=i\sqrt2 F$。在 $G=0$ 上有 $F=Z(Z^2+51)$，故 $B=Q^2$。

在双圆 $x=e^{i\theta},\,y=e^{i\varphi}$ 上，记 $\operatorname{CT}$ 为归一化角平均。此时 $S=4\cos(6\theta)\cos(6\varphi)$，故 $B>0$，取 $W=\sqrt B>0$。设

$$
T=(1+x)\partial_x+(1-y)\partial_y,\qquad
J=\frac{xy}{G}(2B\,TF+F\,TS).
$$

$TG=0$，故在 $G=0$ 上有 $TS=4F\,TF$，$J$ 的分子随之消失。$G$ 关于 $y$ 是系数互素的一次式，清除负幂后可整除分子，故 $J$ 为 Laurent 多项式。微分得

$$
2\,d\!\left(\frac{Q}{W}\frac{dG}{G}\right)
=\frac{(2B\,dQ-Q\,dB)\wedge dG}{GW^3}
=i\sqrt2\,\frac{J}{W^3}\frac{dx}{x}\wedge\frac{dy}{y}.
\tag{1}
$$

曲线在双圆上满足 $y=i\tan(\theta/2)$，交点为 $(i,i)$ 与 $(-i,-i)$。设 $\Delta=\det\frac{\partial(\Re G,\Im G)}{\partial(\theta,\varphi)}$。代入 $F=\pm140i$、$W=140\sqrt2$ 及 $G_\theta=ix(y-1)$、$G_\varphi=iy(1+x)$，两点的 $(Q/W,\Delta)$ 依次为 $(-1,-2)$、$(1,2)$。

挖去两交点的小圆盘，对式（1）用 Stokes 公式。由横截性，顺时针内边界上的 $\oint dG/G=-2\pi i\,\operatorname{sgn}\Delta$，故两边界的贡献各趋于 $-4\pi i$。因此 $(2\pi i)^2 i\sqrt2\,\operatorname{CT}(J/W^3)=-8\pi i$，即

$$
\operatorname{CT}\frac{J}{(1-S/D)^{3/2}}
=\frac{2D^{3/2}}{\sqrt2\,\pi}.
\tag{2}
$$

写 $\mathcal D=xyT$，则

$$
GJ=2(D-S)\mathcal DF+F\mathcal DS,\qquad
\mathcal D(x^r y^s)=r x^r y^{s+1}+s x^{r+1}y^s+(r-s)x^{r+1}y^{s+1}.
$$

$GJ$ 的各变量指数在 $[-9,10]$ 内，$G$ 在各变量中的最低、最高次数为 $0,1$，故 Laurent 多项式 $J$ 的指数在 $[-9,9]$ 内。$S^m$ 的指数属于格子 $\Lambda=\{(6k,6\ell):k\equiv\ell\pmod2\}$，所以 $\operatorname{CT}(JS^m)$ 只用到 $(0,0)$ 和 $(\pm6,\pm6)$ 处的系数。

旋转 $\rho(x,y)=(y,-1/x)$ 保持 $F,S$ 与 $dx/x\wedge dy/y$，且 $G\circ\rho=-G/x$。将式（1）拉回再相减，得

$$
J\circ\rho-J=2B\,y\partial_y F+F\,y\partial_y S .
$$

右端的指数都在 $\Lambda$ 外，因为 $F$ 只含单变量的 $\pm1,\pm3$ 次幂。故四个角点系数相等，只需求 $j_0=[x^0y^0]J$ 和 $j_1=[x^{-6}y^{-6}]J$。

由 $G=(1-x)(1+y)+2xy$ 在原点作几何展开，得

$$
[x^uy^v]\frac1G=(-1)^v d_{u,v},\qquad
d_{u,v}=\sum_{k=0}^{\min(u,v)}2^k\binom uk\binom vk\quad(u,v\ge0).
$$

由于 $1/G$ 只含非负幂，$GJ$ 中可贡献于 $j_0,j_1$ 的项只来自 $S$ 的 $x^{-6}y^{-6}$ 项。其余各项至少有一个正指数。提出 $x^{-6}y^{-6}$ 后，得到

$$
R=-6(x+y)F-2\mathcal DF,\qquad
j_0=[x^6y^6]\frac RG,\qquad j_1=[x^0y^0]\frac RG .
$$

$j_1$ 来自 $-6(x+y)F$ 中负幂的同变量乘积，等于 $12(36+1)=444$。对 $j_0$，令 $\gamma_r$ 为把 $F$ 换成 $x^r+y^r$ 后的 $[x^6y^6](R/G)$，则

$$
\begin{aligned}
\gamma_r&=-12d_{5-r,6}+(12+4r)d_{6-r,5}+4r\,d_{5-r,5},\\
j_0&=36(\gamma_1-\gamma_{-1})+\gamma_3-\gamma_{-3}=3494304.
\end{aligned}
$$

因此取 $\operatorname{CT}(JS^m)$ 时可把 $J$ 换成 $j_0+j_1S$。又因 $\operatorname{CT} S^{2n}=\binom{2n}{n}^2$、$\operatorname{CT} S^{2n+1}=0$，对 $|z|<1/4$ 逐项展开得

$$
\begin{aligned}
\Phi(z)&=\operatorname{CT}(1-zS)^{-1/2}
=\sum_{n\ge0}\frac{(1/2)_{2n}}{(2n)!}\binom{2n}{n}^2 z^{2n}\\
&=\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}
(16z^2)^n .
\end{aligned}
$$

对 $\Phi$ 求导可得 $\operatorname{CT}[(j_0+j_1S)(1-zS)^{-3/2}]=j_0(1+2z\partial_z)\Phi+2j_1\Phi'$。取 $z=1/D$，此时 $16z^2=\frac{1}{3^{8}\cdot 11^{4}}$，而第 $n$ 项的权重为 $j_0(4n+1)+4Dj_1n$。最后用

$$
\frac{j_0(4n+1)+4Dj_1n}{3168}=1103+26390n,\qquad
\frac{2D^{3/2}}{3168\sqrt2}=\frac{9801\sqrt2}{4}
$$

将式（2）除以 $3168$，即得所求。

在同一条曲线 $G=0$ 上，选取不同的四项 Laurent 多项式 $S=U+V+\epsilon/U+\epsilon/V$，使 $S=D+hF^2$，即可用上述二角配对复现下列六式。这里 $\epsilon=\pm1$，$q=16\epsilon/D^2$。

$$
\begin{aligned}
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\frac{26390n+1103}{(3^{8}\cdot 11^{4})^n}
  &=\frac{9801\sqrt2}{4\pi},\\
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\frac{40n+3}{7^{4n}}
  &=\frac{49\sqrt3}{9\pi},\\
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\left(-\frac1{18^2}\right)^n(260n+23)
  &=\frac{72}{\pi},\\
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\frac{10n+1}{81^n}
  &=\frac{9\sqrt2}{4\pi},\\
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\left(-\frac{256}{3^4\cdot 7^2}\right)^n(65n+8)
  &=\frac{9\sqrt7}{\pi},\\
\sum_{n\ge0}\frac{(1/4,1/2,3/4)_n}{(1)_n^3}\frac{8n+1}{9^n}
  &=\frac{2\sqrt3}{\pi}.
\end{aligned}
$$

[各式的配平方与常数项数据](quarter_turn_two_angle_pi_zh.md)
