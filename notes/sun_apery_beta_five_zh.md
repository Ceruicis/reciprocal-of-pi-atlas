# 五条含 Apéry 数 $\beta_n$ 的 $1/\pi$ 级数

令
$$
 \beta_n=\sum_{k=0}^n\binom nk^2\binom{n+k}k,\qquad
 T_n(m,1)=[X^n](X^2+mX+1)^n .
$$
下列五式按收敛速度从快到慢排列。它们的权重均为一次多项式。

$$
 \sum_{n\ge0}\beta_n T_n(2\sqrt{10},1)
 \left(\frac{19-6\sqrt{10}}6\right)^n
 (28n+14-3\sqrt{10})=\frac{9\sqrt6(3+\sqrt{10})}{5\pi}.
 \tag{1}
$$

$$
 \begin{aligned}
 &\sum_{n\ge0}\beta_n T_n(27\sqrt6-20\sqrt{10},1)
 \left(\frac{\sqrt{10}-\sqrt6}{60}\right)^n\\
 &\hspace{35mm}{}\times(35n+26-5\sqrt{15})
 =\frac{21(15+\sqrt{15})}{8\pi}.
 \end{aligned}\tag{2}
$$

$$
 \begin{aligned}
 &\sum_{n\ge0}\beta_n T_n(27\sqrt6+20\sqrt{10},1)
 \left(\frac{55\sqrt{10}-71\sqrt6}{18}\right)^n\\
 &\hspace{35mm}{}\times(35n+9-5\sqrt{15})
 =\frac{63(10\sqrt5+13\sqrt3)}{8\pi}.
 \end{aligned}\tag{3}
$$

$$
 \begin{aligned}
 &\sum_{n\ge0}\beta_n T_n(74\sqrt{10},1)
 \left(\frac{77-24\sqrt{10}}{3042}\right)^n\\
 &\hspace{35mm}{}\times(28n+14-9\sqrt{10})
 =\frac{63(4\sqrt{14}+3\sqrt{35})}{5\pi}.
 \end{aligned}\tag{4}
$$

$$
 \begin{aligned}
 &\sum_{n\ge0}\beta_n T_n(340+138\sqrt6,1)
 \left(\frac{158\sqrt6-387}{150}\right)^n\\
 &\hspace{24mm}{}\times(20n-6-7\sqrt6)
 =\frac{3\sqrt5(5+2\sqrt6)\sqrt{39+16\sqrt6}}{\pi}.
 \end{aligned}\tag{5}
$$

**收敛速度。** 把左边写成 $\sum_{n\ge0}\beta_n T_n(m,1)q^n(An+B)$。设 $\varphi=(1+\sqrt5)/2$，则各项绝对值的 $n$ 次方根趋于 $\rho=\varphi^5(m+2)q$。
$$
 \begin{array}{c|ccccc}
 & (1)&(2)&(3)&(4)&(5)\\\hline
 \rho &0.4051963&0.6443408&0.9308560&0.9510451&0.9743482
 \end{array}
$$
式 (3)、(5) 中两数相减时会损失精度。计算时可分别使用
$$
 q_3=\frac{2}{9(55\sqrt{10}+71\sqrt6)},\qquad
 q_5=\frac{1}{10(158\sqrt6+387)} .
$$
五式采用同一个配平方构造。两条曲线决定一次权重，其中一条的极点穿过积分圆一次，给出右端常数。

## 将五条级数化为同一个周期积分

设 $F(u)=\sum_{n\ge0}\beta_n u^n$，$S$ 表示任一条级数的左边。由二项展开，
$$
 \beta_n=\operatorname{CT}_{X,Z}
 \left(\frac{(1+X)(1+Z)(1+X+Z)}{XZ}\right)^n .
$$
这里 $\operatorname{CT}$ 表示常数项。把 $(1+X+Z)^n$ 展为 $\sum_k\binom nk(1+X)^k Z^{n-k}$，先取 $Z$ 再取 $X$ 的常数项，即得上式。

**积分圆的半径。** 取 $|X|=|Z|=\varphi$，括号内函数的模至多为
$$
 \frac{(1+\varphi)^2(1+2\varphi)}{\varphi^2}=\varphi^5.
$$
因此 $\beta_n\le\varphi^{5n}$。反过来，单取 $k=\lfloor n/\varphi\rfloor$ 一项，由 Stirling 公式，其 $n$ 次方根趋于
$$
 \left.\frac{(1+t)^{1+t}}{t^{3t}(1-t)^{2(1-t)}}\right|_{t=1/\varphi}=\varphi^5.
$$
又 $T_n(m,1)$ 是 $(m+2\cos\theta)^n$ 在 $[0,\pi]$ 上的平均值，且 $m>2$，故 $T_n(m,1)^{1/n}\to m+2$。这证明了首页的收敛速度。记
$$
 a=(m-2)q,\quad b=(m+2)q,\quad \mu=mq,\quad e=ab,\quad
 D=(u-a)(u-b)=u^2-2\mu u+e.
$$
五组都有 $0<a<b<\varphi^{-5}$。令 $u=q(m+2\cos\theta)$，可逐项积分，得到
$$
 \pi S=\int_a^b\frac{BF(u)+AuF'(u)}{\sqrt{-D}}\,du.\tag{6}
$$

**椭圆积分。** 令 $t=u(1+X)/X$。在几何级数中先取 $Z$ 的常数项，
$$
 \operatorname{CT}_Z\frac1{1-t(X+2+Z+(1+X)/Z)}
 =\sum_{j\ge0}\binom{2j}j\frac{t^{2j}(1+X)^j}{(1-t(X+2))^{2j+1}}.
$$
利用中心二项式系数的生成函数，得到
$$
 F(u)=\operatorname{CT}_X W_0^{-1/2},\qquad
 W_0=(1-t(X+2))^2-4t^2(1+X).
$$
因 $|t|(|X+2|+2\sqrt{|1+X|})\le u\varphi^5<1$，可取 $u=0$ 时为 $1$ 的平方根。令 $z=1/X,\ x=-u(1+z),\ Y=-uz\sqrt{W_0}$，则
$$
 Q(x,u)=Y^2=((1+u)x+u)^2+4x^2(x+u),\quad
 F(u)=\frac1{2\pi i}\oint_{\Gamma_u}\frac{dx}{Y}.\tag{7}
$$
$\Gamma_u$ 为逆时针圆 $|x+u|=u/\varphi$。在它与实轴的两个交点 $-\varphi u$、$-(2-\varphi)u$ 上，$Y$ 均为非零实数。这里 $dx/Y=dz/(z\sqrt{W_0})$，所以 (7) 恰好是取常数项的围道积分。

## 一条曲线怎样给出一个二次式

取有理函数 $x=y(u)$，写 $Q_y=Q(y(u),u)$，撇号表全导数。目标是让 $D Q_y$ 变成常数乘平方，这样在 $x=y$ 处的留数就能与 $u$ 无关。

**计算规则。** 令 $w=y'$，定义
$$
 \begin{aligned}
 5Q_y\alpha={}&2wu(u^2+11u-1)+(u^2-2u+5)y+u^2+3u+20y^2,\\
 5Q_y\gamma={}&2(2wu^2+16wu+10wy+uy+u-5y),\\
 5Q_y\delta={}&w(5u^2y+9u^2+30uy+7u+20y^2+5y)+2uy+2u .
 \end{aligned}
$$
这三个式子由一个线性方程组给出。将
$$
 \big(\alpha(x-y)+1\big)\partial_u Q+
 \big((\gamma x+\delta)(x-y)+w\big)\partial_x Q
$$
除以 $Q$，令关于 $x$ 的余式三个系数均为零即可。再算
$$
 P_y=D\left(\alpha'+\frac{Q_y'}{2Q_y}\alpha-\frac\gamma2\right),
 \qquad L_y=D Q_y P_y^2.\tag{8}
$$
下页给出的每条曲线都满足
$$
 L_y=\lambda_y h_y^2,\qquad h_y=u^2+b_yu+c_y,\qquad
 \lambda_y\ne0\text{ 为常数}.\tag{9}
$$
若 $L_y=\sum_{j=0}^4 L_j u^j$，只需取 $\lambda_y=L_4,\ b_y=L_3/(2L_4),\ c_y=(L_2/L_4-b_y^2)/2$，再核对低两项。

**微分恒等式。** 设
$$
 K_y=\frac{h_y}{P_y},\qquad
 U_y=K_y\left(\alpha+\frac1{x-y}\right),\qquad
 V_y=K_y\left(\gamma x+\delta+\frac{y'}{x-y}\right).
$$
则 $D Q_y=\lambda_y K_y^2$，并且
$$
 D(\partial_u U_y+\partial_x V_y)-\frac{D'}2U_y
   -\frac{D}{2Q}\big(U_y\partial_u Q+V_y\partial_x Q\big)=h_y.\tag{10}
$$
事实上，余式条件消去了 $Q=0$ 处的极点。在 $x=y$ 处，二阶项相消，一阶项由 $2K_y'/K_y=D'/D+Q_y'/Q_y$ 消去。因此左边等于它在 $x=\infty$ 的值
$$
 D(K_y\alpha)'-D'K_y\alpha/2-D K_y\gamma/2=K_yP_y=h_y.
$$

**一例。** 第 (1) 式取 $v=\sqrt{10}$，用下一页的 $r,s$ 可得
$$
 \begin{aligned}
 h_r&=u^2+\frac{476-153v}{26}u+\frac{797-252v}{13},\\
 h_s&=u^2+\frac{594-187v}{39}u+\frac{918v-2903}{13}.
 \end{aligned}
$$
一次权重由这两个二次式的线性组合确定。

## 五组配平方曲线与权重

第 $1$ 至 $5$ 行中的 $v$ 依次为 $\sqrt{10},\sqrt{15},\sqrt{15},\sqrt{10},\sqrt6$。每行取两条曲线 $r,s$。第一组为
$$
 \begin{aligned}
 r&=-\frac{3+v}{6}u,\\
 s&=\frac{-(64+20v)u^3+(10v-16)u^2+(155v-491)u+1060v-3352}
             {3u+79-25v}.
 \end{aligned}
$$
其余四组共用
$$
 s=-\frac{(3p+2)^5+p^3(31p^2+50p+20)u+p^5u^2}
          {2(2p+1)(p^2+6p+4)^2},
$$
其中 $r,p$ 如下。
$$
 \begin{array}{c|c|c}
 &r&p\\\hline
 2&\displaystyle\frac{(18-6v)u+244-63v}{5}&(2v-10)/3\\
 3&\displaystyle\frac{u((244+63v)u-23-6v)}5&6v-24\\
 4&\displaystyle\frac{u((1061-289v)-(748+298v)u)}{1521u+8803-2825v}&(7v-29)/9\\
 5&\displaystyle\frac{(1233-513v)u+236v-576}{225u+2295-945v}&-(9+v)/15
 \end{array}
$$

**核对权重。** 对 $y=r,s$ 用 (8) 算出 (9)，都有 $\lambda_r>0,\lambda_s<0$。下表给出所需的两个常数。将每行的 $A,B$ 取为首页相应的权重系数，有
$$
 (B-C)h_r+C h_s=BD+A(\mu u-e),\qquad
 W^2=-C^2/\lambda_s.\tag{11}
$$
这里 $W$ 是相应公式右边乘上 $\pi$ 的正数。
$$
 \begin{array}{c|c|c}
 &C&\lambda_s\\\hline
 1&(54-9v)/5&(252v-797)/3\\
 2&(525-63v)/40&(4v-17)/75\\
 3&(56-7v)/4&(2992v-11588)/81\\
 4&(686-98v)/65&(69832v-221284)/2313441\\
 5&6(1+v)/5&(32196-13144v)/1875
 \end{array}
$$
上述等式只需在 $\mathbb Q(v)$ 中通分并比较系数。具体说，(11) 的一次项先给出 $C=(\mu(A-2B)-Bb_r)/(b_s-b_r)$，再核对 $(B-C)c_r+C c_s=e(B-A)$。

## 两条曲线合并后只留下一个留数

用 (11) 的系数合并 (10)，置
$$
 U=Au+(B-C)U_r+C U_s,\qquad V=(B-C)V_r+C V_s .
$$
因 $uD'/2-D=\mu u-e$，得到
$$
 \partial_u\frac U{\sqrt{-D}\,Y}+\partial_x\frac V{\sqrt{-D}\,Y}
 =\frac1{\sqrt{-D}}\left(\frac B Y+Au\,\partial_u\frac1Y\right).
$$
沿 $\Gamma_u$ 积分，$\partial_x$ 项为零。半径和圆心随 $u$ 变化产生的项也是沿闭路的全微分。因此在没有极点穿过积分圆的区间上，
$$
 I(u)=\frac1{2\pi i}\oint_{\Gamma_u}\frac{U\,dx}{\sqrt{-D}\,Y},
 \qquad I'(u)=\frac{BF(u)+AuF'(u)}{\sqrt{-D}}.\tag{12}
$$

**穿越次数。** 因 $DQ_r=\lambda_r K_r^2$，有 $Q_r\le0$，而圆的实交点上 $Q>0$，故 $r$ 不穿圆。对 $s$，令 $u=(a+bz)/(1+z)$，将
$$
 (1+z)^j E(u)(s(u)+k u)
$$
展开成关于 $z$ 的多项式。第 1 行取 $j=3,\ E=3u+79-25v=3(u-a)$，其余行取 $j=2,\ E=1$。按常数项到最高次项的顺序，直接代入得到
$$
 \begin{array}{c|cc}
 &k=2-\varphi\ \text{（右端）}& k=\varphi\ \text{（左端）}\\\hline
 1 & +\ \ +\ \ -\ \ - &+\ \ +\ \ +\ \ +\\
 2,3,4,5 &-\ \ -\ \ -&-\ \ -\ \ +
 \end{array}
$$
由笛卡尔符号法则，每行恰有一次穿越，且为单根。过圆时 $Q_s>0$，可在交点附近将一小段圆弧改道，使极点始终留在改道后的圆外。改道积分连续，原积分在穿越前后相差一个带符号的留数。由 (9)–(10)，跳跃的绝对值为
$$
 \left|\frac{C K_s}{\sqrt{-D}\,Y(s,u)}\right|=\frac{|C|}{\sqrt{-\lambda_s}}=W.
$$

**端点。** 由 $DQ_y=\lambda_yK_y^2$，若端点处 $y$ 有限，则 $Q_y$ 必为零，否则左边只有一阶零点。故两条曲线在端点处或趋于无穷，或落在 $Q=0$ 上，均不在积分圆上。因此在每个端点附近可将积分圆稍作变形后固定。除去 $1/\sqrt{-D}$ 后，被积函数关于 $u$ 亚纯，故 $\sqrt{-D}\,I$ 在两端亚纯。由 (12) 右边可积，$I$ 有有限极限，而它的局部展开只有半整数幂，极限必为零。同理，区间内未穿圆的孤立亚纯奇点均可去。分段积分得 $|\pi S|=W$。

最后，$T_n(m,1)q^n\ge \mu^n$，在 $n=0,1$ 取等号，且 $An+B>0$ 对 $n\ge2$ 成立。五行直接计算均有
$$
 S\ge\sum_{n=0}^{8}(An+B)\beta_n \mu^n>4 .
$$
取正号，五式得证。这里和符号表中的不等式都可用有理数核对。将根式展开后，以 $\lfloor 10^{50}\sqrt j\rfloor/10^{50}$ 及其加上 $10^{-50}$ 的值夹住每个 $\sqrt j$ 即可。

## 如何从曲线反求级数

**先找端点。** 在 $Q(x,u)=0$ 上可取参数
$$
 x=-t^2,\qquad u=f(t)=\frac{t^2(1+2t)}{(1+t)^2}.
$$
例如，在这个点作切线，得到 $x=(t^4-(t+1)^3u)/(t^2+3t+1)$。代回 $Q$ 后，切点产生偶数重因子，剩下的二次因子就给出一组候选端点。

一般地，对有理函数 $y(u)$，将 $Q(y,u)$ 的分子与分母因式分解。只保留含 $u$ 且重数为奇数的因子，各取一次。若乘积归一化后为 $u^2-2\mu u+e$，就记录 $(\mu,e)$。让两条曲线给出的 $(\mu,e)$ 相同，即得到两个参数之间的两个方程。

**以第一条为例。** 取 $r=u/(t-1)$，它给出 $\mu=-t(t+1)/(t-1),\ e=t^2$。对另一条曲线允许在一个端点有单极点。取三次多项式除以一次多项式，配平方后有一族的两个端点是
$$
 a=\frac{6p-1}{8p+7},\qquad b=f(p).
$$
解 $a+b=2\mu,\ ab=e$ 时，消去 $p$ 所得的多项式含有因子 $t^2-38t+1$。取小根 $t=19-6\sqrt{10}$ 和 $p=(\sqrt{10}-2)/6$。由
$$
 q=\frac{\sqrt{\mu^2-e}}2,\qquad m=\frac{\mu}q
$$
得到第一条的 $q=(19-6\sqrt{10})/6,\ m=2\sqrt{10}$。

**再求一次权重。** 设 $H=h_2u^2+h_1u+h_0$。它能写成 $BD+A(\mu u-e)$ 当且仅当
$$
 \mathcal L(H)=e h_1+\mu h_0+\mu e h_2=0.
$$
所以只需取 $H=\mathcal L(h_s)h_r-\mathcal L(h_r)h_s$，再令 $B=h_2,\ A=2B+h_1/\mu$。将 $A,B$ 同比缩放，便得到首页的权重。最后由留数计算 $W$。

**复算。** 第 (1)–(5) 式对应的 $r$ 族参数 $t$ 依次是
$$
 19-6\sqrt{10},\quad -4+\sqrt{15},\quad
 \frac{-9+\sqrt{15}}{11},\quad -2+\frac{\sqrt{10}}2,\quad -\frac{\sqrt6}6 .
$$
 搜索脚本从五族 $r$ 和两族 $s$ 出发消元，筛选实二次参数。核验脚本另从五条公式和曲线出发，在二次数域内验证 (8)–(11)，用有理区间验证过圆符号和正性。数值求和仅作交叉核对。

同类级数可参见 [Wan 与 Zudilin，第 5.3 节](https://archive.mpim-bonn.mpg.de/id/eprint/973/1/preprint_2011_37.pdf#page=17) 及 [孙智伟，猜想 8.1](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=59)。这里列出的五组参数与这两处的例子不同，未作首发性判断。

## 附录　曲线族从哪里来

用 $z$ 表示上一页的参数，使 $Q(-z^2,f(z))=0$。设 $y=N/H$，其中 $\deg H\le j,\ \deg N\le j+2$。在 $z\ne-1$ 且 $H(f(z))\ne0$ 处，与 $Q=0$ 相交的条件为 $P(z)=0$，其中
$$
 P(z)=(1+z)^{2j+4}\big(N(f(z))+z^2 H(f(z))\big).
$$
它关于 $N,H$ 的系数是线性的。为了使大部分交点成双出现，先在 $z$ 中安排平方因子，再把求得的 $y$ 直接代入 $Q$ 核对。这里分别用到 $j=0,1$。

**后四条共用的曲线。** 取 $j=0$，令 $P(z)=\sum_{i=0}^6 P_i z^i$。将 $N$ 和 $H$ 的四个系数消去，得到三个线性条件
$$
 \begin{aligned}
 P_1&=4P_0,\qquad P_3=4P_2-20P_0,\\
 2P_6&=3P_5-4P_4+14P_2-80P_0 .
 \end{aligned}
$$
试取 $P(z)=(z^2-pz+h)(1+\xi z+\eta z^2)^2$。前两式依次定出 $\xi,\eta$，第三式清分母后化成
$$
 p^2(4h-p^2)(2h+3p+2)(4h^2+2hp+4h-p^2)=0.
$$
取线性因子 $2h+3p+2=0$。略去整体倍数，得到
$$
 P(z)=(2z^2-2pz-3p-2)
 \big((5p^2+10p+4)z^2+(3p+2)(5p+4)z+(3p+2)^2\big)^2.
$$
比较 $N,H$ 的系数，即得第 (2)–(5) 式共用的 $s$。这条曲线的两个端点满足
$$
 \mu=\frac{(p+1)(p^2-10p-8)}{p^2},\qquad
 e=-\frac{(3p+2)^2(4p+3)}{p^2}.
$$

**其余曲线。** 第 (1) 式的 $r$ 为过原点的直线。第 (2) 式取切线。第 (3) 式取过原点且与 $Q=0$ 相切的抛物线，等价于对 $-z^2/f(z)$ 关于 $f(z)$ 作一次切线近似，再乘 $u$。

余下三族取 $j=1$，此时 $P$ 至多九次。略去整体倍数，试取 $P(z)=(z-t)J(z)^2$。对第 (4)、(5) 式的 $r$，分别让 $J$ 含因子 $z(z+1)$ 和 $(z+1)^2$，可取
$$
 \begin{aligned}
 J_{(4)}={}&z(z+1)\big((4t^2+6t+3)z^2+(8t^2+6t+1)z+4t^2+2t\big),\\
 J_{(5)}={}&(z+1)^2\big((4t^2+2t-1)z^2+2t(2t+1)^2 z+4t^2(2t+1)\big).
 \end{aligned}
$$
对第 (1) 式的 $s$，将 $t$ 换成 $p$，直接解四次式的系数可取
$$
 \begin{aligned}
 J_{(1)}={}&(20p^2+30p+11)z^4+(20p^2+28p+8)z^3\\
           &+(1+4p-4p^2)z^2-2p(6p+1)z-4p^2.
 \end{aligned}
$$
每次将 $P$ 的系数与第一式比较，解出 $N,H$ 后取商。[搜索脚本](sun_apery_beta_five.py) 的 `--derive` 选项可复现这些计算。
