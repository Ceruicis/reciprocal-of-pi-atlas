# I–V 型的 57 对配方，恢复与核验

[两条配方的证明](sun_pairing_I_V_zh.md) · [主表](sun_public_1pi_index_zh.md) · [一阶系数表](sun_primed_S_check_zh.md)

先看最后的 `orders` 表。按原式编号的自然次序，每组三元数给出 $(N_+,N_-,b_*)$。I5 排在 I4 后面，II13、II14 排在 II12 后面。附加三点用 IV 型，记 $H=\sum_n\binom{2n}n^2 T_{2n}(b,c)M^{-n}$，$\theta$ 对 $M^{-1}$ 取 Euler 导数。

| 点 | $(b,c,M)$ | 求值 | 出处 |
|---|---|---|---|
| A | $(90,2,167042)$ | $\theta H=68/(21\pi)$ | [早期 3.12、3.12′](sun_early_franel_zh.md) |
| B | $(18,1,-5120)$ | $(1+4\theta)H=8/(3\sqrt5\,\pi)$ | [早期 3.28](sun_early_franel_zh.md) |
| C | $(4,1,-192)$ | $(1+4\theta)H=\sqrt{2\sqrt3/3}/\pi$ | [后来的 1.7](sun_W_2020_zh.md) |

B、C 取从零沿负实轴得到的值，所链两稿说明了原级数的收敛和换元。这里补充乘积公式的分支细节。按[旧稿 (8)](sun_periods_zh.md)，取 $z=16/M<0,\ U=i\sqrt{(b^2-4c)|z|}$，令
$$
V^2=\tfrac12\left(1+U^2+\sqrt{(1+U^2)^2-4b^2z}\right),\quad
R=ib\sqrt{|z|}/V,\quad
X=\frac{V+U}{1+R},\quad Y=\frac{V-U}{1+R}.
$$
沿负实轴始终有 $V>0$，$V^2+R^2=1+U^2$。所以 $|X|=|Y|=1$，而 $V\pm U$ 的实部为正，故 $X,Y$ 均不等于 $-1$。两个高斯函数的自变量 $(2-X-X^{-1})/4,(2-Y-Y^{-1})/4$ 遂始终在 $[0,1)$ 内，前因子为 $(1-R^2)^{-1/2}>0$。由零点附近的乘积恒等式，沿此路延拓即给出两处的 $H$ 及导数。

## 从次数恢复多项式

沿用证明稿的 $D_x,D_y$。写 $f=X+\sum_{j\ge1}c_j X^{-j}$。由 (2) 的第一式
$$
c_1=(U_y-r^2 U_x)/5,\qquad c_2=(V_y-r^3V_x)/7 .
$$
再微分一次，得 $4D_y f''+2D_y'f'=6f^2+2r^2U_x$，从而对 $j\ge3$ 有
$$
\begin{aligned}
2(j-2)(2j+3)c_j={}&6\sum_{k=1}^{j-2}c_k c_{j-1-k}\\
&-2(j-2)(2j-3)U_y c_{j-2}
-4(j-3)(j-2)V_y c_{j-3}.
\end{aligned}
$$
设 $T=X^{N-1}\sum_{j=0}^{N-1}e_j X^{-j}$，$e_0=1$。当 $N=N_+$ 时先求
$$
\sum_{j=0}^{N-1}e_j c_{n-j}=0,\qquad N\le n\le2N-1.
$$
这些是 $Tf$ 的负次幂系数。由 $S=-e_1$ 恢复 $h_+$，$N=1$ 时取 $S=0$。第二条配方所需的 $h_-$ 由权重给出。

已知 $h$ 后，两条配方都可按第二个恒等式恢复分母。写 $T'/T=\sum_{j\ge0}t_j X^{-j-1}$，则 $t_0=N-1,\ t_1=S$，且
$$
\begin{aligned}
(2j-1)t_j&=c_{j-1}+(3-2j)U_y t_{j-2}-2(j-2)V_y t_{j-3}\quad(j\ge2),\\
j e_j&=-\sum_{k=1}^j t_k e_{j-k}\quad(j\ge1).
\end{aligned}
$$
取 $t_{-1}=0$。以 $Tf$ 的多项式部分为 $P$，然后对两个恒等式直接清分母，核验多项式系数全部为零。

## 计算说明

代数计算在有限数域中完成。求值与判别整数只用有限和及严格区间。因为 $F$ 的各系数属于 $[0,1]$，设 $\rho=|t|<1$，则 $F,tF'$ 从第 $n$ 项起的余项绝对值之和不超过
$$
\frac{\rho^n}{1-\rho}\left(1+n+\frac{\rho}{1-\rho}\right).
$$
用这个界分别检查 (3) 的第一个整数和 (4) 后的整数判别。实数时第一步由实虚性直接完成。

代码只读取[复算稿的表格解析函数](sun_public_1pi_checks_zh.md)、四卷和[带撇式附录](sun_primed_S_check_zh.md)中的一阶系数表，不读取模方程文件。用 SymPy、python-flint，从这些 Markdown 所在的目录或其上一级运行。保留断言。实际测试使用 Python 3.14、SymPy 1.14 和 python-flint 0.9。程序默认显示 I5 的分子与分母，系数按升幂排列。把末段的 I5 替换为相应式号可输出其他配方。

```python
from pathlib import Path
folder=Path.cwd()
if not (folder/'sun_register_a_zh.md').exists():folder=folder/'notes'
src=(folder/'sun_public_1pi_checks_zh.md').read_text(encoding='utf-8')
exec(src.split(chr(96)*3+'python')[1].split("def tnorm(")[0])
from flint import fmpq_poly as FP, acb
ctx.prec=768
G=readrows(folder)
K={2:16,3:27,4:64}
def g(t):return t*(1-t)
orders={
 'I':[(1,7,2),(3,4,1),(5,3,1),(3,5,1),(2,2,1)],
 'II':[(2,6,1),(2,9,1),(5,6,1),(7,6,1),(3,6,1),(2,39,1),(2,51,1),
     (13,6,1),(17,6,1),(1,35,2),(1,5,1),(1,8,1),(2,30,2),(2,42,2)],
 'III':[(3,1,1),(3,7,2),(3,6,2),(2,6,2),(4,60,8),(3,10,2),(5,6,2),
     (3,14,2),(7,6,2),(3,26,2),(13,6,2),(3,34,2),(17,6,2)],
 'IV':[(3,5,1),(5,9,1),(5,17,1),(3,6,2),(5,6,2),(3,34,2),(3,10,2),
     (3,14,2),(7,6,2),(7,10,2),(5,14,2),(3,26,2),(5,26,2),(13,6,2),
     (17,6,2),(13,10,2),(5,38,2),(19,10,2),(3,1,1),(7,1,1),(7,19,1)],
 'V':[(7,117,2)],
 'aux':[(7,1,1),(5,5,1),(3,3,1)],
}
def cases():
 for i in [*range(128,179),197,210,212]:
  _,label,k,u,M,P,C,*_=G[i-1]
  name=label.split(']')[0][1:]
  j=int(name[len(k):])
  b,c=map(int,u)
  B,A=map(int,P)
  d={'I':2,'II':3,'III':4,'IV':2,'V':3}[k]
  yield name,d,k,(b,c,int(M),A,B,sp.sympify(C)),orders[k][j-1]
 for j,row in enumerate([(90,2,167042,0,1,sp.Rational(68,21)),
                         (18,1,-5120,1,4,8/(3*sqrt(5))),
                         (4,1,-192,1,4,sqrt(2*sqrt(3)/3))]):
  yield 'ABC'[j],2,'IV',row,orders['aux'][j]

def points123(row,d,numeric):
 b,c,M,A,B,C=row
 z=(acb if numeric else sp.Integer)(K[d])/M
 sq=(lambda u:u.sqrt()) if numeric else sp.sqrt
 Delta=z*sq(acb(b*b-4*c) if numeric else b*b-4*c)
 R=sq(1-2*b*z+Delta**2)
 if not numeric:
  E=sp.QQ.algebraic_field(*[a for a in [Delta,R] if not a.is_Rational])
  Delta,R=map(E.from_sympy,[Delta,R])
 one=R**0
 t=one*B/R
 out=((1-R-Delta)/2,(1-R+Delta)/2,one,one*A,t,t)
 if numeric:return out
 x,y=out[:2]
 z=one*K[d]/M
 du=z*z*b/Delta
 dr=z*(b*z-1)/R
 return E,*out,(one*0,(-dr-du)/(2*g(x)),(-dr+du)/(2*g(y)))

def points4(row,numeric):
    b,c,M,A,B,C=row
    T=(arb(16) if numeric else sp.Integer(16))/M
    h=T*(b*b-4*c)
    sq=(lambda x:x.sqrt()) if numeric else sp.sqrt
    j=sq((1+h)**2-4*b*b*T)
    V=sq((1+h+j)/2)
    if M>0:
        u=sq(h)
        R=sq((1+h-j)/2)
        base=[V,u,R]
    else:
        ur=-sq(h*(1+h-j)/2)
        base=[V,ur]
    if not numeric:
        F=sp.QQ.algebraic_field(*[x for x in base if not x.is_Rational])
        h=F.from_sympy(h)
        base=list(map(F.from_sympy,base))
    V=base[0]
    J=2*V**2-1-h
    r2=V**2-J
    one=V**0
    if M>0:
        U,R=base[1:]
        X=(V+U)/(1+R)
        Y=(V-U)/(1+R)
        x=1-X**2 if c>0 else 1-one/X**2
        y=1-Y**2
        W2=one/(1+R)**2 if c>0 else one/(V+U)**2
    else:
        ur=base[1]
        x=(1-(V-ur)/(1-r2))/2
        y=(1-(V+ur)/(1-r2))/2
        W2=one/(1-r2)
    def change(delta,eps):
        dv=(delta-r2*eps)/(2*J)
        dr=(V**2*eps-delta)/(2*J)
        du=delta/(2*h)
        if M>0:
            dx=(V*dv+U*du)/(V+U)-R*dr/(1+R)
            dy=(V*dv-U*du)/(V-U)-R*dr/(1+R)
            if c>0:return -R*dr/(1+R),-2*dx/x,-2*dy/y
            return -(V*dv+U*du)/(V+U),2*dx/x,-2*dy/y
        def arg(t):
            return -(V*dv+t*(du+dr)+(V+t)*2*r2*dr/(1-r2))/(2*(1-r2))
        return r2*dr/(1-r2),arg(-ur)/g(x),arg(ur)/g(y)
    a,j,k=change(h,one)
    out=x,y,W2,A+B*a,B*j,B*k
    if numeric:return out
    return F,*out,change(one*32*b/M,one*2/b)

def get_p():
    # bracketed by 0 and 1/9000. Exact dyadic bisection.
    scale=1<<650
    a,b=0,scale//9000
    def f(t):
        return (((17408*t+69184*scale)*t+44640*scale**2)*t+9376*scale**3)*t-scale**4
    while b-a>1:
        m=(a+b)//2
        if f(m)>0:b=m
        else:a=m
    assert f(a)<0<f(b)
    return arb(a,1)/scale

def values5(a,b,A=277,B=1638):
    S=a+b
    p=a*b
    D=1+4*p*S
    one=a**0
    t=-one/80
    e,f=1-248*t*p,-4*p-248*t*S
    g0,k=2*S-15360*t*t*p,-4-15360*t*t*S
    x,y=a**3,b**3
    def change(i,j):
        det=e*k-f*g0
        ds,dp=(i*k-f*j)/det,(e*j-i*g0)/det
        da=(dp-a*ds)/(b-a)
        return 2*(dp*S+p*ds)/D,3*da*a**2/g(x),3*(ds-da)*b**2/g(y)
    w,I,J=change(62*t*D/3,7680*t*t*D/3)
    return x,y,D,A+B*w,B*I,B*J,change(t*D,124*t*t*D)

def points5(numeric,A=277,B=1638):
    if numeric:
        p=get_p()
        S=(2*p*p-arb(31)/40)/(1+31*p/10)
        D=1+4*p*S
        a=(S+(3*D/5).sqrt())/2
        return values5(a,S-a,A,B)[:6]
    P,U=sp.symbols('P U')
    pol=17408*P**4+69184*P**3+44640*P**2+9376*P-1
    G=sp.groebner([pol,(U**2+P)*(1+31*P/10)-U*(2*P**2-sp.Rational(31,40))],P,U,order='lex',domain=sp.QQ)
    assert len(G)==2 and G[1].as_poly(U).is_irreducible
    assert sp.diff(G[0],P)==1
    F=sp.QQ.alg_field_from_poly(G[1].as_poly(U))
    a=F.unit
    p=F.zero
    for z in (-G[0].subs(P,0)).as_poly(U).all_coeffs():
        p=p*a+F.from_sympy(z)
    b=p/a
    x,y,D,A,bx,by,T1=values5(a,b,A,B)
    assert not (a+b-2*p*p+31*D/40) and not ((a-b)**2-3*D/5)
    return F,x,y,D,A,bx,by,T1

def Edata(d,x):
 w=1-2*x
 if d==2:
  return -(x*x-x+1)/3,-(2-x)*(1+x)*w/27,-w/6,fmpq(-1,2)
 if d==3:
  return (8*x-9)/27,(-54+72*x-16*x*x)/729,(-2*w-1)/12,fmpq(-3,4)
 return -(1+3*x)/3,(18*x-2)/27,(1-3*w)/24,fmpq(-1,4)

def fp(v):
 return FP([fmpq(str(q)) for q in reversed(v)])
def mapdata(d,x,y,L,h):
 xx,yy=fp(x.rep),fp(y.rep)
 l,j=fp(L.rep),fp(h.rep)
 m=fp(x.mod)
 U,V,p,q=Edata(d,xx)
 A,B,t,_=Edata(d,yy)
 return [v%m for v in (A,B,U,V,l,(l*p-t-j)/q)]+[m]

def isomap(D,pkg):
 A,B,U,V,l,s,m=pkg
 r=l*D
 S=s*D
 G=r**2*U%m
 H=r**3*V%m
 O=FP([1])
 # c[j] 是无穷远展开的系数
 c=[FP(),(A-G)/5,(B-H)/7]
 t=[O*(D-1),S]
 e=[O,-S]
 for j in range(2,D+1):
  if j>=3:
   u=sum((c[k]*c[j-1-k] for k in range(1,j-1)),FP())
   z=6*u-2*(j-2)*(2*j-3)*A*c[j-2]-4*(j-3)*(j-2)*B*c[j-3]
   c.append(z%m/(2*(j-2)*(2*j+3)))
  t.append((c[j-1]+(3-2*j)*A*t[j-2]-(2*(j-2)*B*t[j-3] if j>=3 else 0))%m/(2*j-1))
  e.append(-sum((t[k]*e[j-k] for k in range(1,j+1)),FP())%m/j)
 if e[D]:return False
 # 分母 T 为首一，分子 P 取 T*f 的多项式部分
 def mul(a,b):
  u=[FP() for i in range(len(a)+len(b)-1)]
  for i,x in enumerate(a):
   for j,y in enumerate(b):u[i+j]+=x*y
  return [z%m for z in u]
 def diff(p):return [p[i]*i for i in range(1,len(p))] or [FP()]
 def add(*p):
  u=[FP() for i in range(max(map(len,p)))]
  for v in p:
   for i,x in enumerate(v):u[i]+=x
  return u
 def times(p,k):return [z*k%m for z in p]
 T=e[D-1::-1]
 P=mul(e,[O]+c)[:D+1][::-1]
 C=[B,A,FP(),O]
 Tp=diff(T)
 W=add(mul(diff(P),T),times(mul(P,Tp),-1))
 T2=mul(T,T)
 R=add(mul(mul(P,P),P),mul(T2,add(times(P,G),times(T,H))))
 if any(add(mul(C,mul(W,W)),times(mul(T,R),-1))):return False
 L=add(mul(diff(Tp),T),times(mul(Tp,Tp),-1))
 E=add(times(mul(C,L),2),mul(diff(C),mul(T,Tp)),mul([S,-O*D],T2),mul(P,T))
 if any(E):return False
 return P,T

def connection():
 X,t=sp.symbols('X t')
 for d in [2,3,4]:
  U,V,p,q=Edata(d,t)
  q=sp.Rational(int(q.p),int(q.q))
  D=X**3+U*X+V
  s=sp.Rational(1,d)
  r=(s*(1-s)*g(t)-g(t)*sp.diff(p,t)-p**2)/q
  for k,(a,b) in enumerate([(p,q),(r,-p)]):
   P=-g(t)*X**k*sp.diff(D,t)/2
   v=2*a*X-2*b*X**2-(2*P.expand().coeff(X,2)+4*b*U)/3
   assert not (P-(a+b*X+sp.diff(v,X))*D+v*sp.diff(D,X)/2).expand()

def pairtable():
 s=(folder/'sun_primed_S_check_zh.md').read_text(encoding='utf8')
 t={}
 for a in s.split('## 程序的输入约定')[0].splitlines():
  if not re.match(r'^\| [IV]+\d+ \|',a):continue
  k,j,l=(v.strip(' $') for v in a.strip('|').split('|'))
  t[k]=num(j),num(l)
 def p(a,b,c,d):return sp.Rational(a,b),sp.Rational(c,d)
 t.update({'III13':p(823,419054463520,1,24009996),
           'A':p(8,6069,47,2312),'B':p(-1,120,1,20),
           'C':((1-sqrt(3))/12,(2-sqrt(3))/3)})
 return t
jl=pairtable()

# 按次数 D 在无穷远配分母，再由分母的次高项求 h
def geth(E,D,d,x,y,u):
 A,B,U,V,l,s0,m=mapdata(d,x,y,u,x*0)
 if D==1:S=FP()
 else:
  r=l*D
  c=[FP(),(A-r**2*U%m)/5,(B-r**3*V%m)/7]
  for j in range(3,2*D):
   z=6*sum((c[k]*c[j-1-k] for k in range(1,j-1)),FP())
   z-=2*(j-2)*(2*j-3)*A*c[j-2]+4*(j-3)*(j-2)*B*c[j-3]
   c.append(z%m/(2*(j-2)*(2*j+3)))
  mat=[[c[n-j] for j in range(1,D)]+[-c[n]] for n in range(D,2*D-1)]
  for j in range(D-1):
   i=next((i for i in range(j,D-1) if mat[i][j]),None)
   if i is None:return None
   mat[i],mat[j]=mat[j],mat[i]
   a,b,_=mat[j][j].xgcd(m)
   assert a==1
   mat[j]=[v*b%m for v in mat[j]]
   for i in range(D-1):
    if i==j:continue
    f=mat[i][j]
    mat[i]=[(t-f*v)%m for t,v in zip(mat[i],mat[j])]
  if (c[2*D-1]+sum((mat[i][-1]*c[2*D-2-i] for i in range(D-1)),FP()))%m:return None
  S=-mat[0][-1]
 q=Edata(d,fp(x.rep))[3]
 h=q*(s0-S/D)%m
 return E([sp.Rational(int(h[j].p),int(h[j].q)) for j in range(h.degree(),-1,-1)])

def enclosure(t):
 if t.is_Rational:return acb(int(t.p))/int(t.q)
 if t.is_Add:return sum(map(enclosure,t.args),acb(0))
 if t.is_Mul:return math.prod(map(enclosure,t.args),start=acb(1))
 if t==sp.I:return acb(0,1)
 assert t.is_Pow
 a=enclosure(t.base)
 if t.exp.is_Integer:return a**int(t.exp)
 assert t.exp.is_Rational and t.exp.q in (2,4)
 r=a.sqrt()
 if t.exp.q==4:r=r.sqrt()
 return r**int(t.exp.p)

def evaluate(d,data,C=None,b=None):
 x,y,W2,a,bx,by=map(acb,data)
 def pair(t):
  q=abs(t)
  assert q<1
  N=32
  def err(N):return q**N/(1-q)*(1+N+q/(1-q))
  while err(N)>arb('1e-22'):N*=2
  e=arb(0,err(N).upper())
  u=acb(1)
  X=J=acb(0)
  for n in range(N):
   X+=u
   J+=n*u
   u=u*t*((d*n+1)*(d*n+d-1))/(d*(n+1))**2
  return X+acb(e,e),(1-t)*(J+acb(e,e))
 X,J=pair(x)
 Y,K=pair(y)
 if C is None:return X,J,Y,K
 r=arb.pi()*W2.sqrt()*(a*X*Y+bx*J*Y+by*X*K)/enclosure(sp.expand(C**2)).sqrt()
 assert abs(r-1)*2*b<1
 return X,J,Y,K

def solve(case,detail=False):
 name,d,k,row,(D1,D2,b)=case
 def points(num):
  if k=='IV':return points4(row,num)
  if k=='V':return points5(num)
  return points123(row,d,num)
 E,x,y,W2,a,bx,by,T1=points(False)
 C=row[5]
 C2=E.from_sympy(sp.expand(C**2))
 X,J,Y,K=evaluate(d,points(True),C,b)
 r={2:4,3:9,4:1}[d]
 z=E.poly_ring('z').gens[0]
 H=W2*(r*b*b)*(bx+z*by)**2-z*(16*D2*C2)
 for P,_ in H.factor_list()[1]:
  if P.degree()!=1 or (0,) not in P:continue
  u=-P[0,]/P[1,]
  if not u:continue
  assert W2*(r*b*b)*(bx+u*by)**2==u*(16*D2*C2)
  h=geth(E,D1,d,x,y,u)
  if h is None:continue
  plus=isomap(D1,mapdata(d,x,y,u,h))
  if not plus:continue
  v=2*(u*a-by*u*h)/(bx+by*u)+h
  minus=isomap(D2,mapdata(d,x,y,-u,v))
  if not minus:continue
  if detail:
   print(name,"u,h+,h-",*[E.to_sympy(t).expand() for t in (u,h,v)])
   def show(coef):
    c=E([sp.Rational(int(a.p),int(a.q)) for a in reversed(coef.coeffs())])
    return E.to_sympy(c).expand()
   for P,T in (plus,minus):print("P,T (ascending)",list(map(show,P)),list(map(show,T)))
  if k in ('I','II','III') and row[0]**2<4*row[1]:
   U=enclosure(E.to_sympy(u))
   H0=enclosure(E.to_sympy(h))
   z0=X*K-U*J*Y+H0*X*Y
   assert D1*arb.pi()**2*abs(z0)**2*4<r*abs(U)
  w1,x1,y1=T1
  A,B=row[3:5]
  l=B*(x1+u*y1)/(bx+u*by)
  j=w1-l*(a-A)/B-h*(y1-l*by/B)
  if name in jl:
   for value,ref in zip((j,l),jl[name]):assert value==E.from_sympy(ref),(name,ref)
  return name,D1,D2,b
 raise ArithmeticError(name)

if __name__=='__main__':
 if not __debug__:raise RuntimeError('Keep Python assertions enabled.')
 connection()
 done=[solve(t,detail=t[0]=='I5') for t in cases()]
 assert len({t[0] for t in done})==57
 assert len(jl)==54 and set(jl)<={t[0] for t in done}
 print('57 pairs verified, including 54 checks of (j,l)')
```
