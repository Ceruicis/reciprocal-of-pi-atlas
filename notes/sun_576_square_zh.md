# 早期 (6.14) 与高次猜想 8.6 共用两条曲线

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

原式分别见[早期清单](https://arxiv.org/pdf/1102.5649v47)和[高次权重稿猜想 8.6](https://arxiv.org/pdf/2110.03651)。基准核和求值写成
$$
C_n=\binom{2n}n,\qquad
c_n=\sum_{k=0}^n5^k\frac{C_k^2 C_{n-k}^2}{\binom nk},
\qquad
\sum_{n\ge0}\frac{C_n c_n}{576^n}W(n)=\frac{m_1-m_2/\sqrt2}{\pi}.
$$

表中 $W(n)=h(n)(An^2+Bn+D)$，下五行与猜想 8.6 顺序一致。

| 式 | $h(n)$ | $A$ | $B$ | $D$ | $m_1$ | $m_2$ |
|---|---|---:|---:|---:|---:|---:|
| 6.14 | $1$ | 0 | 28 | 5 | 18 | −18 |
| 8.6a | $n$ | 68992 | −129336 | −9691 | 28242 | −42579 |
| 8.6b | $n^2$ | 60781952 | −396958056 | 220310929 | −74686698 | $193670109/2$ |
| 8.6c | $n^2+1$ | 25180969856 | −118523107336 | −20012768875 | −84185864712 | $167633955909/2$ |
| 8.6d | $n^3$ | 197398592384 | −1384797901272 | 855551417353 | $-34265466450/7$ | $-1065581659773/28$ |
| 8.6e | $n^4$ | 5366018489638016 | −50377737067775448 | 54028245883253707 | $3099204774828846/7$ | $-127562596302121587/56$ |

取独立的 $u,v$，各服从 $du/(\pi\sqrt{u(1-u)})$。两次用
$\mathbb E[u^k(1-u)^{n-k}]=C_kC_{n-k}/(4^n\binom nk)$ 得
$$
G(z)=\sum_{n\ge0}\frac{C_n c_n}{576^n}z^n
=\mathbb E\left(1-\frac z9[5uv+(1-u)(1-v)]\right)^{-1/2}.
$$
中括号介于 0 与 5，故 $z=1$ 有解析邻域。固定 $u$，先积分 $v$，便得到[变体稿 (9)](sun_primed_S_zh.md) 的积分，取
$$
a=1-z(1-u)/9,\qquad b=1-5zu/9,\qquad R=1,\qquad w=1-b/a .
$$
在 $z=1$，令 $P=u(1-u)$。这两条配方满足 $r(r+a)(r+b)=-\delta P H^2$。
$$
\begin{aligned}
r_1&=(u-1)(u+8)/9,&
H_1&=(u+1)(u+8)/27,&\delta_1&=1,\\
r_2&=-\frac{8(u-1)(5u-9)}{9(2u-3)^2},&
H_2&=\frac{2(5-2u)(1-2u)(9-5u)}{27(3-2u)^3},&\delta_2&=2.
\end{aligned}
$$
两条曲线在开区间均为负，只在 $u=1$ 接触积分域。$H_1(1)>0$，$H_2(1)<0$，所以[配平方引理](sun_vii_ix_complete_zh.md)给出的边界贡献依次为 $1,-1/\sqrt2$。

最后用变体稿 (10) 的两个向量 $v_1,v_2$，将 $W(z\partial_z)G$ 的被积式减去 $m_1v_1+m_2v_2$。六次相减所得均为关于 $u$ 的全导数，按该稿的端点论证积分为零。下面给出这一步的有限代数核验，解线性方程时同时求出 $m_1,m_2$ 和原函数的有理系数，比较全部多项式系数。运行位置为本目录。所用工具函数逐字取自[计算附录](sun_primed_S_check_zh.md)。负标签 $-2$ 表示 $n^2+1$。

```python
from pathlib import Path
s=Path('sun_primed_S_check_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1].split(chr(96)*3)[0]
exec(s[:s.index('from sympy import Rational')]+'\nfrom sympy import Rational as T,sqrt,sympify as sp,factor as f,simplify as simp\n'+s[s.index('def roots(z):'):s.index('def verify(k')])
polys=[
(1,68992,-129336,-9691,'27*(2092+1577*sqrt(2))/2'),
(2,60781952,-396958056,220310929,'-81*(3688232+2390989*sqrt(2))/4'),
(-2,25180969856,-118523107336,-20012768875,'-9*(37415939872+18625995101*sqrt(2))/4'),
(3,197398592384,-1384797901272,855551417353,'243*(4385109711*sqrt(2)-1128081200)/56'),
(4,5366018489638016,-50377737067775448,54028245883253707,'243*(204062865832352+524948955975809*sqrt(2))/112')]
def sc(a,b,rs,plist,full=False):
    d=6
    z=F(1/a-1);x0=F(1-b/a)
    wk=[x0]+[x0*(z+1)*z**(i-1) for i in range(1,d+1)]
    pr=half(z,d)
    mm=moments(wk,pr,d)
    ys=[];fl=[];rseq=[]
    for r in rs:
        c=rv(a,b,r)
        if c is None:continue
        ys.append(c[0]);fl.append(c[1]);rseq.append(r)
    T0=[]
    for j,x,y,g,w in plist:
        tmp=add(*(mul(r,mm[abs(j)+i]) for i,r in enumerate([g,y,x])))
        if j<0:tmp=add(tmp,*(mul(r,mm[i]) for i,r in enumerate([g,y,x])))
        T0.append(tmp)
    out=reducevecs(F(a),wk[0],ys,T0,extra=3)
    for t,(j,x,y,g,w) in zip(out,plist):
        assert t is not None
        v=S.simplify(sum(T(str(m))*g0 for m,g0 in zip(t,fl)))
        chk=S.simplify(v-S.sympify(w))
        assert chk == 0
        print(j,t)
    return rseq,fl,out
def getsc():
    a=1-(1-u)/9;b=1-5*u/9
    rs=[(u-1)*(u+8)/9,-8*(u-1)*(5*u-9)/(9*(2*u-3)**2)]
    rseq,fl,out=sc(a,b,rs,[(0,0,28,5,'9*(2+sqrt(2))')]+polys,True)
    assert fl==[1,-sqrt(2)/2]
getsc()

```

## 同分母的另一条

[2020 年另一篇文章的猜想 5.4，式 (5.8)](https://arxiv.org/pdf/2009.04379#page=18) 将 $5^k$ 换为 $(-25/16)^k$，记所得系数为 $\widetilde c_n$。此时
$$
\sum_{n\ge0}(182n+31)\frac{C_n\widetilde c_n}{576^n}=\frac{189}{2\pi}.
$$
上述积分中改用 $b=1+25zu/144$ 即可。取 $H$ 的符号仍为 $u=0$ 右侧正，三条配方如下。

| $r$ | $\delta$ | 乘数 | $\Phi$ |
|---|---:|---:|---:|
| $-(25u^2+44u+48)^2/(144(5u+4)^2)$ | $-1$ | $-18$ | 0 |
| $-(u+12)^2/144$ | $-1$ | $-54$ | 0 |
| $-u(u+8)(25u+144)/(9(5u+8)^2)$ | $1$ | $-189/2$ | $-1$ |

前两条的 $\delta$ 为负。它们始终与积分域分离，只需用配方的对数导数，完全不必对负数开平方。第三条仅在 $u=0$ 接触。于是 $\sum m\Phi=189/2$。将下段接在上段之后即可复算。

```python
a=(8+u)/9
b=1+25*u/144
rs=[-(25*u**2+44*u+48)**2/(144*(5*u+4)**2),
    -(u+12)**2/144,-u*(u+8)*(25*u+144)/(9*(5*u+8)**2)]
_,fl,out=sc(a,b,rs,[(0,0,182,31,'189/2')])
assert fl==[0,0,-1] and out[0]==[-18,-54,Q(-189,2)]
```
