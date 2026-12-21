# 孙智伟 VIII3、VIII4 的配平方证明

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[原文猜想 3.6，第 31 页](https://www.aimspress.com/aimspress-data/era/2020/3/PDF/1935-9179_2020_3_1273.pdf#page=31) 中的 VIII1 和 VIII2 已见[前稿](sun_mixed_45_zh.md)。这里补全另外两式。记 $T_n(b,c)=[X^n](X^2+bX+c)^n$。

$$
\sum_{n\ge0}\frac{840n+197}{(-2430)^n}T_n(8,1)T_n(5,-5)^2
=\frac{189\sqrt{15}}{2\pi},\tag{VIII3}
$$
$$
\sum_{n\ge0}\frac{39480n+7321}{(-29700)^n}T_n(14,1)T_n(11,-11)^2
=\frac{6795\sqrt5}{\pi}.\tag{VIII4}
$$

## 两条级数共用的积分

依次取 $(a,b,M,A,B)=(8,5,-2430,840,197)$ 和 $(14,11,-29700,39480,7321)$，令 $G(z)=\sum_{n\ge0}T_n(a,1)T_n(b,-b)^2z^n$，$D=b^2+4b$。由角平均 $T_n(b,c)=\langle(b+2\sqrt c\cos\theta)^n\rangle$，两式的几何上界因子 $(a+2)D/|M|$ 分别为 $5/27,4/45$。

对 $T_n(b,-b)^2$ 先求和再积去一角，利用[混合三项式稿](sun_viii_five_zh.md)式 (6) 得
$$
\sum_{n\ge0}T_n(b,-b)^2 y^n=\frac1{\pi(1-Dy)}
\int_0^\infty \frac{dx}{\sqrt{x(x+1)(x+1+16by/(1-Dy)^2)}}.
$$
令 $t_0=a-2,\ t_1=a+2$。在外层角平均中取 $y=zt$，再令 $s=zt/(1-Dzt)=(1-u)s_0+us_1$，其中 $s_i=zt_i/(1-Dzt_i)$。写
$$
P=u(1-u),\quad R=\big[(1-Dzt_0)(1-Dzt_1)\big]^{-1/2},
\quad L=1+16bs(1+Ds),\quad Z=\sqrt{Px(x+1)(x+L)}.
$$
则 $G(z)=R\pi^{-2}\int_0^1\int_0^\infty dx\,du/Z$。以下均在 $z=1/M$ 处计算。设 $\theta=z\partial_z$，$E=-\theta L$，则所求为
$$
S=\frac{R}{\pi^2}\int_0^1\int_0^\infty
\left(B+A\theta\log R+\frac{AE}{2(x+L)}\right)\frac{dx\,du}{Z}.
\tag{1}
$$
从 $0$ 到 $1/M$，$1-Dzt$ 和 $L$ 有正下界，故可作上述延拓与微分。代入给出

| 式号 | $h$ | $R$ | $B+A\theta\log R$ | $E$ |
|---|---|---|---|---|
| VIII3 | $1/4$ | $9\sqrt{15}/40$ | $715/8$ | $(64-9u)(119u+256)/128000$ |
| VIII4 | $1/7$ | $15\sqrt3/28$ | $125323/28$ | $(343-15u)(671u+2401)/15059072$ |

两行都有 $L=1-4h^2(1-h^2u)(1+h(h+2)u)/(1+h)^2$。

## 配方

设 $r(1+r)(L+r)=-\delta PH^2$。写
$$
\begin{aligned}
\beta&=\frac{PHr'}{r(1+r)},&
2C&=P'K+2PK'-\beta,\\
J&=-PKL'+\frac{PHL'+\beta L(L-1)}{L+r}.
\end{aligned}
$$
对配方求导，消去 $H'$。把下式左端乘 $Z$，作为 $x$ 的有理函数看。在 $x=r$ 处二阶项由 $PHr'=\beta r(1+r)$ 抵消，一阶项由配方的导数抵消。在 $x=-L$ 处的留数为 $J/2$，无穷远极限为 $C$，故有
$$
\partial_u\left[\frac PZ\left(K+\frac H{x-r}\right)\right]
+\partial_x\left[\frac{\beta x(x+1)}{(x-r)Z}\right]
=\frac1Z\left(C+\frac{J}{2(x+L)}\right).
\tag{2}
$$

先取两条通用曲线。令 $v=1-h^2u,\ w=1+h(h+2)u,\ y=1-2h^2u,\ d=1-h+2hu,\ f=d-2h^2(1+h)u$。直接展开可核对

$$
\begin{array}{c|cccc}
 j&r_j&H_j&K_j&\delta_j\\\hline
1&-y^2&4vy&-2&-h^4/(1+h)^2\\
2&-f^2/d^2&4w(y-h)f/d^3&-2(1+h)/d&-h^4(1-h)/(1+h).
\end{array}
$$

第三条曲线要在右端 $u=1$ 碰到 $x=0$。写 $r_3=N/G^2$，使 $N$ 含有因子 $u-1$，并要求 $N+G^2$ 与 $N+LG^2$ 除去 $1-L$ 和 $L$ 的相应因子后成为平方。具体地，在[前稿](sun_viii_five_zh.md)式 (16) 中，两行均取 $J=w$，依次取 $Q=L/L(0)$ 和 $Q=1$，只需一次分母 $G$。所得配方如下。

对 VIII3 令 $d_3=3u-8,\ F=9u^2-128u+1344$。取
$$
\begin{aligned}
r_3&=\frac{(u-1)F}{25d_3^2},&
H_3&=-\frac{(u+4)(9u+16)F}{1225d_3^3},\\
K_3&=-\frac{9u+296}{98d_3},&
\delta_3&=\frac{2401}{1600}.
\end{aligned}
$$
对 VIII4 令 $d_3=25u-49$。取
$$
\begin{aligned}
r_3&=\frac{15(u-1)(5u-49)^2}{16d_3^2},&
K_3&=\frac{3(25u-2793)}{517d_3},\\
H_3&=\frac{3(5u-49)(5u+7)(15u+49)(25u+539)}{4136d_3^3},&
\delta_3&=\frac{1336445}{460992}.
\end{aligned}
$$

分别代入 (2)。两行的 $C_1=C_2=1$，$C_3$ 依次为 $37/196,171/1034$。以下乘数满足 $\sum_jm_j C_j=B+A\theta\log R$ 及 $\sum_jm_j J_j=AE$，后式只需比较 $1,u,u^2$ 三个系数。

| 式号 | $m_1$ | $m_2$ | $m_3$ | $1/\sqrt{\delta_3}$ |
|---|---:|---:|---:|---:|
| VIII3 | $2$ | $-39/4$ | $1029/2$ | $40/49$ |
| VIII4 | $35/2$ | $-1068/7$ | $390335/14$ | $392\sqrt{15}/2585$ |

## 边界

三个 $r_j$ 都在开区间为负，$H_j,K_j,\beta_j$ 约分后在闭区间有界。先限制 $\epsilon\le u\le 1-\epsilon$，沿 $x$ 积分时第二项在 $0,\infty$ 的边界均为零。第一项的 $K$ 部分趋于零，$r_1,r_2$ 两端均非零，其余项也趋于零。唯一贡献来自 $r_3(1)=0$。写 $a_*=-r_3>0$，令 $x=a_*t$，得
$$
\int_0^\infty\frac{PH_3}{Z(x-r_3)}\,dx
=H_3\sqrt{\frac P{a_*}}
\int_0^\infty\frac{dt}{(1+t)\sqrt{t(1+a_*t)(L+a_*t)}}
\ \longrightarrow\ \frac{\pi}{\sqrt{\delta_3}},
$$
这里利用 $H_3(1)>0$、配方及可积控制函数 $\text{const}/((1+t)\sqrt t)$。于是 (1) 等于 $Rm_3/(\pi\sqrt{\delta_3})$，代入表中两行即得 VIII3 和 VIII4。


## 复算两组配方

以下代码用 SymPy 检查两行的平方恒等式、导数、零点和边界常数。计算在有理数和二次根式上进行。

```python
import sympy as S
u,z=S.symbols('u z')
Q,d,f=S.Rational,S.diff,S.factor
P=u*(1-u)
for i,(a,b,M,A,B,h,mu,target) in enumerate((
(8,5,-2430,840,197,Q(1,4),(2,-Q(39,4),Q(1029,2)),189*S.sqrt(15)/2),
(14,11,-29700,39480,7321,Q(1,7),(Q(35,2),-Q(1068,7),Q(390335,14)),6795*S.sqrt(5)))):
    D=b*b+4*b
    l,r=a-2,a+2
    s=(1-u)*z*l/(1-D*z*l)+u*z*r/(1-D*z*r)
    L0=1+16*b*s*(1+D*s)
    R0=((1-D*z*l)*(1-D*z*r))**(-Q(1,2))
    val=lambda y:f(y.subs(z,1/S.Integer(M)))
    L,E,R,C=val(L0),val(-z*d(L0,z)),val(R0),val(B+A*z*d(R0,z)/R0)
    v,w,y,g=1-h*h*u,1+h*(h+2)*u,1-2*h*h*u,1-h+2*h*u
    assert f(L-1+4*h**2*v*w/(1+h)**2)==0
    j=g-2*h*h*(1+h)*u
    rr=[(-y**2,4*v*y,-2,-h**4/(1+h)**2),
        (-j**2/g**2,4*w*(y-h)*j/g**3,-2*(1+h)/g,-h**4*(1-h)/(1+h))]
    if not i:
        g,F=3*u-8,9*u**2-128*u+1344
        rr.append(((u-1)*F/(25*g**2),-(u+4)*(9*u+16)*F/(1225*g**3),
                   -(9*u+296)/(98*g),Q(2401,1600)))
    else:
        g=25*u-49
        rr.append((15*(u-1)*(5*u-49)**2/(16*g**2),
                   3*(5*u-49)*(5*u+7)*(15*u+49)*(25*u+539)/(4136*g**3),
                   3*(25*u-2793)/(517*g),Q(1336445,460992)))
    def nz(q):return not S.Poly(q,u).count_roots(0,1)
    assert nz(L) and L.subs(u,0)>0
    for k,(m,(r,H,K,delta)) in enumerate(zip(mu,rr)):
        assert not f(r*(1+r)*(L+r)+delta*P*H**2)
        beta=f(P*H*d(r,u)/(r*(1+r)))
        c=f((d(P,u)*K+2*P*d(K,u)-beta)/2)
        j=f(-P*K*d(L,u)+(P*H*d(L,u)+beta*L*(L-1))/(L+r))
        assert c==[1,1,[Q(37,196),Q(171,1034)][i]][k]
        assert S.degree(j,u)<=2
        assert all(nz(f(q).as_numer_denom()[1]) for q in [beta,r,H,K])
        assert nz(f(r/((1-u) if k==2 else 1)).as_numer_denom()[0])
        assert r.subs(u,0)<0
        assert not f(2*P*d(H,u)-(P*(d(r,u)/r+d(r,u)/(r+1)+(d(r,u)+d(L,u))/(r+L))-d(P,u))*H)
        C-=m*c
        E-=m*j/A
    assert C==0 and not f(E) and H.subs(u,1)>0
    assert S.simplify(R*m/S.sqrt(delta)-target)==0
    print('VIII'+str(i+3),'OK')
```
