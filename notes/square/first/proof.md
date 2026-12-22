# 从配平方到高阶超几何恒等式

[返回总表](../README.md)

各式都从一个二重闭路积分得到。先说明为什么右端是代数数除以 $\pi$，再说明怎样把积分展开成单一的 Pochhammer 商和多项式。

## 1. 在一条曲线上配平方

设 $D$ 是积分环面附近选定的平方根，$F$ 为有理函数。在曲线 $G=0$ 上若有
$$
D^2=-hF^2,\qquad h>0,
$$
则每个交点上 $F/D=\pm i/\sqrt h$。考虑
$$
T=\frac1{(2\pi i)^2}\iint d\left(\frac{2F}{D}\frac{dG}{G}\right).
\tag{1}
$$
下文的分子都会约去 $G$，故被积二形式在交点处正则。挖去交点附近的小圆盘，令 $\varepsilon$ 是 $G$ 沿局部正向小圆的绕数。由 Stokes 公式和内边界的取向，
$$
T=-\frac{2}{2\pi i}\sum_{G=0}\varepsilon\,\frac FD,\qquad
\pi\sqrt h\,T\in\mathbb Z .
\tag{2}
$$
若在有限覆盖上积分，取所有层的和。曲线相切时可在保持下述严格不等式的范围内扰动闭路使其横截。积分随扰动连续，(2) 的整数结论仍成立。下文以有限阶部分和及严格余项界确定整数。

**闭路的选择。** 记
$$
g(r,i)=\frac{r^r}{i^i(r-i)^{r-i}},\qquad i>0,\qquad 0^0=1.
$$
在割面 $\mathbb C\setminus[1,\infty)$ 上，给定 $\epsilon>0$，可选正向绕零一周的简单闭路，使
$$
\max\left|\frac{(1-x)^r}{x^i}\right|<|g(r,i)|+\epsilon .
\tag{3}
$$
当 $r<0$ 时取半径 $i/(i-r)$ 的圆，$r=0$ 时让半径从下趋于 1。$r\ge i$ 时，代换 $x\mapsto x/(x-1)$ 将指数变成 $i-r$。剩下 $0<r<i$，取 $z=x/(1-x)^{r/i}$ 在零点的逆支，将 $|z|=s$ 拉回，令 $s$ 从下趋于 $|g(r,i)|^{-1/i}$。割线两岸的 $|z|$ 最小值恰为这个临界半径，且无穷远处 $|z|\to\infty$。开圆盘内逆支不会逃出割面，唯一可能的临界点 $i/(i-r)$ 在割线上。故零点的逆支在圆盘内单值解析，得到所需闭路。

## 2. T 组的三个平方

令 $U=1-x$，$\sigma=\pm1$，取互素正整数 $A,B$。设
$$
H=U-u x^{-a}U^b y^B-v x^{-c}U^d y^{-A},
\qquad D=\sqrt H,\qquad G=y-1.
$$
三种配平方的数据如下。第一行只用 $\sigma=1$。

| $m$ | $(a,b,c,d)$ | $(u,v)$ | $F$ | $h$ |
|---:|---|---|---|---|
| 1 | $(2,4,1,0)$ | $((\sqrt5-1)/8,\sqrt5-2)$ | $x^{-1}+1-\sqrt5-x$ | $u$ |
| 2 | $(2,4,2,0)$ | $u=v=(2-\sigma\sqrt2)/4$ | $x^{-1}-1-\sigma x/\sqrt2$ | $2u$ |
| 3 | $(1,0,2,3)$ | $(3-2\sigma\sqrt2,1)$ | $x^{-1}-\sigma\sqrt2$ | $1$ |

三行都满足 $H(x,1)=-hF^2$，乘以 $x^2$ 后至多比较五个系数即可。记
$$
L=A+B,\quad M=aA+cB,\quad X=(b-1)A+(d-1)B,\quad
Q=\frac{L^L u^A v^B}{A^A B^B}.
$$
令 $x$ 取 (3) 的闭路，其中 $(r,i)=(X,M)$。在每个 $x$ 上取
$$
|y|^L=\frac{Av}{Bu}|x|^{a-c}|U|^{d-b}.
$$
将 $H$ 中后两项除以 $U$，其绝对值之和的 $L$ 次方恰为 $Q|U^X/x^M|$。由于
$$
q=(-1)^M Qg(X,M),\qquad |q|<1,
\tag{4}
$$
上式可以严格小于 1，故平方根按 $\sqrt U$ 乘以二项展开取支。

令 $\theta=x\partial_x$。由 (1)，$T$ 是 $J/H^{3/2}$ 的常数项，其中
$$
J=\frac{y}{y-1}(2H\theta F-F\theta H).
$$
分子在 $y=1$ 上为零。以下记 $E_+=\sum_{j=1}^B y^j$，$E_-=\sum_{j=1-A}^0y^j$。前两行写 $F=x^{-1}+p+rx$，直接相除得
$$
\begin{aligned}
J={}&-u x^{-2}U^3\big[4+2p+(2p+4r)x\big]E_+\\
&+v x^{-m}\big[(m-2)x^{-1}+mp+(m+2)rx\big]E_- .
\end{aligned}
$$
第三行令 $\delta=\sigma\sqrt2$，则
$$
J=u x^{-2}(1+\delta x)E_+ + x^{-2}U^2(u-\delta x)E_- .
$$

**指标的方向。** 对单项 $c_0 x^p U^e y^s$，从 $H^{-3/2}$ 的两个非常数项分别取 $i,j$ 次，必须有 $Bi-Aj=-s$。取唯一的 $t\in\{-1,0,\ldots,L-2\}$ 使 $At\equiv s\pmod L$，写
$$
i=(At-s)/L,\quad j=(Bt+s)/L,\quad
z=ai+cj-p,\quad g_0=(b-1)i+(d-1)j+e-1.
$$
全部贡献沿 $(An+i,Bn+j)$ 排列。$s=B$ 时 $(i,j)=(-1,0)$，在开头补一个零。其余情形直接从首个非负解开始。再取 $x$ 的常数项得到
$$
c_0 u^{An+i}v^{Bn+j}
\frac{(3/2)_{Ln+i+j}}{(An+i)!(Bn+j)!}
\frac{(1/2-Xn-g_0)_{Mn+z}}{(Mn+z)!}.
\tag{5}
$$
负指标对应的缺项一律记零。表中三种配平方都共用这个矩公式。

将 (5) 除以
$$
u^{An}v^{Bn}\frac{(1/2)_{Ln}}{(An)!(Bn)!}
\frac{(1/2-Xn)_{Mn}}{(Mn)!}
$$
后只剩有理函数。其分子分母的移位因子依次为
$$
2c_0 u^iv^j
\frac{(Ln+1/2)_{i+j+1}}{(An+1)_i(Bn+1)_j}
\frac{((M-X)n+1/2)_{z-g_0}}
{(1/2-Xn)_{-g_0}(Mn+1)_z}.
\tag{6}
$$
有理函数中的负移位按 $(x)_{-j}=1/(x-j)_j$ 解释。基准项的相邻项比给出 (4) 以及上下参数。末节说明怎样得到最终多项式，计算见 [quadratic.py](quadratic.py)。

## 3. N 组的嵌套二项式

[rational.json](rational.json) 中每项的 core 按以下顺序记录
$$
(a,c,b,d,k,\alpha,\beta,\mu,\rho,L,J,I,R,1/2),
\qquad I=-aL-bJ,\quad R=cL+dJ,\quad K=kL.
$$
其中 $I,J,L>0$，$\gcd(L,J)=1$，$\alpha,\beta\in\{0,1/2\}$。设
$$
\begin{aligned}
U&=1-x,\quad w=-\mu x^bU^d y^L,\quad V=1-w,\\
S&=\rho x^a U^c y^{-J}V^k,\qquad D^2=U^{2\alpha}V^{2\beta}(1-S).
\end{aligned}
$$
由 $S^L=\rho^L(-\mu)^J U^R V^K/(x^I w^J)$，分别在 $x,w$ 平面使用 (3) 即可使 $|S|<1$，因为
$$
q=(-1)^I\mu^J\rho^L g(R,I)g(K,J),\qquad |q|<1.
$$
将乘积闭路提升到 $y^L=-w/(\mu x^bU^d)$ 的所有层。微分 $dx/x\wedge dy/y=dx/x\wedge dw/(Lw)$ 中的 $1/L$ 正好给出了对各层取平均的系数。

取 $G=y-1$，令 $l=\max(0,-\lfloor k/2+\beta\rfloor)$。逐条分解
$$
\left.D^2 V^{2l}\right|_{y=1}=h_0 f(x)^2,\qquad h_0<0.
$$
取 $F=f/V^l$，则 (2) 中 $h=-h_0$。令 $z=l+\max(0,-k)+1$，在保持 $y$ 不变时求导，写
$$
N=\frac{2yV^z(1-S)}{y-1}
 \left(\theta F-F\frac{\theta D}{D}\right).
$$
约去 $y-1$ 后，$T$ 为 $N/(D V^z(1-S))$ 的常数项。[rational.py](rational.py) 检查平方恒等式和上述除法，分母余下的因子只能是 $x,y,U$。

对 $N$ 中的 $c_0x^p y^j U^{-g_0}$，取 $(1-S)^{-3/2}$ 的第 $m$ 项。对各层求和后要求 $Jm\equiv j\pmod L$。依次取 $w,x$ 的常数项得到
$$
v=\frac{Jm-j}{L},\quad u=-p-am-bv,\qquad
c_0\rho^m(-\mu)^v
\frac{(3/2)_m}{m!}
\frac{(\beta+z-km)_v}{v!}
\frac{(\alpha+g_0-cm-dv)_u}{u!}.
\tag{7}
$$
这里先对 $S$ 一致展开。对每个固定的 $m$，剩下的 $w,x$ 闭路可以缩到零点附近提取系数。故无须在原闭路上假设 $|w|,|x|<1$。前节的 $y,x$ 提取也有同样的理由。

置 $m=Ln+\ell$，$v=Jn+v_0$，$u=In+u_0$，取基准项
$$
b_n=\rho^{Ln}(-\mu)^{Jn}
\frac{(1/2)_{Ln}}{(Ln)!}
\frac{(\beta-Kn)_{Jn}}{(Jn)!}
\frac{(\alpha-Rn)_{In}}{(In)!}.
$$
对正的 $\alpha,\beta$，(7) 与 $b_n$ 的比为
$$
2c_0\rho^\ell(-\mu)^{v_0}
\frac{(Ln+1/2)_{\ell+1}}{(Ln+1)_\ell}
\prod_{(D_0,E,h,r,p)}
\frac{((E-D_0)n+h)_{r+p}}{(h-D_0n)_r(En+1)_p},
\tag{8}
$$
其中两组指标为 $(K,J,\beta,z-k\ell,v_0)$ 和 $(R,I,\alpha,g_0-c\ell-dv_0,u_0)$。若某个 $h=0$，表中必有 $D_0<0$ 或 $D_0>E$。前者把 $(-D_0n)_{En}$ 写成 $((E-D_0)n-1)!/(-D_0n-1)!$，与常规阶乘比相比保留常数 $-D_0/(E-D_0)$。后者使用 $(-D_0n+r)_{En+p}=(-1)^{En+p}(D_0n-r)!/((D_0-E)n-r-p)!$。所有可能遇到负阶乘或零分母的小指标都按 (7) 单独计算。

## 4. C 组的一条覆盖曲线

这一组的配平方只用到
$$
(1+3t)^2+4t^3=(1+t)^2(1+4t),\qquad
t=\frac{1-x}{x^2},\qquad 1+4t=\frac{(2-x)^2}{x^2}.
$$
取 $U=1-x,\ V=1-w$ 和互素的 $L>0,b\in\mathbb Z$，令 $R=3L+b>0$。在下述 $L$ 层覆盖上工作
$$
y^L=\frac V{-3t},\quad S_0=-\frac{4t^3}{w^2},\quad S=S_0y^{-b},\quad
D^2=UV(1-S),\quad F=\frac{U(2-x)(1+t)}{x^2 w}.
$$
在 $G=y-1=0$ 上恰有 $w=1+3t$，故 $D^2=-3F^2$。由
$$
S^L=(-4)^L(-3)^b\frac{U^R V^{-b}}{x^{2R}w^{2L}},
\qquad q=(-4)^L(-3)^b g(R,2R)g(-b,2L)
$$
和 $|q|<1$，(3) 再次给出允许的两个闭路。

当 $R=1$ 时把 (1) 中的 $F$ 换成 $y^\sigma F$，其中 $\sigma=L$。其余取 $\sigma=0$。这样不改变交点上的值。记
$$
H_1=-3t\,\frac{(1+2t-2t^2)w-6t^3}{w^2},
\qquad H_2=-\frac{6t^3(1+3t)}{w^2}.
$$
利用 $L\,dy/y=((2-x)/U)\,dx/x-(w/V)\,dw/w$，直接求导得到
$$
d\left(\frac{2y^\sigma F}{D}\frac{dy}{y-1}\right)
=\frac{N}{L D V(1-S)}\frac{dx}{x}\wedge\frac{dw}{w},
\quad
N=2y^{1+\sigma}
\left(H_1\sum_{a=0}^{L-1}y^a+H_2\frac{y^{-b}-1}{y-1}\right).
$$
分子是 $t,w,y$ 的 Laurent 多项式。对其一项 $c_0t^h w^j y^\ell$，展开 $S$ 至第 $m$ 次幂后，只有 $s=(bm-\ell)/L$ 为整数时各层的平均才非零。令 $a=3m+s+h,\ v=2m-j$。这一项给出
$$
c_0(-4)^m(-3)^s
\frac{(3/2)_m}{m!}
\frac{(3/2+s)_v}{v!}
\frac{(1/2-a)_{2a}}{(2a)!}.
\tag{9}
$$
最后一因子也等于 $(-1/4)^a(1/2)_a/a!$。基准项取 $m=Ln$、$s=bn$、$h=j=0$，将两个 $3/2$ 改成 $1/2$。后续相除和 (8) 相同，具体代数见 [cover.py](cover.py)。

## 5. 如何核验多项式和常数

每组先算基准项的相邻项比，把所有一次因子首一化并约分。上参数保留在 $(0,1)$ 内，下参数保留三个 $1$，其余 $b\in(0,1)$ 提成 $1+b$，同时把 $(n+b)/b$ 乘回权重。这里使用 $(b)_n/(1+b)_n=b/(n+b)$。各表还检查了模 1 的参数重数差没有非平凡平移对称，以避免将整组等距抽项计为高阶核。

N、C 两组的矩中，负的求和指标或取系数指标表示零。先取原同余类的最小非负代表。证书 split 中的 $[r,\ell',c]$ 表示把第 $r$ 个单项的系数拆出 $c$，改用同一同余类的代表 $\ell'$。编号从零开始，N 组按 $y$ 降幂，每个系数提出最大的 $U$ 整数次幂后按 $x$ 降幂排列。C 组按 $(h,j,\ell)$ 字典序排列。向前补入的负指标都是零，向后移时每个被略过的矩都要检查为零。

将各项除以统一的 $q^n$ 和 Pochhammer 商，取公分母。核验程序比较全部多项式系数并逐个检查例外初值，得到
$$
T=\lambda\sum_{n\ge0}q^n
\frac{\prod_{\alpha\in\mathcal A}(\alpha)_n}
{(1)_n^3\prod_{\beta\in\mathcal B}(\beta)_n} P(n).
$$
T 组在二次域中运算，$\lambda$ 为归一化前后多项式的比例。N、C 组的 $\lambda$ 直接记在 scale 中。有限恒等式给出次数恰为 $|\mathcal A|-2$，并检查最高次系数非零。

令上式求和项的前 $N$ 项之和为 $s_N$，记 $P(n)=\sum_{j=0}^d p_j n^j$，记第 $N$ 项中 $q^N$ 乘 Pochhammer 商为 $t_N$。由于各上参数小于各下参数，若 $r=|q|(1+1/N)^d<1$，则
$$
\left|\frac T\lambda-s_N\right|
\le \frac{|t_N|}{1-r}\sum_{j=0}^d |p_j|N^j .
$$
结合 (2)，用此区间即可确定 $\pi\sqrt h\,|T|$ 的整数值 $j_0$ 和级数的符号。T 组以有理区间夹住二次根，用 $3<\pi<22/7$ 把该整数限制在 $(1,3)$。N、C 组按有理界 $3.14159265358979323846<\pi<3.14159265358979323847$ 检验相邻两整数之间只有一个可能值。这一界可由 Machin 公式的两个反正切各取 16 项并用交错余项得到。所有保留的级数均为正，故
$$
C=\frac{j_0}{|\lambda|\sqrt h}.
$$
T 组中 $j_0=2$，字段 `C_numerator` 给出 $2/|\lambda|$。T 组的数对 $[a,b]$ 表示 $a+b\sqrt{\mathrm{radicand}}$。N、C 组中 power 是 $C^4$。所有权重系数在 JSON 中都按升幂排列。另有一份独立的 [Arb 区间求和](../check_sums.py) 检查参数和常数的抄录。
