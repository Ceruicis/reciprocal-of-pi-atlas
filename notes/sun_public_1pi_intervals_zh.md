# 四卷的严格数值复核

[总表](sun_public_1pi_index_zh.md) · [四卷表格读取程序](sun_public_1pi_checks_zh.md) · [第 466 条的证明与反证](sun_III13_prime_history_zh.md)

原式核对分成两步。先用[两次高精度复算](sun_public_1pi_checks_zh.md)查找数值偏差，再从有限和与几何级数的余项给出严格区间。第二步独立于第一次拟合的递推，下面的代码仍直接读四卷的公式。

设
$$
S=\sum_{n\ge0}\frac{U_n h(n) P(n)}{M^n},\qquad \Delta=S-\frac{\Lambda}{\pi}.
$$
按四卷表格所列值，对第 1–465 条（含校正后的 11 条）和第 466 条的同核替代式得到 $|\Delta|<10^{-35}$。再分别恢复 12 条原文，全部有 $|\Delta|>10^{-4}$，其中第 466 条满足 $5751160<\Delta<5751161$。严格区间可以反证错误的原值。正向证明仍须依靠[各条的配方、变换或已有定理](sun_public_1pi_index_zh.md)。

## 绝对收敛的各行

记 $C_n=\binom{2n}n$，$T_n(b,c)=[t^n](t^2+bt+c)^n$。选择 $R,K,j$ 使
$$
|U_n|\le K(n+1)^j R^n .
$$
表中 $h$ 的分母在 $n\ge0$ 处都是非零整数。取 $H$ 为 $h$ 的分子，$d=j+\deg P+\deg H$，$L=K\|P\|_1\|H\|_1$，其中 $\|P\|_1$ 为各系数绝对值之和。若 $r=R/|M|$ 且 $q=r((N+2)/(N+1))^d<1$，则从 $n=N$ 开始的尾和绝对值至多为
$$
\frac{L(N+1)^d r^N}{1-q}.
$$
程序从 $N=12$ 起递增，直到这个上界小于 $10^{-36}$。第 319 条恢复为未乘 $C_n$ 的原式时，沿用含 $C_n$ 的上界仍然有效。

**乘积与卷积。** 用归一化角平均 $\mathbb E$ 写 $T_n(b,c)=\mathbb E(b+2\sqrt c\cos\phi)^n$。令
$$
\tau(b,c)=\begin{cases}|b|+2\sqrt c,& c\ge0,\\ \sqrt{b^2-4c},& c<0.\end{cases}
$$
故 $|T_{sn}|\le\tau^{sn}$。又由二项式展开取单项，
$\binom{an}{bn}\le(a^a/(b^b(a-b)^{a-b}))^n$。这给出 I–X 型和 $U_3,U_4,U_6,G_4,G_{11}$ 的界。把最后这个估计的右端除以 $an+1$ 也给出下界，因为取到的是最大项。故 $G_{12}$ 可取 $(R,K,j)=(64/27,18,2)$。

下表只列指数底数。除另行说明外 $K=1,j=0$。含 $T_n$ 的五种乘积第一行只列乘上 $T_n$ 以前的底数。

| 对象 | 可用的 $R$ | 依据 |
|---|---|---|
| $Z_n,f_n,g_n,\beta_n,w_n$ | $8,8,9,12,\sqrt{27}$ | 对正项取二项式上界，$w_n$ 的三角形见下文 |
| $\mathrm{Do},Y,Cf,A_3,t$ | $16,16,32,64,30$ | $\binom{n+k}k\le(3/2)^n3^k$，$t$ 再用 $\binom{2k}n\le4^k$ |
| $B(x),S(x),\mathrm{Db}(x)$ | $16(1+\lvert x\rvert),4\tau(1,x),(1+\sqrt{2/x})^4$ | 后者用 $\binom{i+j}i\le 2^{i+j}$ |
| $C(x),D(x)$ | $64\max(1,\lvert x\rvert),16\max(4,\lvert x\rvert)$ | $j=1$，逐项取界 |
| $\mathcal U,\mathcal V,\mathcal Y,\mathcal Z$ | $1$ | $j=1$，每个上升阶乘比都不超过 $1$ |
| $f_\pm(x),o$ | $16(1+x),50$ | 用 $\binom{2k}n\le (1+t)^{2k}/t^n$，分别取 $t=(1+x)/x$ 和 $1$ |
| $\tilde g(x)$ | $4(1+2\sqrt{x})^2$ 或 $4(1-4x)$ | $x\ge0$ 用正项，$x<0$ 用下文第 56 条的角平均，将 $40$ 改为 $-2x$ |

这里常用 $\sum_k\binom nk^2 t^{2k}\le(1+t)^{2n}$，$t\ge0$。例如 $\beta_n\le[(3/2)(1+\sqrt3)^2]^n$。$A_3$ 用 $\binom{n+k}k\le4^n$ 即可。

**$A(x)$ 的例外。** 一般取 $R=8(1+\sqrt{2|x|})^2$，来自 $\binom{n+k}k\le 2^{n+k}$。第 1 条 $x=-1/8$ 要利用符号。将 $A(x)/C_n$ 写成
$$
\operatorname{CT}_w (1+w)^n\sum_k\binom nk^2[x(1+w^{-1})]^k
 =\mathbb E_{w,\phi}\left((1+w)(1+a^2+2a\cos\phi)\right)^n,
\qquad a^2=-\frac{1+w^{-1}}8.
$$
这里 $w$ 在单位圆上均匀分布，$u=|1+w|/2$。因 $|a|^2=u/4$，$|\Re a|^2=u(1-u)/8$，对余弦取两端的最大值得
$$
|1+w|\max_\pm|1\pm a|^2
\le\tfrac52u+\sqrt{2(1-u)}\le 2.7 .
$$
乘上外面的 $4^n$ 后可取 $R=11$。

**$W,\mathcal P,F$ 的界。** 令 $u$ 满足 $\mathbb E(4u)^k=C_k$，例如 $u=(1+\cos\phi)/2$。取 $t$ 为另外两个独立同分布变量之积，故 $\mathbb E(16t)^k=C_k^2$。再令 $s$ 为两个独立的 Beta 变量之积，参数分别为 $(1/3,2/3),(2/3,1/3)$。则 $\mathbb E(27s)^k=(3k)!/(k!)^3$。直接对 $z$ 展开得
$$
\begin{aligned}
W(x)&=[z^n]\mathbb E\frac{1-4uz}{(1-4uz)^2-16xtz},\\
\mathcal P(x)/C_n&=[z^n]\mathbb E\frac1{1-16t z(1+xz)},\\
F(x)/C_n&=[z^n]\mathbb E\frac{(1-xz)^2}{(1-xz)^3-27s z}.
\end{aligned}
$$
若分母写成 $\prod_{i=1}^m(1-\lambda_i z)$ 且 $|\lambda_i|\le L$，其倒数的第 $n$ 个系数绝对值至多为 $\binom{n+m-1}{m-1}L^n$。上面前两行的 $\lambda_i$ 分别为
$$
4(\sqrt{u+xt}\pm\sqrt{xt})^2,\qquad
8t\pm4\sqrt{4t^2+xt}.
$$
所以 $W$ 可取 $K=2,j=1$，当 $x<0$ 取 $R=\max(4,16|x|)$，当 $x>0$ 取 $R=4(\sqrt{1+x}+\sqrt x)^2$。$\mathcal P$ 可取 $K=1,j=1$，当 $x\le-4$ 取 $R=16\sqrt{-x}$，当 $x>0$ 取 $R=16(2+\sqrt{4+x})$。四卷中的 $\mathcal P$ 参数全在这两个范围内。

第三行要界定 $(\lambda-x)^3=27s\lambda^2$ 的根，取 $d_0=|x|$，$L>d_0$。若 $x>0$，用三角不等式知 $(L-d_0)^3>27L^2$ 即可。若 $x<0$，唯一的负根 $-r$ 满足 $(d_0-r)^3=27sr^2$，$0<r\le d_0$。选择 $L$ 使
$$
(d_0-r_0)^3>27 r_0^2,\qquad r_0=d_0^3/L^2 .
$$
则 $r>r_0$，若其余两根共轭，模为 $\sqrt{d_0^3/r}<L$。正根只在 $d_0\le4$ 时才有可能，因为 $(y+d_0)^3/y^2$ 在 $y=2d_0$ 处最小。此时再加上 $L>2d_0$ 与 $(L+d_0)^3>27L^2$。这些有理不等式由二分搜索满足，给出 $K=4,j=2,R=4L$。

## 三个边界点

[第 56](sun_early_franel_zh.md)、[286](sun_gn_zh.md)、[465](sun_wn_zh.md) 条的归一化核 $U_n/M^n$ 都是 $\mathbb E X^n$，其中 $|X|\le1$。各角均独立且在一个周期内均匀分布。记
$$
Q=3-e^{i\phi}-e^{i\psi}-e^{-i(\phi+\psi)} .
$$
取常数项得
$$
\begin{array}{c|l|l}
&X&\text{参数}\\\hline
56 & (2+2\cos\theta)(1-r^2+2ir\cos\psi)/324 & r^2=40(1+\cos\phi)\\
286 & -(7+2i\sqrt8\cos\theta)(1+r^2+2r\cos\psi)/81 & r^2=2(1+\cos\phi)\\
465 & (10+2i\sqrt2\cos\theta)Q/54 &
\end{array}
$$
这里 $w_n=\mathbb E Q^n$。写 $v=\cos((\phi+\psi)/2)$，则 $\Re(3-Q)\ge 2v^2-2|v|-1\ge-3/2$。将这三个模为一的复数同时乘以三次单位根后同理，故 $Q$ 在顶点 $0,9/2\pm3i\sqrt3/2$ 所张的三角形中，$|Q|\le\sqrt{27}$。

这三个 $X$ 还满足 $\mathbb E|X|^n=O(n^{-3/2})$。前两行的模只在 $\phi=0,\cos^2\theta=1,\cos^2\psi=1$ 的一部分点达到 $1$。在这些点附近分别对三角函数作二阶展开，$1-|X|$ 有正定二次主项。第三行 $|Q|=\sqrt{27}$ 须三个指数都等于 $\omega=e^{\pm2\pi i/3}$，此时角增量为 $a,b$ 时
$$
Q=3-3\omega+\tfrac{\omega}2(a^2+b^2+(a+b)^2)+O((|a|+|b|)^3).
$$
故第三行同样可由三个高斯积分估计。又前两行 $\Re X\le1/81$，第三行 $\Re(54/(10+2i\sqrt2\cos\theta))\ge5$ 而 $\Re Q\le9/2$。于是 $|1-X|^{-1}$ 前两行至多 $2$，第三行至多 $54/5<11$。特别地，把有限几何和与其一阶导数取平均，截断余项为 $O(N\mathbb E|X|^N)=O(N^{-1/2})$，三式都按通常意义收敛。

为缩小余项，令 $B_m(X)=(1+X+\cdots+X^{m-1})/m$，以 $[X^j]B_m(X)^e$ 作权重平均截止到第 $j$ 项的部分和（第零项起算）。设 $P(n)=An+B$，则误差恰为
$$
\mathbb E\left(A X\frac{d}{dX}+B\right)\frac{X B_m(X)^e}{1-X}.
$$
取 $|B_m|\le v$，$|1-X|^{-1}\le u$。由 $|XB_m'|\le m$ 知误差的绝对值至多
$$
u\big[(|B|+(1+u)|A|)v^e+|A|emv^{e-1}\big].
$$
前两行取 $(m,e,u,v)=(2,400,2,3/4)$，这里 $|1+X|^2\le2+2/81$。第三行取 $(64,115,11,22/64)$，用 $|1-X^m|\le2$。这给出了只用 401、401、7246 项的严格检验。

## 有限和与整数递推

除直接作有限求和或多项式卷积外，用以下恒等式节省计算。三项式的普通母函数为 $(1-2bz+(b^2-4c)z^2)^{-1/2}$。$c\ge0$ 时写 $d_n=T_n-bT_{n-1}$，以 $d_1=0$ 和
$$
n d_n=(n-1)(b d_{n-1}+4c T_{n-2})\quad(n\ge2)
$$
更新，避免两个接近的区间相减。

记 $\theta=z\,d/dz$。$Z_n$、$w_n$ 的母函数分别为
$$
\frac1{1-4z}\sum_{k\ge0}C_k^2\left(\frac{z}{1-4z}\right)^{2k},
\qquad
\frac1{1-3z}\sum_{k\ge0}\frac{(3k)!}{(k!)^3}
\left(\frac{-z^3}{(1-3z)^3}\right)^k .
$$
第一式用到 $Z_n$ 是 $(4+x+x^{-1}+y+y^{-1})^n$ 的常数项，第二式直接展开。将内级数的相邻项比化成二阶方程，换元后分别得到
$$
[\theta^2-z(a\theta(\theta+1)+b)-c z^2(\theta+1)^2]Y=0,
\quad (a,b,c)=(12,4,-32),\ (9,3,-27).
$$
这就是下文用到的两种 `simple` 递推。最后令 $d_n=D(x)/C_n$，$A=4x$。由
$$
[\theta^2-16z(\theta+1/2)^2]\left(\sqrt{1-Az}\sum d_nz^n\right)=0
$$
乘以 $(1-Az)^{3/2}$ 后取系数，得到代码中对 $4^n d_n$ 的三阶递推。所有 $A$ 均为整数。

## 复核代码

在四卷所在目录或仓库根目录，以 Python、SymPy、python-flint 运行。以下调用[复算稿](sun_public_1pi_checks_zh.md)的读表与部分整数运算，执行时会读取同目录中该稿的 Python 定义。严格复核路径不调用递推拟合，也不取区间中点。代数常数逐次以区间开方，所有尾项估计都加到区间半径中。使用 520 位二进制精度，前 465 条与替代式合计 608782 项，用项最多的是第 140 条的 168388 项。

```python
from pathlib import Path
folder=Path.cwd()
if not (folder/'sun_register_a_zh.md').exists():folder=folder/'notes'
src=(folder/'sun_public_1pi_checks_zh.md').read_text(encoding='utf8')
exec(src.split(chr(96)*3+'python')[1].split("if __name__")[0])
G=readrows(folder)
ctx.prec=520

def ball(v):
 if isinstance(v,str):v=sp.sympify(v)
 if v.is_Rational:return arb(int(v.p))/int(v.q)
 if v.is_Add:return sum(map(ball,v.args),arb(0))
 if v.is_Mul:return math.prod(map(ball,v.args),start=arb(1))
 assert v.is_Pow and v.exp.is_Rational
 a=ball(v.base)
 if v.exp.q!=1:
  assert a>0
  a=a.root(int(v.exp.q))
 return a**int(v.exp.p)

def tau(b,c):return abs(b)+2*c.sqrt() if c>=0 else (b*b-4*c).sqrt()
def Fbound(v):
 d=abs(v)
 def valid(L):
  if L<=d:return False
  if v>0:return (L-d)**3>27*L**2
  r=d**3/L**2
  return (d-r)**3>27*r**2 and (d>4 or L>2*d and (L+d)**3>27*L**2)
 low=d
 L=2*d+100
 assert valid(L)
 for _ in range(28):
  z=(L+low)/2
  if valid(z):L=z
  else:low=z
 return L

def bound(k,xs):
 x,y,z,w=([arb(fmpq(u)) for u in xs]+[arb(0)]*4)[:4]
 h={'I':16,'II':27,'III':64,'IV':16,'V':27,'VI':1,'VII':4,'Z':8,'f':8,'g1':9,'be':12,'w':arb(27).sqrt()}
 if k in h:return h[k]*tau(x,y)**{'IV':2,'V':3,'VI':3,'VII':2}.get(k,1),1,0
 if k=='VIII':return tau(x,arb(1))*tau(y,z)**2,1,0
 if k in ('IX','X'):return 4*tau(x,y)*tau(z,w)**(1 if k=='IX' else 2),1,0
 if k in ('cU','cV','cY','cZ'):return arb(1),1,1
 if k=='A':return (arb(11) if xs[0]=='-1/8' else 8*(1+(2*abs(x)).sqrt())**2),1,0
 if k=='B':return 16*(1+abs(x)),1,0
 if k=='C':return 64*max(arb(1),abs(x)),1,1
 if k=='D':return 16*max(arb(4),abs(x)),1,1
 if k=='F':return 4*arb(Fbound(fmpq(xs[0]))),4,2
 if k=='P':
  assert x>=0 or x<=-4
  return 16*((2+(4+x).sqrt()) if x>=0 else (-x).sqrt()),1,1
 if k=='W':return (max(arb(4),-16*x) if x<0 else 4*((1+x).sqrt()+x.sqrt())**2),2,1
 if k in ('f+','f-'):return 16*(1+x),1,0
 if k=='g':return 4*((1+2*x.sqrt())**2 if x>=0 else 1-4*x),1,0
 if k=='S':return 4*tau(arb(1),x),1,0
 if k=='Db':return (1+(2/x).sqrt())**4,1,0
 if k=='G12':return arb(64)/27,18,2
 return arb({'o':50,'Do':16,'Y':16,'Cf':32,'A3':64,'t':30,'U3':108,'U4':256,'U6':1728,'G4':432,'G11':27648}[k]),1,0

def readpol(h):
 a,b=sp.fraction(sp.cancel(sp.sympify(h)))
 n=sp.Symbol('n')
 assert b.expand() in [sp.expand(q) for q in
        (1,n+1,(2*n-1)**2,(n+1)*(2*n-1),2*n+1,(3*n+1)*(3*n+2),6*n+1)]
 return tuple([int(t) for t in sp.Poly(v,n,domain='ZZ').all_coeffs()] for v in (a,b))

def limits(i,k,x,M,p,h):
 a,b=readpol(h)
 if i in (56,286,465):
  assert len(p)==2 and h=='1'
  m,e,u,v=(64,115,11,arb(22)/64) if i==465 else (2,400,2,arb(3)/4)
  A,B=map(abs,p)
  err=u*((B+(1+u)*A)*v**e+A*e*m*v**(e-1))
  assert err<arb('1e-36')
  return 1+(m-1)*e,err,conditional(m,e,0)
 R,K,j=bound(k,x)
 r=R/abs(M)
 assert 0<r<1,(i,k,x,r)
 d=j+len(p)+len(a)-2
 Q=K*sum(map(abs,p))*sum(map(abs,a))
 N=12
 while True:
  q=r*(arb(N+2)/(N+1))**d
  if q<1:
   err=Q*(N+1)**d*r**N/(1-q)
   if err<arb('1e-36'):return N,err,None
  N+=max(1,N//20)

# 扩充原稿的 products。整数递推只用于 Z, w 和三项式。
def ts(x,y,N):
 if y<0:
  yield from Tseq(x,y,N)
  return
 assert x>=0
 a,b,d=arb(1),arb(x),arb(0)
 yield a
 if N>1:yield b
 for n in range(2,N):
  d=(n-1)*(x*d+4*y*a)/n
  a,b=b,x*b+d
  yield b

def exact(k,xs,N):
 if k in ('I','II','III','IV','V'):
  from itertools import islice
  x,y=map(int,xs)
  d,u={'I':(2,1),'II':(3,1),'III':(4,1),'IV':(2,2),'V':(3,3)}[k]
  p=arb(1)
  for n,t in enumerate(islice(ts(x,y,N*u),0,None,u)):
   yield p*t
   p=p*((d*n+1)*(d*n+d-1)*{2:4,3:3,4:4}[d])/(n+1)**2
  return
 if k=='D':
  v=4*fmpq(xs[0])
  assert v.q==1
  z=v.p
  a=fmpz(1)
  b=c=fmpz(0)
  C=arb(1)
  for n in range(N):
   yield a*C
   C=C*(4*n+2)/(4*(n+1))
   j=n-1
   P=(8*n*n+4*n+2)*z+16*(2*n+1)**2
   Q=-4*z*z*(2*j+1)**2-128*z*(4*j*j+6*j+3)
   T=1024*z*z*(n-1)**2
   h,r=divmod(a*P+b*Q+c*T,(n+1)**2)
   assert not r
   a,b,c=h,a,b
  return
 if k in ('f','be','g1','Cf','t','Do','Y','A3'):
  R=fmpz.bin_uiui
  C=combs(N)
  tr=ts(*map(int,xs),N) if k in ('f','be','g1') else None
  for n in range(N):
   if k=='g1':s=ck('g',(fmpz(1),fmpz(1)),n)
   elif k=='be':s=ck('A',(fmpz(1),fmpz(1)),n)
   elif k=='Do':s=sum(R(n,j)**2*C[j]*C[n-j] for j in range(n+1))
   elif k=='A3':s=sum((R(n,j)*R(n+j,j))**2 for j in range(n+1))
   elif k=='t':s=sum(R(n,j)**2*R(n+j,j)*R(2*j,n) for j in range((n+1)//2,n+1))
   else:s=sum(R(n,j)**(4 if k=='Y' else 3) for j in range(n+1))
   if tr is not None:yield s*next(tr)
   else:yield s*C[n] if k=='Cf' else s
  return
 if k in ('A','B','F','P','W','f+','f-','o','g','S','Db'):
  v=fmpq(xs[0]) if xs else fmpq(1)
  b=v.q
  y=(v.p,b)
  if k in ('f+','f-'):assert v>0
  if k=='Db':
   assert b==1
   y=v.p
   b=y*y
  if k=='S':
   assert b==1
   y=(Tseq(1,v.p,N),1)
  for n,m in enumerate(combs(N)):
   q=ck(k,y,n)
   if k not in ('W','S','Db','o'):q*=m
   yield arb(q)/b**n
  return
 assert k in ('VI','VII','VIII','IX','X','Z','w','cU','cV','cY','cZ','C',
              'U3','U4','U6','G4','G11','G12')
 yield from products(k,xs,N)

def ev(z,n):
 s=z[0]
 for c in z[1:]:s=s*n+c
 return s

def check(i,orig=False):
 _,_,k,x,m,P,C,_,_,_,h=G[i-1]
 if orig:
  if i==77:C='5/4'
  if i==86:C='16/sqrt(3)'
  if i==333:x=['40','1548']
  if i==337:P=['2733056','-1413552','1735253']
  if i==341:P=['24501204','511623432','17450401']
  if i==387:P=['3750642','0','-27618292']
  if i==437:C='64'
  if i==438:C='3*sqrt(6)'
  if i==466:P,C=['710798','-540521'],'5742041*sqrt(2451)'
 M=ball(m)
 p=list(map(ball,P))
 L=ball(C)
 a,b=readpol(h)
 N,err,weight=limits(i,k,x,M,p,h)
 t,u,y=arb(0),arb(1),1/M
 for n,g in enumerate(exact(k,x,N)):
  h0=ev(p,n)
  if h!='1':h0=h0*ev(a,n)/ev(b,n)
  if orig and i in (250,344) and n==0:h0=arb(0)
  if orig and i==319:h0/=fmpz.bin_uiui(2*n,n)
  if weight is not None:h0*=next(weight)
  t+=u*g*h0
  u*=y
 assert n==N-1
 Z=t-L/arb.pi()+arb(0,err.upper())
 if orig:
  assert abs(Z)>arb('1e-4'),(i,Z)
  if i==466:assert 5751160<Z<5751161
 else:assert abs(Z)<arb('1e-35'),(i,Z)
 return i,N,Z

if __name__=='__main__':
 rows=[check(i) for i in range(1,467)]
 print('ordinary + replacement',len(rows),'total terms',sum(v[1] for v in rows))
 print('largest N',max(rows,key=lambda v:v[1]))
 print('every difference < 1e-35 in absolute value')
 for i in (77,86,250,319,333,337,341,344,387,437,438,466):
  print('original',i,check(i,True)[2].str(18))
```
