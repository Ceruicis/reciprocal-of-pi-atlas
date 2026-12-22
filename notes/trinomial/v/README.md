# 20 条孙智伟 V 型级数

定义 $T_m(b,c)=[x^m]\,(x^2+bx+c)^m$。下列各式都取一次权重，且 $c\ne0$、$b^2\ne4c$。原图的 $T_{3n}(62,1)$ 一式未计入。利用 $T_{3n}(ub,u^2c)=u^{3n}T_{3n}(b,c)$，逐一比较 $(c/b^2,M/b^3)$，已排除缩放重复。这里 $M^n$ 是含符号的分母。

- V01–V06 的级数参数全为整数。V07 的参数在 $\mathbb Q(\sqrt7)$ 中。这七式的右端均为二次无理数除以 $\pi$。
- V08 的级数参数也全为整数。V09–V20 的参数分别在一个实二次域内。这十三式右侧写作 $C/\pi$，其中 $C^2$ 是二次无理数，$C$ 为四次代数数。
- 收敛因子取 $\rho=\limsup_{n\to\infty}|\text{第 }n\text{ 项}|^{1/n}$。V09 最快，每项约增加 $8.91$ 位十进制精度。V14 与 V20 的左侧参数互为共轭，两个和的右端独立确定。

[配平方证明](proof.md) · [参数及证书](data.txt) · [核验程序](verify.py) · [逐条核验记录](check.txt)

## 右端系数为二次无理数

**V01**　$\rho\approx 0.0072505119$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(64,1)\frac{4095n+304}{1023^{3n}}=\frac{61\sqrt{1023}}{2\pi}.
$$

**V02**　$\rho\approx 0.0316227766$

$$
\sum_{n=0}^\infty(-1)^n\binom{2n}{n}\binom{3n}{n}T_{3n}(26,-81)\frac{234n+25}{300^{3n}}=\frac{95\sqrt{6}}{3\pi}.
$$

**V03**　$\rho\approx 0.0521223745$

$$
\sum_{n=0}^\infty(-1)^n\binom{2n}{n}\binom{3n}{n}T_{3n}(32,-2)\frac{19n+2}{258^{3n}}=\frac{53\sqrt{129}}{108\pi}.
$$

**V04**　$\rho\approx 0.157434402$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(16,1)\frac{255n+26}{4^n63^{3n}}=\frac{81\sqrt{7}}{2\pi}.
$$

**V05**　$\rho\approx 0.216$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(127,1)\frac{819n+74}{645^{3n}}=\frac{125\sqrt{645}}{8\pi}.
$$

**V06**　$\rho\approx 0.38520364$

$$
\sum_{n=0}^\infty(-1)^n\binom{2n}{n}\binom{3n}{n}T_{3n}(8,-1)\frac{130n+21}{34^{3n}}=\frac{19\sqrt{17}}{2\pi}.
$$

**V07**　$\rho\approx 0.634870991$

$$
\begin{aligned}
&\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(13-3\sqrt{7},-8-3\sqrt{7})\\
&\qquad{}\times\frac{(-11970+53865\sqrt{7})n-11984+13392\sqrt{7}}{33^{3n}}=\frac{74879\sqrt{33}}{8\pi}.
\end{aligned}
$$

## 右端系数的平方为二次无理数

**V08**　$\rho\approx 0.268272446$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(8,6)\frac{9n+1}{60^{3n}}=\frac{\sqrt{30+20\sqrt{3}}}{2\pi}.
$$

**V09**　$s=\sqrt{6}$，$\rho\approx 1.22591898\times10^{-9}$

$$
\begin{aligned}
&\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(-4654+2020s,15+6s)\\
&\qquad{}\times\frac{(430236+180234s)n+31463-1689s}{(412836+180336s)^{3n}}=\frac{\sqrt{11588205618+22346897898s}}{3\pi}.
\end{aligned}
$$

**V10**　$s=\sqrt{33}$，$\rho\approx 1.76333055\times10^{-5}$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(46+16s,69+12s)\frac{3960n-11+37s}{(9228+1632s)^{3n}}=\frac{\sqrt{-17177226+3618362s}}{3\pi}.
$$

**V11**　$s=\sqrt{13}$，$\rho\approx 0.000331880473$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(8,649-180s)\frac{1170n+133-19s}{(57+81s)^{3n}}=\frac{\sqrt{1275306+57327s}}{6\pi}.
$$

**V12**　$s=\sqrt{2}$，$\rho\approx 0.000467637162$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(14-2s,1377-972s)\frac{7812n+740-171s}{(636-60s)^{3n}}=\frac{2\sqrt{3256473+1601493s}}{3\pi}.
$$

**V13**　$s=\sqrt{3}$，$\rho\approx 0.00229610492$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(8,97-56s)\frac{(23+45s)n-2+5s}{(3059064+1900416s)^n}=\frac{\sqrt{47107+9774s}}{12\pi}.
$$

**V14**　$s=\sqrt{6}$，$\rho\approx 0.00372755389$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(28-6s,6)\frac{180n+16-s}{(264+36s)^{3n}}=\frac{2\sqrt{417+1513s}}{3\pi}.
$$

**V15**　$s=\sqrt{2}$，$\rho\approx 0.0126981191$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(-20+22s,-567+405s)\frac{630n+74-15s}{(264-42s)^{3n}}=\frac{7\sqrt{25314-3150s}}{6\pi}.
$$

**V16**　$s=\sqrt{5}$，$\rho\approx 0.028217115$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(8,9-4s)\frac{(40+110s)n-9+15s}{(41+19s)^{3n}}=\frac{\sqrt{13914+5927s}}{2\pi}.
$$

**V17**　$s=\sqrt{2}$，$\rho\approx 0.0628362171$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(2+2s,-24+17s)\frac{126n+16-3s}{(48-6s)^{3n}}=\frac{\sqrt{21786+4554s}}{4\pi}.
$$

**V18**　$s=\sqrt{7}$，$\rho\approx 0.380064794$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(-6+4s,127-48s)\frac{(-70+56s)n-25+12s}{(-1728+3456s)^n}=\frac{\sqrt{13062+5061s}}{3\pi}.
$$

**V19**　$s=\sqrt{2}$，$\rho\approx 0.448836535$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(4,-14+10s)\frac{70n+12-3s}{(-4+16s)^{3n}}=\frac{\sqrt{1247+747s}}{\pi}.
$$

**V20**　$s=\sqrt{6}$，$\rho\approx 0.535648808$

$$
\sum_{n=0}^\infty\binom{2n}{n}\binom{3n}{n}T_{3n}(28+6s,6)\frac{180n+16+s}{(264-36s)^{3n}}=\frac{25\sqrt{174+74s}}{3\pi}.
$$
