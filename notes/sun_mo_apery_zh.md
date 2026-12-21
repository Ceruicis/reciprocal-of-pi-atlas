# 孙智伟在 MathOverflow 提出的两条 Apéry 数级数

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[原帖 495096](https://mathoverflow.net/questions/495096/new-irrational-series-for-1-pi-involving-ap%C3%A9ry-numbers)取
$$
A_n=\sum_{k=0}^n\binom nk^2\binom{n+k}k^2 .
$$
所问两式均成立，
$$
\boxed{\begin{aligned}
\sum_{n\ge0}\frac{(-1)^n(6\sqrt{11}(2n+1)-13)A_n}{(199+60\sqrt{11})^n}
&=\frac{10+3\sqrt{11}}{\pi},\\
\sum_{n\ge0}\frac{(-1)^n(38\sqrt3(2n+1)-49)A_n}{(1351+780\sqrt3)^n}
&=\frac{26+15\sqrt3}{\pi}.
\end{aligned}}
$$
这里先把 Apéry 母函数写成超几何周期的平方，再使用[无理参数稿的椭圆曲线配平方](sun_irrational_zh.md)。两条映射的参数 $N$ 分别为 $33,57$。

## 母函数变换

令 $G(t)=\sum A_nt^n$，
$$
H(z)={}_3F_2(1/3,1/2,2/3;1,1;z),\quad
t=\frac{j(1-8j)}{1+j},\quad
z=\frac{108j^2(1+j)^2(1-8j)}{(1-2j)^6},\quad
P=\frac{1+j}{(1-2j)^2}.
$$
有
$$
G(t)=P H(z).\tag{1}
$$
这一代换可从 [Zudilin 文末的 Apéry 与 Domb 母函数变换](https://arxiv.org/pdf/1210.2493)取 $j=v(1-2v)$ 得到，下面独立验证。

记 $\theta=t\partial_t,\ \delta=z\partial_z$。级数满足
$$
[\theta^3-t(2\theta+1)(17\theta^2+17\theta+5)+t^2(\theta+1)^3]G=0,
\qquad
\delta^3H=z(\delta+1/3)(\delta+1/2)(\delta+2/3)H.
$$
第一式的系数递推可直接相消。对 $n\ge2$，设 $B(n,k)=\binom nk^2\binom{n+k}k^2$，则
$$
\begin{aligned}
&n^3 B(n,k)-(2n-1)(17n^2-17n+5)B(n-1,k)+(n-1)^3B(n-2,k)\\
&=\Delta_k\left(B(n,k)
\frac{4k^4(2n-1)(2k^2-3k-4n^2+4n)}{(n+k)^2(n+k-1)^2}\right).
\end{aligned}
$$
从 $k=0$ 到 $n$ 求和，边界均为零。$A_0=1,\ A_1=5$。在右边 $P H(z)$ 上施行第一式的算子，并用第二式消掉 $\delta^3 H$，所得三项系数均为零，具体计算见文末。因为 $t'(0)=1$ 且原点幂级数由常数项唯一确定，(1) 成立。以下两点在 $-1/100<j<0$，沿零点至所取 $j$ 的线段，两边均解析。例如 $A_n\le64^n$ 可由 $\sum_k\binom nk^2\le4^n,\ \binom{n+k}k\le4^n$ 得出。

## 代入并配平方

将两条原式分别写为 $(A\theta+B)G(t)=\Lambda/\pi$。取
$$
j=\frac{1-t-\sqrt{1-34t+t^2}}{16},\quad
a=A P\frac{tz'}{zt'},\quad c=BP+A\frac{tP'}{t'},
$$
撇号为 $j$ 导数。则左边就是 $(a\delta+c)H(z)$。两行都有 $a>0$，并且

| 行 | $t$ | $z$ | $c/a$ | $N=9a^2/[4(1-z)\Lambda^2]$ |
|---|---|---|---|---:|
| 1 | $-199+60\sqrt{11}$ | $(225\sqrt3-388)/2662$ | $(43-9\sqrt3)/330$ | 33 |
| 2 | $-1351+780\sqrt3$ | $(3913\sqrt{19}-17044)/843750$ | $(931-73\sqrt{19})/9690$ | 57 |

对上表两行，以 $s=3,\ b=1$ 代入[椭圆曲线证书 (2)–(3)](sun_irrational_zh.md)，核验得
$$
(\delta+c/a)H(z)=\frac{3}{2\pi\sqrt{N(1-z)}}.
$$
两边乘 $a$ 即得原式。

## 符号核验

从本目录运行。仅调用[椭圆曲线核验稿](sun_irrational_check_zh.md)的有理运算、平方证书和整数区间判别。

```python
from pathlib import Path
source=Path('sun_irrational_check_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1]
exec(source[:source.index("def report(")])
n,k,j=S.symbols("n k j")
p=4*(2*n-1)*(2*k**2-3*k-4*n**2+4*n)
s=(2*n-1)*(17*n*n-17*n+5)
assert S.expand(n**3*(n+k)**2*(n+k-1)**2-s*(n-k)**2*(n+k-1)**2+
    (n-1)**3*(n-k)**2*(n-k-1)**2-(n-k)**2*(n+k-1)**2*p.subs(k,k+1)+k**4*p)==0
t=j*(1-8*j)/(1+j)
P=(1+j)/(1-2*j)**2
Qz=108*j**2*(1+j)**2*(1-8*j)/(1-2*j)**6
def op(v):
    a,b,c=v
    h=c*Qz/(1-Qz)
    w=[h/9,a+13*h/18,b+3*h/2]
    return [S.factor(t/t.diff(j)*(u.diff(j)+Qz.diff(j)/Qz*y)) for u,y in zip(v,w)]
v0=[P,S.Integer(0),S.Integer(0)];v1=op(v0);v2=op(v1);v3=op(v2)
for a,b,c,e in zip(v0,v1,v2,v3):
    assert S.cancel(e-t*(34*e+51*c+27*b+5*a)+t**2*(e+3*c+3*b+a))==0
def check(y,A,B,L,z0,b0,d,disc):
    J=(1-y-S.sqrtdenest(r(1-34*y+y*y)))/16
    assert -T(1,100)<J<0
    def val(expr):
        a,b=S.cancel(expr).as_numer_denom()
        return S.expand(S.radsimp(S.expand(a.subs(j,J))/S.expand(b.subs(j,J))))
    u=A*t*Qz.diff(j)/(t.diff(j)*Qz)*P
    v=B*P+A*t*P.diff(j)/t.diff(j)
    assert val(t)==y and val(Qz)==z0 and val(v/u)==b0
    assert val(u)>0 and val(9*u**2/(4*L**2*(1-Qz)))==disc
    row=(3,108/z0,1,b0,3/(2*r(disc*(1-z0))))
    isolate(row)
    assert kernel(row,d)[:2]==(disc,1)
    print('OK',disc)
check(-199+60*r(11),12*r(11),6*r(11)-13,10+3*r(11),
      (225*r(3)-388)/2662,(43-9*r(3))/330,3,33)
check(-1351+780*r(3),76*r(3),38*r(3)-49,26+15*r(3),
      (3913*r(19)-17044)/843750,(931-73*r(19))/9690,19,57)

```
