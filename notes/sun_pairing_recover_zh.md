# 从三项式参数和分母反推权重

[配平方证明及记号](sun_pairing_I_V_zh.md) · [生成配方的程序](sun_pairing_I_V_check_zh.md) · [逐式目录](sun_public_1pi_index_zh.md)

只给类型和 $(b,c,M)$，能否算出孙智伟取的一次权重？沿用证明稿的次序，把权重写成 $A+Bn$，先求 $\alpha=A/B$ 和 $Q=(C/B)^2$，即把一次项化成 $1$。最后再把系数化成互素整数。I–V 型的 54 个主式和三个辅助点都能如此复现，包括 $A=0$ 的点。

例如 V1 的输入是第 V 型、$(62,1,-240^3)$，计算得到
$$
(N_+,N_-,j)=(7,117,2),\qquad
\alpha=\frac{277}{1638},\qquad
Q=\frac{44^2\cdot105}{1638^2}.
$$
所以
$$
\sum_{n\ge0}(1638n+277)\binom{2n}n\binom{3n}n
\frac{T_{3n}(62,1)}{(-240)^{3n}}=\frac{44\sqrt{105}}{\pi}.
$$
下面给出找候选和验证候选的两个步骤。最终的多项式恒等式和区间判别均不依赖数值识别的可靠性。

## 从周期格读出两个次数

乘积公式给出 $G=W F(x)F(y)$。设 $\theta$ 对分母倒数作 Euler 微分，记
$$
w=\frac{\theta W}{W},\quad X=\frac{\theta x}{x(1-x)},\quad
Y=\frac{\theta y}{y(1-y)}.
$$
于是
$$
(\alpha+\theta)G=W F(x)F(y)\{\alpha+w+X L(x)+Y L(y)\}.
$$
在证明稿的三次曲线上，令
$$
\tau_t=i\kappa_d\frac{F(1-t)}{F(t)},\qquad
(\kappa_2,\kappa_3,\kappa_4)=(1,\sqrt3,1/\sqrt2).
$$
在 $0<t<1$，周期格有基 $\omega_t,\tau_t\omega_t$。事实上第二个周期取在 $t=1$ 退化的圈。此处 $D_1=(X-a)^2(X-b)$，三种情形的 $a-b$ 分别为 $1,1/3,2$。在重根周围取留数并选方向，正好给出 $i\pi\kappa_d$。在 $t=1$ 取解析解，故第二周期为 $i\pi\kappa_d F(1-t)$。两个圈是三实根中相邻两段的提升，交数为 $1$ 或 $-1$。沿路延拓仍给出一组基。对负实自变量取上半平面边值，此时 $F(1-t)$ 从下侧取值。

写 $\tau_x=r+iT,\ \tau_y=h+iU$。将两格的首个周期分别归一为 $1$ 后，试取两个乘子 $m,\ i j T$，其中 $m,j$ 为正整数。它们把 $1,\tau_y$ 送到 $1,\tau_x$ 的线性组合，系数矩阵为
$$
\begin{pmatrix}m&m(h-rU/T)\\0&mU/T\end{pmatrix},
\qquad
\begin{pmatrix}-jr&-j(rh+TU)\\j&jh\end{pmatrix}.
$$
试把 $r,h,U/T,TU$ 识别成有理数，再取使这两个矩阵整系数的最小 $m,j$。行列式给出次数
$$
N_+=m^2 U/T,\qquad N_-=j^2TU .
$$
例如 V1 读到 $(r,h,U/T,TU)=(3/2,3/2,1/7,117/4)$。故 $m=7,j=2$。III5 则读到 $(1/4,-1/4,1,15/16)$，给出 $m=2,j=8$ 与次数 $4,60$。这些近似读数只用于试选矩阵。

## 从乘子到一次权重

换回原来的周期尺度，乘子是 $mF(x)/F(y)$ 和 $ijTF(x)/F(y)$。平方后分别除以次数，得到相反的两个斜率 $\pm u$，其中
$$
u=\frac{m^2}{N_+}\frac{F(x)^2}{F(y)^2}.
$$
代入[证明稿 (3)](sun_pairing_I_V_zh.md)，两条关系中的整数应为 $0,j$，即两矩阵左下角的数。为了合成所需的 $XL(x)+YL(y)$，两条关系分别乘 $\lambda_\pm=(Y\mp X/u)/2$。于是试取
$$
\alpha=-w-XL(x)-YL(y)
-\frac{q(X+uY)j^2T}{N_-u\,\pi F(y)^2},
\qquad
Q=\frac{q^2W^2(X+uY)^2j^2}{N_-u}.
\tag{1}
$$
这里 $q$ 为证明稿 (1) 中第二类周期的系数。第一式给出一次权重的估计。计算中还可省去这一步，从两条映射直接读出权重。

有个小技巧可以减轻代数数识别。令 $Z=u Y/X$，$X=0$ 时取 $Z=u$。对全部 57 组，$Z+1/Z$ 都能用一次或二次多项式给出。例如 V1 得 $Z+1/Z=119$。把候选多项式代回，取给定数域中的线性因子，即可试出 $u$。

## 直接从配方中取权重

按[无穷远展开的递推](sun_pairing_I_V_check_zh.md)，试取斜率 $u,-u$ 和次数 $N_+,N_-$。分母的次高系数给出 $S_\pm$，从而
$$
h_\pm=(\pm u)p_x-p_y-qS_\pm/N_\pm,\qquad
\boxed{\alpha=\lambda_+h_++\lambda_-h_--w.}
\tag{2}
$$
例如 [I5](sun_pairing_I_V_zh.md) 取 $X=Y=4\sqrt2/3,\ w=0,\ u=\sqrt2,\ h_\pm=\mp1/8$，所以 $\alpha=X/(8u)=1/6$。再由 (1) 求出 $Q=(8+6\sqrt2)/9$。

V1 的第二条映射次数为 117。为免中间分数过大，在 $p=2^{61}-1$ 下计算 (2)。在定义数域的多项式模 $p$ 所给的商环中，对 $c_1,\ldots,c_{2N-1}$ 用 Berlekamp–Massey 递推求分母。因 $Tf$ 的负次幂系数为零，递推的系数就是 $T$ 的降幂系数。每次求逆都检查最大公因式为 $1$。

57 行的 (2) 均化为素域元素。把分子绝对值与正分母限制在 $10^8$ 以内，用辗转相除法恢复一个候选分数。它在该范围内至多一个，因为两个交叉乘积之差的绝对值小于 $p$。这个范围仅用于找候选，正确性由下一步单独保证。

## 精确判定

回到特征零的原数域，由 $N_+,u$ 在无穷远恢复第一条映射，求得 $h_+$。再令 $h_-=(\alpha+w-\lambda_+h_+)/\lambda_-$，恢复第二条映射。两条映射的四个多项式恒等式逐个核验。由此证明稿 (3) 中的整数 $k_\pm$ 确实存在，且
$$
k_\pm^2=-\frac{N_\pm\pi^2}{4q^2(\pm u)}
\left[F(x)F(y)\{L(y)\mp uL(x)+h_\pm\}\right]^2.
$$
用带尾界的高斯级数算右端，误差区间足以把两个整数平方分别锁定在 $0,j^2$。再查权重之和为正，即得 $\pi(\alpha+\theta)G=\sqrt Q$。同理，$k_+=0$ 保证第一条映射把 $\omega_y$ 送到 $\omega_x$ 的整数倍，故 $N_+u F(y)^2/F(x)^2$ 是整数平方。程序也独立检查它与 $m^2$ 相差小于 $1/2$。这样还得到精确的周期比
$$
\boxed{\frac{F(y)^2}{F(x)^2}=\frac{m^2}{N_+u}.}
$$
这批例子除 III5 取 $m=2$ 外都有 $m=N_+$。这里只对这组数据作结论。

## 复现

在本目录或仓库根目录运行，环境同[核验附录](sun_pairing_I_V_check_zh.md)，另用 mpmath。函数 `recover` 只接收 $d$、类型和三个参数。V 型的换元只为 V1 写出。返回的 $Q$ 是数域 $E$ 的元素，可用 `E.to_sympy(Q)` 查看。批量测试最后才把返回值与原权重、常数平方和次数表核对。以下使用 98 位十进制估值选候选，严格判定另用 Arb 复区间。

```python
from pathlib import Path
folder=Path.cwd()
if not (folder/'sun_register_a_zh.md').exists():folder=folder/'notes'
src=(folder/'sun_pairing_I_V_check_zh.md').read_text(encoding='utf8')
exec(src.split(chr(96)*3+'python')[1].split('def solve(case')[0])
from fractions import Fraction
import mpmath as mp
mp.mp.dps=98
def val(z):
 z=acb(z)
 return mp.mpc(*[mp.mpf(a.mid().str(109,radius=False)) for a in [z.real,z.imag]])
from math import lcm
def find(d,x,y,W2,w,X,Y):
 x,y,X,Y=map(val,[x,y,X,Y])
 s=mp.mpf(1)/d
 F=lambda z:mp.hyp2f1(s,1-s,1,z)
 tau=lambda z:1j*mp.sqrt({2:1,3:3,4:mp.mpf(1)/2}[d])*F(1-z)/F(z)
 def rat(a):
  v=Fraction(str(a)).limit_denominator(10**10)
  assert abs(a*v.denominator-v.numerator)<mp.mpf('1e-55'),(a,v)
  return v
 u,v=tau(x),tau(y)
 r,h,i,j=map(rat,[u.real,v.real,v.imag/u.imag,u.imag*v.imag])
 m=lcm(i.denominator,(h-i*r).denominator)
 k=lcm(r.denominator,h.denominator,(h*r+j).denominator)
 N=int(m*m*i);M=int(k*k*j)
 U=(F(x)/F(y))**2*m*m/N
 Z=U*Y/X if abs(X)>mp.mpf('1e-65') else U
 H=Z+1/Z
 assert abs(H.imag)<mp.mpf('1e-73')
 p=mp.pslq([1,H.real,H.real**2],tol=mp.mpf('1e-65'),maxcoeff=10**6,maxsteps=500)
 assert p
 return N,M,k,m,p,U

from flint import nmod_poly
def modular_weight(d,x,y,w,X,Y,u,D1,D2):
 p=2**61-1
 zero=nmod_poly([],p)
 one=nmod_poly([1],p)
 inv=lambda v:pow(v,-1,p)
 def red(P):
  return nmod_poly([int(c.p)*inv(int(c.q))%p for c in P.coeffs()],p)
 def image(a):return red(fp(a.rep))
 def get_shift(D,ell):
  A,B,U,V,l,s,m=map(red,mapdata(d,x,y,ell,x*0))
  if D==1:S=zero
  else:
   r=l*D
   c=[zero,(A-r**2*U%m)*inv(5),(B-r**3*V%m)*inv(7)]
   for j in range(3,2*D):
    t=6*sum((c[k]*c[j-1-k] for k in range(1,j-1)),zero)
    t-=2*(j-2)*(2*j-3)*A*c[j-2]+4*(j-3)*(j-2)*B*c[j-3]
    c.append(t%m*inv(2*(j-2)*(2*j+3)))
   T=[one]
   B0=T[:]
   shift=1
   rank=0
   old=one
   for i,z in enumerate(c[1:]):
    a=(z+sum((T[j]*c[i+1-j] for j in range(1,len(T))),zero))%m
    if not a:
     shift+=1
     continue
    cand=T[:]
    f=a*old%m
    while len(T)<len(B0)+shift:T.append(zero)
    for j,t in enumerate(B0):T[j+shift]=T[j+shift]-f*t%m
    if 2*rank<=i:
     rank=i+1-rank
     B0=cand
     gcd,old,_=a.xgcd(m)
     assert gcd==one
     shift=1
    else:shift+=1
   assert rank==D-1 and len(T)==D
   S=-T[1]
  q=-one*{2:2,3:3,4:1}[d]*inv(4)
  return q*(s-S*inv(D))%m
 hp=get_shift(D1,u)
 hm=get_shift(D2,-u)
 M=red(fp(u.mod))
 z=(image(Y-X/u)*hp+image(Y+X/u)*hm)*inv(2)-image(w)
 z=z%M
 assert z.degree()<=0
 # 有理数重构
 a,b=p,int(z[0])
 l,k=0,1
 while abs(b)>10**8:
  t=a//b
  a,b=b,a-b*t
  l,k=k,l-k*t
 assert 0<abs(k)<=10**8 and (b-k*int(z[0]))%p==0
 return Fraction(b,k)

def recover(d,k,b,c,den):
 row0=(b,c,den,0,1,None)
 def coords(numeric):
  if k=='IV':return points4(row0,numeric)
  if k=='V':
   assert (b,c,den)==(62,1,-240**3)
   return points5(numeric,0,1)
  return points123(row0,d,numeric)
 data=coords(True)
 N,M,j,m,p,guess=find(d,*data)
 assert N>0 and M>0 and j>0
 E,x,y,W2,w,X,Y,_=coords(False)
 def enc(v):
  if k!='V':return enclosure(E.to_sympy(v))
  P=get_p()
  S=(2*P*P-arb(31)/40)/(1+31*P/10)
  z=(S+(3*(1+4*P*S)/5).sqrt())/2
  s=arb(0)
  for a in v.rep:s=s*z+arb(int(a.numerator))/int(a.denominator)
  return acb(s)
 z=E.poly_ring('z').gens[0]
 H=p[0]*z**2+p[1]*z*(z**2+1)+p[2]*(z**2+1)**2
 for poly,_ in H.factor_list()[1]:
  if poly.degree()!=1 or (0,) not in poly:continue
  u=-poly[0,]/poly[1,]
  if X:u=u*X/Y
  if abs(val(enc(u))-guess)>mp.mpf('1e-50'):continue
  alpha=modular_weight(d,x,y,w,X,Y,u,N,M)
  h=geth(E,N,d,x,y,u)
  if h is None:continue
  plus=isomap(N,mapdata(d,x,y,u,h))
  if not plus:continue
  a=E.from_sympy(sp.Rational(alpha.numerator,alpha.denominator))
  h2=2*u*(w+a-Y*h)/(X+u*Y)+h
  minus=isomap(M,mapdata(d,x,y,-u,h2))
  if not minus:continue
  assert (Y-X/u)*h+(Y+X/u)*h2==2*(a+w)
  # 从这里开始决定两个整数，只用复区间
  f,J,g0,K=evaluate(d,data)
  U=enc(u)
  r={2:4,3:9,4:1}[d]
  left=f*K-U*J*g0+enc(h)*f*g0
  right=f*K+U*J*g0+enc(h2)*f*g0
  assert 4*N*arb.pi()**2*abs(left)**2<r*abs(U)
  assert abs(4*M*arb.pi()**2*right**2/(r*U)-j*j)<arb(1)/2
  assert abs(N*U*(g0/f)**2-m*m)<arb(1)/2
  _,_,W0,w0,X0,Y0=map(acb,data)
  value=W0.sqrt()*((enc(a)+w0)*f*g0+X0*J*g0+Y0*f*K)
  assert value.real>0
  Q=(X+u*Y)**2*W2*(r*j*j)/(u*16*M)
  return alpha,E,Q,(N,M,j),m
 raise ArithmeticError(k,b,c,den)

if __name__=='__main__':
 if not __debug__:raise RuntimeError('Keep assertions enabled.')
 connection()
 total=0
 for name,d,k,row,reference in cases():
  a,E,Q,degrees,m=recover(d,k,*row[:3])
  A,B,C=row[3:]
  assert a==Fraction(A,B)
  assert Q*B**2==E.from_sympy(sp.expand(C**2))
  assert B>0 and enclosure(sp.expand(C**2)).real>0
  assert degrees==reference
  assert m==degrees[0]//(2 if name=='III5' else 1)
  print(name,degrees,a,flush=True)
  total+=1
 assert total==57
 print('57 weights, squared constants and degree triples recovered')
```
