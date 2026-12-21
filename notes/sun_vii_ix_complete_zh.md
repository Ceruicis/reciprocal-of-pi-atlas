# 用同一个配平方引理补齐孙智伟的 VII 型和 IX 型

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

原式见[早期清单第 29 页](https://arxiv.org/pdf/1102.5649v47#page=29)及[另一份清单第 14 页](https://arxiv.org/pdf/2009.04379#page=14)。[VII2](sun_vii2_square_zh.md)、[VII7](sun_vii7_square_zh.md) 已有本地证明。以下给出其余七式的配方和证明。

记 $T_n(v,w)=[X^n](X^2+vX+w)^n$，要证
$$
\sum_{n\ge0}\binom{2n}{n}T_n(v,w)T_n(V,W)\frac{An+B}{M^n}=\frac{\Lambda}{\pi}.
\tag{1}
$$

| 式号 | $(v,w)$ | $(V,W)$ | $M$ | $An+B$ | $\Lambda$ |
|---|---|---|---:|---|---|
| VII1 | $(6,2)$ | $(6,2)$ | 450 | $221n+28$ | $2700/7$ |
| VII3 | $(5,1)$ | $(5,1)$ | 484 | $560n+71$ | $605\sqrt7/3$ |
| VII4 | $(7,1)$ | $(7,1)$ | 2116 | $3696n+445$ | $1587\sqrt7/2$ |
| VII5 | $(3,-3)$ | $(3,-3)$ | −108 | $56n+19$ | $9\sqrt7$ |
| VII6 | $(171,-171)$ | $(171,-171)$ | −5177196 | $450296n+53323$ | $113535\sqrt7/2$ |
| IX1 | $(14,1)$ | $(17,16)$ | 3136 | $4290n+367$ | $5390$ |
| IX2 | $(2,81)$ | $(14,81)$ | 3136 | $540n+137$ | $98(10+7\sqrt5)/3$ |

## 把两类级数放在同一个积分里

写 $P=u(1-u)$，$\theta=z\partial_z$，$Z=\sqrt{Px(x+a)(x+b)}$。去掉权重、以 $z$ 代替 $1/M$ 后，左端的生成函数为
$$
G(z)=\frac R{\pi^2}\int_0^1\int_0^\infty \frac{dx\,du}Z.
\tag{2}
$$

**IX 型。** 取 $t=V+2\sqrt W(2u-1)$，$R=1$ 和
$$
a=1-4zt(v-2\sqrt w),\qquad b=1-4zt(v+2\sqrt w).
$$
将两个 $T_n$ 写成角平均 $\langle(v+2\sqrt w\cos\phi)^n\rangle$，求和得到 $(1-4zt(v+2\sqrt w\cos\phi))^{-1/2}$。内层作半角代换 $y=\tan^2(\phi/2)$，积分为 $\pi^{-1}\int_0^\infty dy/\sqrt{y(1+y)(b+ay)}$。令 $x=ay$ 得 (2)。

**VII 型。** 令 $D=v^2-4w$，取
$$
R=(1-4Dz)^{-1/2},\qquad s=\frac{4zu}{1-4Dz},\qquad a=1,\qquad b=1-16ws(1+Ds).
$$
对两个 $T_n$ 的角平均先作几何级数求和。记 $v_\pm=v\pm2\sqrt w$，$U_\pm=1-yv_\pm^2,\ L=1-Dy$。积去一角，另一角作半角代换，得
$$
\sum T_n(v,w)^2 y^n=\frac1\pi\int_0^\infty
\frac{dh}{\sqrt{h(U_++Lh)(L+U_-h)}}
=\frac1{\pi L}\int_0^\infty
\frac{dx}{\sqrt{x(x+1)(x+1-16wy/L^2)}} .
$$
第二步用 $h=U_+/(Lx)$ 及 $U_+U_-=L^2-16wy$，先在正实参数、$y$ 充分小时推导，再比较幂级数系数延拓到负 $w$。最后用 $\binom{2n}{n}=\pi^{-1}\int_0^4 t^n\,dt/\sqrt{t(4-t)}$，令 $y=zt$，将 $zt/(1-Dzt)$ 线性参数化为上述 $s$，就得到 (2)。

七行都有 $4L(v,w)L(V,W)<|M|$，其中 $L(v,w)=\max_\phi|v+2\sqrt w\cos\phi|$，即 $w>0$ 时为 $v+2\sqrt w$，$w<0$ 时为 $\sqrt{v^2-4w}$。沿 $0$ 到 $1/M$ 的实线段，$a,b$ 和 $R$ 均有限且严格为正。因而级数绝对收敛，且可在积分下微分。以下在 $1/M$ 取值，记
$$
C=B+A\theta\log R,\qquad J_a=-A\theta a,\qquad J_b=-A\theta b .
$$
于是 (1) 的左端等于
$$
\frac{R}{\pi^2}\int_0^1\int_0^\infty
\left(C+\frac{J_a}{2(x+a)}+\frac{J_b}{2(x+b)}\right)\frac{dx\,du}{Z}.
\tag{3}
$$
VII 型有 $C=B+A(R^2-1)/2$，$J_a=0$，$J_b=-AR^2u b'$。IX 型有 $C=B$，$J_g=A(1-g)$，其中 $g=a,b$。撇号均指 $u$ 导数。

## 配平方引理

关键是让一个在积分域外的极点 $x=r(u)$ 只在端点接触积分域。对每一条曲线要求
$$
r(r+a)(r+b)=-\delta PH^2,\qquad H\in\mathbb Q(u).
\tag{4}
$$
$H$ 的符号取在 $u=0$ 的右邻域为正。对同一行所用的若干配方取乘数 $m_j$。写
$$
\begin{aligned}
D_g&=\sum_j\frac{P m_j H_j}{r_j+g}
  \left(g'-g\frac{r_j'}{r_j}\right),\quad g=a,b,\\
K&=\frac{a(J_b-D_b)-b(J_a-D_a)}{P(ba'-ab')},\qquad
c=\frac{J_a-D_a+PKa'}a.
\end{aligned}
$$
这样 $J_g=-PKg'+D_g+gc$ 已经成立。还需验证一个有理函数恒等式
$$
P'K+2PK'-c=2C.\tag{5}
$$
事实上，置
$$
U=P\left(K+\sum_j\frac{m_jH_j}{x-r_j}\right),\qquad
V=x\left(c+\sum_j\frac{P m_jH_j r'_j}{r_j(x-r_j)}\right).
$$
对 (4) 取对数导数并展开左边即可得
$$
\partial_u(U/Z)+\partial_x(V/Z)
=\frac1Z\left(C+\frac{J_a}{2(x+a)}+\frac{J_b}{2(x+b)}\right).
\tag{6}
$$
具体地，$x=r_j$ 的二阶极点在两次微分中相消，一阶极点的消去条件恰是 (4) 的对数导数。剩余两个极点的系数由 $J_g$ 给出，无穷远处的常数项是 (5) 左端的一半。

下表的 $K,c,r,H$ 均在 $[0,1]$ 有界，$r<0$ 于 $(0,1)$。先限制 $\epsilon\le u\le1-\epsilon$，则 $x=0,\infty$ 的通量都为零。再令 $\epsilon\to0$，$K$ 项和 $r(e)\ne0$ 的项也消失。若 $e\in\{0,1\}$ 且 $r(e)=0$，$\lambda_e=(-r/P)(e)>0$，在端点积分中令 $x=-r t$，用 $\int_0^\infty dt/(\sqrt t(1+t))=\pi$ 及支配收敛，得到
$$
\Phi(r,H)=\sum_{r(e)=0}(2e-1)\frac{H(e)}{\sqrt{\lambda_e a(e)b(e)}},
\qquad \Lambda=R\sum_j m_j\Phi(r_j,H_j).
\tag{7}
$$
每个非零端点项的绝对值为 $1/\sqrt\delta$。这也解释了 IX2 中两个不同的根式来源。

## 可直接代入的配方

同号各行相加。$H$ 由 (4) 与前述符号约定唯一确定。VII 型依次有 $R=15/13,11/10,23/22,3/4,87/88$，IX 型取 $R=1$。

| 式号 | $r$ | $\delta$ | $m$ | $\Phi$ |
|---|---|---:|---:|---:|
| VII1 | $-(32u^{2}+88u+169)^{2}/(120u+169)^{2}$ | $-1$ | $-195/7$ | $0$ |
| VII1 | $256u(u-1)(8u-13)^{2}/(144u-169)^{2}$ | $1$ | $-1170/7$ | $-2$ |
| VII3 | $28u(7u-25)/625$ | $7$ | $-3850/3$ | $-1/\sqrt7$ |
| VII3 | $-(2u^{2}+9u+25)^{2}/(11u+25)^{2}$ | $-1$ | $-220/3$ | $0$ |
| VII4 | $-5488u(5u+121)/(14641(3u+4)^{2})$ | $7$ | $-5313$ | $-1/\sqrt7$ |
| VII4 | $-(2u^{2}+21u+121)^{2}/(23u+121)^{2}$ | $-1$ | $-506$ | $0$ |
| VII5 | $u-1$ | $7$ | $84$ | $1/\sqrt7$ |
| VII5 | $-(2u^{2}-5u+4)^{2}/(3u-4)^{2}$ | $-1$ | $-12$ | $0$ |
| VII6 | $-(2u^{2}-89u+1936)^{2}/(87u-1936)^{2}$ | $-1$ | $-65076$ | $0$ |
| VII6 | $(u-1)(2500u^{2}-101761u+234256)^{2}/(25600u^{2}-218647u+234256)^{2}$ | $7$ | $401940$ | $1/\sqrt7$ |
| IX1 | $8u(2u-5)/49$ | $1$ | $-5390$ | $-1$ |
| IX1 | $-(2u-13)^{2}/196$ | $-1$ | $-5145/4$ | $0$ |
| IX1 | $-(20u+13)^{2}/(196(2u+1)^{2})$ | $-3$ | $294$ | $0$ |
| IX2 | $45(u-1)/49$ | $5$ | $3430/3$ | $1/\sqrt5$ |
| IX2 | $9(u-1)(4u+5)/49$ | $1$ | $-980/3$ | $-1$ |
| IX2 | $9(u+2)^{2}(5u-6)/(49(u-2)^{2})$ | $2$ | $392/3$ | $0$ |

例如 IX2 的前两条分别贡献 $(3430/3)/\sqrt5$ 和 $980/3$，第三条的边界为零，它使被积式的系数满足 (5)。VII1 的第二条在两端均有贡献。把各行代入 (4)、(5)、(7) 即得 (1)。

**怎样找到表中的曲线。** 写 $r=N/G^2$ 并令 $N,G$ 互素。若 $N,N+aG^2,N+bG^2$ 中任一多项式含奇重因子，除 $P$ 的因子外，它也要出现在另一个多项式中。因此三者的无平方因子部分依次只需从 $Pab,Pa(a-b),Pb(a-b)$ 的因子中选，且三者的积与 $P$ 同平方类。给三者各乘一个待定常数和一个多项式平方，比较系数，再线性求解 (5)。本表的三个多项式最高次数不超过六。这个次数只是搜索界，验证表中的证书不依赖搜索的完整性。

## 精确核验

以下代码只依赖 SymPy。键 13、14 对应 IX1、IX2。它对每个有理配方验平方，检查区间内极点和零点，并用精确数验证 (5)、(7)。

```python
from sympy import *
u = Symbol("u")
P = u*(1-u)
rows = {
 1: ((6,2,450,221,28), "2700/7", [
   ("-195/7", "-(32*u**2 + 88*u + 169)**2/(120*u + 169)**2", -1, "0"),
   ("-1170/7", "256*u*(u - 1)*(8*u - 13)**2/(144*u - 169)**2", 1, "-2"),]),
 3: ((5,1,484,560,71), "605*sqrt(7)/3", [
   ("-3850/3", "28*u*(7*u - 25)/625", 7, "-sqrt(7)/7"),
   ("-220/3", "-(2*u**2 + 9*u + 25)**2/(11*u + 25)**2", -1, "0"),]),
 4: ((7,1,2116,3696,445), "1587*sqrt(7)/2", [
   ("-5313", "-5488*u*(5*u + 121)/(14641*(3*u + 4)**2)", 7, "-sqrt(7)/7"),
   ("-506", "-(2*u**2 + 21*u + 121)**2/(23*u + 121)**2", -1, "0"),]),
 5: ((3,-3,-108,56,19), "9*sqrt(7)", [
   ("84", "u - 1", 7, "sqrt(7)/7"),
   ("-12", "-(2*u**2 - 5*u + 4)**2/(3*u - 4)**2", -1, "0"),]),
 6: ((171,-171,-5177196,450296,53323), "113535*sqrt(7)/2", [
   ("-65076", "-(2*u**2 - 89*u + 1936)**2/(87*u - 1936)**2", -1, "0"),
   ("401940", "(u - 1)*(2500*u**2 - 101761*u + 234256)**2/(25600*u**2 - 218647*u + 234256)**2", 7, "sqrt(7)/7"),]),
 13: ((14,1,17,16,3136,4290,367), "5390", [
   ("-5390", "8*u*(2*u - 5)/49", 1, "-1"),
   ("-5145/4", "-(2*u - 13)**2/196", -1, "0"),
   ("294", "-(20*u + 13)**2/(196*(2*u + 1)**2)", -3, "0"),]),
 14: ((2,81,14,81,3136,540,137), "980/3 + 686*sqrt(5)/3", [
   ("3430/3", "45*(u - 1)/49", 5, "sqrt(5)/5"),
   ("-980/3", "9*(u - 1)*(4*u + 5)/49", 1, "-1"),
   ("392/3", "9*(u + 2)**2*(5*u - 6)/(49*(u - 2)**2)", 2, "0"),]),
}
def exact(x):
    return factor(cancel(x))
def zero(x):
    assert simplify(exact(x)) == 0
def root(f):
    c,l = factor_list(f,u)
    assert c>0 and all(e%2==0 for _,e in l)
    return sqrt(c)*prod(v**(e//2) for v,e in l)
def regular(x):
    num,den = exact(x).as_numer_denom()
    assert Poly(den,u).count_roots(0,1)==0
    return Poly(num,u)
for i,(par,W,table) in rows.items():
    M,A,B = par[-3:]
    if i<10:
        v,w = par[:2]
        D = v*v-4*w
        R = sqrt(Rational(M,M-4*D))
        s = 4*u/(M-4*D)
        a,b = S.One,1-16*w*s*(1+D*s)
        C,L,N = B+A*(R**2-1)/2,0,-A*R**2*u*b.diff(u)
    else:
        v,w,V,H = par[:4]
        t = V+2*sqrt(H)*(2*u-1)
        a,b = [1-4*t*(v+j*sqrt(w))/M for j in (-2,2)]
        R,C,L,N = 1,B,A*(1-a),A*(1-b)
    for g in (a,b):
        assert regular(g).count_roots(0,1)==0 and g.subs(u,0)>0
    j1,j2,total = 0,0,0
    for m,r,d,fl in table:
        m,r,fl = map(sympify,(m,r,fl))
        p,q = exact(-r*(a+r)*(b+r)/(P*d)).as_numer_denom()
        if q.subs(u,0)<0: p,q = -p,-q
        h = root(p)/root(q)
        h *= sign(h.as_leading_term(u).subs(u,1))
        zero(r*(r+a)*(r+b)+d*P*h**2)
        regular(h)
        ends = [e for e in (0,1) if r.subs(u,e)==0]
        assert regular(r).count_roots(0,1)==len(ends)
        assert r.subs(u,S.Half)<0
        flux = 0
        for e in ends:
            v = exact(-r/P).subs(u,e)
            assert v>0
            flux += (2*e-1)*h.subs(u,e)/sqrt(v*(a*b).subs(u,e))
        zero(flux-fl)
        total += m*flux
        def J(g):
            return exact(P*m*h*(g.diff(u)-g*r.diff(u)/r)/(g+r))
        j1 += J(a)
        j2 += J(b)
    k = exact((a*(N-j2)-b*(L-j1))/(P*(b*a.diff(u)-a*b.diff(u))))
    c = exact((L-j1+P*k*a.diff(u))/a)
    regular(k)
    regular(c)
    zero(-P*k*b.diff(u)+j2+b*c-N)
    zero(P.diff(u)*k+2*P*k.diff(u)-c-2*C)
    zero(R*total-sympify(W))
    print(i, simplify(R*total))
```
