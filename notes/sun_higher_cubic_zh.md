# 同一对配平方曲线给出高次权重

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

本页证明[孙智伟高次稿](https://arxiv.org/pdf/2110.03651)猜想 8.1(i)、8.4(ii)–(iii) 的九条 $1/\pi$ 级数。三个例子都可从一次权重出发。保留两条配平方曲线，把高次导数化到两个周期上，改变的只有两条曲线前的有理系数。结尾附有完整的有理函数核验。

## 从配平方到边界

以下记
$$
P=(u-l)(h-u),\quad D(x)=x^3+ax^2+bx+c,\quad
\Pi=\mathcal I(1),\quad\Omega=\mathcal I(x).
$$
$\mathcal I(g)$ 表示沿指定路径对 $g(x)\,dx/\sqrt{\pm D}$ 积分并作归一化。实割线积分等于双层面上相应闭路积分的一半。$\Omega$ 在无穷远取同一闭路的周期，即实积分的有限部。用无穷远参数 $x^{-1/2}$ 展开，只有二阶极点，留数为零。这样就可以略去关于 $x$ 的全微分。

把 $J=h_3x^3+jx^2+kx+t$ 归约为一行 $[J]=(p,q)$，使
$$
\mathcal I(-J/(2D))=p\Pi+q\Omega .
$$
一种直接的算法是比较
$$
J+2D(p+qx)+2DV_x-VD_x=0,\quad
V=v+(2p-2aq+h_3)x-2qx^2.
\tag{1}
$$
剩下三个系数给出三个线性方程。两行 $[D_u],[xD_u]$ 组成矩阵 $C$，因而 $\mathbf Y' = C\mathbf Y$，$\mathbf Y=(\Pi,\Omega)^{\mathsf T}$。

若 $D(r)=\delta PH^2$，则
$$
I_r=\sqrt P H\,\mathcal I\left(\frac1{x-r}\right),\qquad
\sqrt P I_r'=v_r\mathbf Y,\qquad
v_r=\left[\frac{PH}{x-r}\left(D_u+r'D_x-\frac{D(r)'}{D(r)}D\right)\right].
\tag{2}
$$
其中 $D(r)'$ 是全导数。对 $I_r$ 求导，再加上关于 $x$ 的全微分 $r'\sqrt P H\,d_x((x-r)^{-1}/\sqrt{\pm D})$ 即得，括号里的分子在 $x=r$ 处为零。

将目标和写成
$$
\frac{R}{\pi}\int_l^h W\mathbf Y\,\frac{du}{\sqrt P}.
$$
下方核验逐行在有理函数域中找出行向量 $B$，并代回验证
$$
W=m_1v_{r_1}+m_2v_{r_2}+B'+BC-\frac{P'}{2P}B.
\tag{3}
$$
故积分原函数为 $m_1 I_{r_1}+m_2 I_{r_2}+B\mathbf Y/\sqrt P$。程序也检查 $B$ 在闭区间无极点。下例的周期在端点解析，$B\mathbf Y/\sqrt P$ 的展开只含半整数幂，无常数项。因被积函数可积，发散项自动相消。内点出现重根时，若路径避开重根，公式由连续性连接。于是记 $\phi_i$ 为 $I_{r_i}$ 两端常数项之差再减去内部跳跃之和，结果就是
$$
\boxed{\displaystyle \sum_{n\ge0}\frac{U_n L(n)}{M^n}=\frac{\Lambda}{\pi},
\qquad\Lambda=R(m_1\phi_1+m_2\phi_2).}
\tag{4}
$$

后两例的 $\mathcal I(g)=\pi^{-1}\int_0^\infty g(x)\,dx/\sqrt{D(x)}$，$D(0)=0$ 且 $D_x(0)>0$，两条 $r$ 都为负。若 $r\to0^-$，端点常数为 $\operatorname{sgn}(H)/\sqrt{-\delta}$，可由 $x=(-r)y$ 及 $\int_0^\infty y^{-1/2}dy/(1+y)=\pi$ 得到。若 $r\to-\infty$，先从 $(x-r)^{-1}$ 减去 $(-r)^{-1}$。减去的周期项只含半整数幂，余项用同一代换给出 $-\operatorname{sgn}(H)/\sqrt{-\delta}$。两次取极限可分别在原点和无穷远分段，用 $D(x)\asymp x(1+x)^2$ 控制。有限负值的常数项为零。

## Apéry 数乘三项式系数

记 $T_n(b,c)=[x^n](x^2+bx+c)^n$。这里
$$
U_n=T_n(52,1)\sum_{k=0}^n\binom nk^2\binom{n+k}k,\qquad M=900.
$$
取[原配方](sun_apery_beta_zh.md)中的圆周及平方根，$l=1/18,\ h=3/50,\ R=1$，
$$
4D=((1+u)x+u)^2+4x^2(x+u),\qquad
\mathcal I(g)=\frac1{2\pi i}\oint_{|x+u|=u}\frac{g\,dx}{\sqrt{4D}}.
$$
原稿的常数项计算直接给出 $W\mathbf Y=L(u\,d/du)\Pi$。取
$$
\begin{aligned}
r_1&=-1/16,&H_1&=-15/16,\\
r_2&=-\frac{3125u^3-625u^2+43u-1}{18u-1},&
H_2&=\frac{(50u-3)(49375u^4-13550u^3+1374u^2-61u+1)}{30(18u-1)P}.
\end{aligned}
$$
两条平方类 $\delta$ 为 $-1/4,1/4$。第一条不穿圆，第二条从 $x=0$ 进圆一次。按原稿的留数计算，$I_{r_2}$ 跳跃 $+1$，两端均无常数项。因此 $(\phi_1,\phi_2)=(0,-1)$。

表内 $L(n)=E(n)(an^2+bn+c)$。已知一次权重 $145n+9$ 的 $(m_1,m_2)=(225,-285)$。下表五个结果全由 $\Lambda=-m_2$ 读出。

| $E$ | $(a,b,c)$ | $m_1$ | $m_2$ |
|---|---|---:|---:|
| $n$ | $(31642625,-170395425,-234814102)$ | $-442842300$ | $498507105$ |
| $n^2$ | $(4936966494550,-65077136905125,134224328497289)$ | $-25904789942040$ | $64232846618769$ |
| $n^3$ | $(2822066506655501225,-45445823379495456435,134916193886322618984)$ | $-9614826635640897060$ | $1002142163415074991$ |
| $n^2+1$ | $(71236503338400,-613367241395375,111921391484847)$ | $-2133179078398245$ | $2512943751517782$ |
| $n^2-1$ | $(40085552483775,-295218039299125,-125724302470098)$ | $-330521181487020$ | $213755454707472$ |

## Zagier 数乘三项式系数

取
$$
U_n=T_n(1,1)\sum_{k=0}^n\binom nk\binom{2k}k\binom{2n-2k}{n-k},\qquad M=32.
$$
由[原配方的母函数 (1)](sun_zagier_zh.md)，置 $t=1+2\cos\theta,\ u=t/(8-t)$，可得
$$
D=x(x+1)(x+1-u^2),\quad l=-1/9,\quad h=3/5,\quad R=8/(3\sqrt5).
$$
原母函数为 $(1+u)\Pi$，所以 $W\mathbf Y=L(u+u(1+u)\,d/du)\Pi$。其中零阶项 $u$ 来自对 $1+u$ 求导。
$$
\begin{array}{c|c|c}
r & H & \delta\\\hline
5(u+1)(5u-3)/16 & 15(u+1)(5u+1)/64&-1\\
-16(u-1)(5u-3)/(9u-7)^2 & 12(u-1)(u+1)(3u-1)/(9u-7)^3&-5
\end{array}
$$
两条曲线均在右端接触 $x=0$，此时 $H=3/2$。故 $(\phi_1,\phi_2)=(1,1/\sqrt5)$。

| $L(n)$ | $(m_1,m_2)$ | $\Lambda$ |
|---|---|---|
| $5n+1$ | $(5,10)$ | $8(2+\sqrt5)/3$ |
| $n(21n^2-109n-26)$ | $(259/25,10)$ | $8(250+259\sqrt5)/375$ |
| $n^2(1170n^2-14621n+19673)$ | $(-264869/25,-22550)$ | $-88(51250+24079\sqrt5)/375$ |
| $n^3(885285n^2-14121391n+29366404)$ | $(9733557/25,2574774)$ | $8(21456450+3244519\sqrt5)/125$ |

## 两个三项式系数的二项卷积

令
$$
U_n=S_n(1,25)=\sum_{k=0}^n\binom nk^2T_k(1,25)T_{n-k}(1,25),\qquad M=-100.
$$
取独立的 $v,w$ 各为 $1+10\cos\theta$，角在 $[0,\pi]$ 均匀分布。用二项式定理取常数项，$t=-z/100$，有
$$
\sum_{n\ge0}U_n t^n=\mathbb E\left[((1-t(v+w))^2-4t^2vw)^{-1/2}\right].
$$
$|U_n|\le44^n$ 保证可在 $z=1$ 邻域内逐项求导。令 $w=-9+20u,\ v=(11-9s)/(1+s)$。将根号内的式子乘 $(1+s)^2$，记作 $As^2+B_0s+C_0$。角测度分别为 $du/(\pi\sqrt{u(1-u)})$ 和 $ds/(\pi\sqrt{s}(1+s))$。再令 $x=25As$，便得 $l=0,\ h=1,\ R=5$，
$$
D=x^3+25B_0x^2+625AC_0x,\qquad W\mathbf Y=L(z\,d/dz)\Pi\big|_{z=1}.
$$
这里对两个周期用 (1) 同时作 $z$ 方向的递推，最后取 $z=1$，此时
$$
D=x\big[x^2+2(u^2+9u+21)x+(u+2)(u+8)(u^2+8u+27)\big].
$$
下列两组都有 $D(r)=-PH^2$。
$$
\begin{aligned}
r_1&=9(u-1)(u+2),&H_1&=6(u+2)(5u+4),\\
r_2&=\frac{(u-3)^2(u+8)}{4(u-1)},&
H_2&=\frac{(u-3)(u+8)(5u^2+14u-7)}{8(u-1)^2}.
\end{aligned}
$$
右端 $r_1\to0^-$，$r_2\to-\infty$，$H_1>0,\ H_2<0$ 在该端附近成立。左端均无接触，故 $(\phi_1,\phi_2)=(1,1)$。权重 $3n+1$ 对应 $(1/2,1/8)$，给出 $25/(8\pi)$。改用五次权重时，(3) 的两个系数为 $-7831350157/3888$ 和 $-7744175911/4096$。由 (4) 得
$$
\boxed{\displaystyle\sum_{n\ge0}\frac{n^3(148778208n^2-813461721n+717359335)}{(-100)^n}S_n(1,25)
=-\frac{19433301932825}{995328\pi}.}
$$

## 精确核验

在本目录运行。依赖 Python 3.10 以上版本、SymPy、python-flint 及同目录的 [$F_n$ 核验稿](sun_F_check_zh.md)和[有理函数工具](sun_primed_S_check_zh.md)。求解 (3) 时用两列分母的公倍式作试探分母，求出系数后直接验证有理函数恒等式。验证不依赖试探空间是否完备。

```python
from pathlib import Path
source=Path('sun_F_check_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1]
exec(source[:source.index("for i in targets:verify(i)")])
def dot(v,w):return sum((l*r for l,r in zip(v,w)),F())
def cross(v,w):return tuple(v[i-2]*w[i-1]-w[i-2]*v[i-1] for i in range(3))
def pair(a,b,c):
    v=(2*a,4*b,6*c)
    w=(-4*b,-2*a*b-6*c,-4*a*c)
    m=(F(-3),-2*a,-b)
    d,e=cross(w,m),cross(m,v)
    den=dot(d,v)
    def pr(j,l,t,h=0):
        y=(-j,-l-b*h,-t-2*c*h)
        return (dot(d,y)/den,dot(e,y)/den)
    return pr
def connectionC(a,b,c,pr):
    da,db,dc=a.D(),b.D(),c.D()
    vs=[pr(da,db,dc),pr(db,dc,F(),da)]
    def op(v):
        f,g=v
        return add((f.D(),g.D()),mul(f,vs[0]),mul(g,vs[1]))
    return op
def vectorC(a,b,c,r,pr):
    D=r**3+a*r**2+b*r+c
    d,H=sqroot(D/P)
    s=int(plus(f(H.expr())))
    if s<0:H=-H
    R=D.D()/D;Z=H*P
    j=-R
    l=a.D()+3*r.D()-(a+r)*R
    t=b.D()+2*a*r.D()-b*R+r*l
    return mul(Z,pr(j,l,t)),int(d),f(H.expr())
def solveC(op,ys,targets,extra=5,show=False,order=1):
    D=common(ys+targets);D=lcm(D,P.n**order)
    if show:print(f(sym(D)))
    deg=D.degree()+extra
    hs=[(X**i/D,F()) for i in range(deg+1)]+[(F(),X**i/D) for i in range(deg+1)]
    def delta(v):return add(op(v),mul(-P.D()/(2*P),v))
    cols=[delta(t) for t in hs]+ys
    sols=sol(matrix(cols+targets),len(targets))
    out=[]
    for g,h in zip(sols,targets):
        if not g:out.append(None);continue
        p,q=add(*(mul(c,t) for c,t in zip(g,hs)))
        w=g[len(hs):]
        assert not any(add(delta((p,q)),mul(-1,h),*(mul(r,c) for r,c in zip(w,ys))))
        out.append((w,p,q))
    return out

def check_core(a,b,c,pp,rs,weight,mode,d=5):
    global P
    P=F(pp)
    a,b,c=map(F,[a,b,c]);pr=pair(a,b,c)
    op=connectionC(a,b,c,pr)
    vs=[]
    for (r,H),D in zip(rs,([T(-1,4),T(1,4)] if mode=='beta' else [-1,-5])):
        y=F(r);R0=y**3+a*y**2+b*y+c
        assert not (R0-F(D)*F(H)**2*P)
        R=R0.D()/R0;Z=F(H)*P
        j=-R
        l=a.D()+3*y.D()-(a+y)*R
        t=b.D()+2*a*y.D()-b*R+y*l
        vs.append(mul(Z,pr(j,l,t)))
    y=[one]
    for k in range(d):
        if mode=='beta':y.append(mul(X,op(y[-1])))
        else:y.append(add(mul(X*(1+X),op(y[-1])),mul(X,y[-1])))
    targets=[]
    for w in weight:targets.append(add(*(mul(a,h) for a,h in zip(w,y))))
    out=solveC(op,vs,targets,show=False)

    return out
beta=[[9,145],[0,-234814102,-170395425,31642625],[0,0,134224328497289,-65077136905125,4936966494550],[0,0,0,134916193886322618984,-45445823379495456435,2822066506655501225]]
for k,a,b,c in [(1,71236503338400,-613367241395375,111921391484847),(-1,40085552483775,-295218039299125,-125724302470098)]:beta.append([k*c,k*b,k*a+c,b,a])
zz=[[1,5],[0,-26,-109,21],[0,0,19673,-14621,1170],[0,0,0,29366404,-14121391,885285]]
def ckbeta():
    pp=(u-T(1,18))*(T(3,50)-u)
    r=-T(1,16);s=-(3125*u**3-625*u**2+43*u-1)/(18*u-1)
    H0=-T(15,16)
    H1=(50*u-3)*(49375*u**4-13550*u**3+1374*u**2-61*u+1)/(30*(18*u-1)*pp)
    return check_core((1+u)**2/4+u,u*(1+u)/2,u**2/4,pp,[(r,H0),(s,H1)],beta,'beta')
def ckzz():
    pp=(u+T(1,9))*(T(3,5)-u)
    r1=5*(u+1)*(5*u-3)/16
    r2=-16*(u-1)*(5*u-3)/(9*u-7)**2
    rs=[]
    for r in (r1,r2):
        d,h=sqroot(F((r*(r+1)*(r+1-u**2))/pp))
        h=f(h.expr())
        assert h.subs(u,T(3,5))==T(3,2)
        rs.append((r,h))
    return check_core(2-u**2,1-u**2,0,pp,rs,zz,'zz')

z=S.Symbol('z')
l=-9;t=-z/100;b=l+20*u
A=(1-t*(l+b))**2-4*l*b*t*t
C=(1-t*(11+b))**2-44*b*t*t
B=2*(1-t*(l+b))*(1-t*(11+b))-4*t*t*b*(l+11)
a=f(25*B);bb=f(625*A*C)
def jet0(g,d):
    p,q=map(lambda w:S.Poly(w.subs(z,z+1),z),f(g).as_numer_denom())
    res=[]
    for i in range(d+1):
        r=F(p.nth(i))-sum((F(q.nth(i-j))*r for j,r in enumerate(res)),F())
        res.append(r/F(q.nth(0)))
    return res
def syms(i,j):
    return f((2*j-a*i)/(2*(a**2-4*bb))),f((a*j-2*bb*i)/(2*bb*(a**2-4*bb)))
def calcS():
    global P
    P=X*(1-X)
    d=5
    T0,T1=syms(a.diff(z),bb.diff(z)),syms(bb.diff(z),a.diff(z)*bb)
    D0,D1=[list(zip(*[jet0(i,d) for i in row])) for row in (T0,T1)]
    Y=[one];O=[vd(0,1)]
    for i in range(d):
        def step(Ti):
            return mul(Q(1,i+1),add(*(add(mul(y,Y[i-j]),mul(g,O[i-j])) for j,(y,g) in enumerate(Ti[:i+1]))))
        Y.append(step(D0));O.append(step(D1))
    mom=[add(*(mul(stirl(i,j),Y[j]) for j in range(i+1))) for i in range(d+1)]
    targets=[add(mom[0],mul(3,mom[1])),add(*(mul(k,mom[j]) for j,k in enumerate([0,0,0,717359335,-813461721,148778208])))]
    ca,cb,c=F(a.subs(z,1)),F(bb.subs(z,1)),F()
    pr=pair(ca,cb,c)
    op=connectionC(ca,cb,c,pr)
    rs=[9*(u-1)*(u+2),(u-3)**2*(u+8)/(4*(u-1))]
    vs=[]
    for r in rs:
        y,delta,H=vectorC(ca,cb,c,F(r),pr)
        assert delta==-1 and H.subs(u,T(99,100))*(1 if r==rs[0] else -1)>0
        vs.append(y)
    soln=solveC(op,vs,targets)

    return soln


def test(op,wanted,R,c1,c2,l,h):
    vals=op()
    for (m,p,q),goal in zip(vals,wanted,strict=True):
        for g in p,q:assert S.Poly(sym(g.d),u).count_roots(l,h)==0
        L=R*(c1*T(str(m[0]))+c2*T(str(m[1])))
        assert S.simplify(L-goal)==0
        print(op.__name__,m,S.simplify(L))
test(ckbeta,[285,-498507105,-64232846618769,-1002142163415074991,
   -2512943751517782,-213755454707472],1,0,-1,T(1,18),T(3,50))
s=sqrt(5)
test(ckzz,[8*(2+s)/3,8*(250+259*s)/375,-88*(51250+24079*s)/375,
   8*(21456450+3244519*s)/125],8/(3*s),1,1/s,-T(1,9),T(3,5))
test(calcS,[T(25,8),-T(19433301932825,995328)],5,1,1,0,1)

```
