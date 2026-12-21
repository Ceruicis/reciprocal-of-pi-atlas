# 四卷清单的复算与原式偏差

[总表](sun_public_1pi_index_zh.md) · [第 1–188 行](sun_register_a_zh.md) · [第 189–320 行](sun_register_bc_zh.md) · [第 321–424 行](sun_register_de_zh.md) · [第 425–466 行](sun_register_h_zh.md)

下方程序直接读取四卷 Markdown 的表格，重新计算 $\sum U_n h(n)P(n)/M^n$，不需另附数据。四卷中的 11 个“校”字已对应修正后的式子。最后一行列出替代式。下表第 466 行一栏复现原文的偏差，最后一栏核算[同核替代式](sun_III13_prime_history_zh.md)。

## 两轮核对

设 $S$ 为数值部分和或下述加速和，记录
$$
E=\frac{|\pi S-\Lambda|}{\max(1,|\Lambda|)}.
$$

| 工作精度 | 第 1–466 行共取项数 | 第 1–465 行最大的 $E$ | 最大值所在行 | 第 466 行原值 | 替代式 |
|---|---:|---:|---:|---:|---:|
| 315 位二进制 | 1,025,299 | $3.825\times10^{-72}$ | 370 | 0.0635576 | $1.30\times10^{-85}$ |
| 430 位二进制 | 1,264,919 | $1.947\times10^{-91}$ | 370 | 0.0635576 | $1.30\times10^{-105}$ |

小量向上取整。总取项数不含替代式的重复计算。第二轮用项最多的是第 140 行 II9，直接取 354,524 项。

**误差的含义。** 这里记录数值差，用于发现错录。代码有取中点的步骤，截断位置按指数增长率估计。一部分有限和以开头的整数值拟合递推，再用中段和末项的直接和复核。[另一份严格区间程序](sun_public_1pi_intervals_zh.md)单独给出有保证的尾和上界。各恒等式的证明和原式的反证见四卷中所链接的专稿。

**条件收敛。** 第 56、286、465 行用有限加权平均。令 $S_j$ 为到 $n=j$ 截止的部分和，取
$$
\sum_{i=0}^{(m-1)e}[X^i]\left(\frac{1+X+\cdots+X^{m-1}}m\right)^e S_{2p+i}.
$$
两轮中 $p=72,92$。第 56、286 行取 $(m,e)=(2,5p)$，第 465 行取 $(24,3p)$。把平均改写成对单项加权，就得到代码的 `conditional`。这些权重非负，平均所用的各部分和都在 $2p$ 之后，原级数收敛时平均也收敛到同一个值。

## 逐项还原未校正的写法

本表给出原文左端减原文右端，未乘 $\pi$。起点不同的两行是精确差值。第 77 行的原值本就带有问号，原作者在后文注明了正确常数。第 437、438 行的偏差互为相反数。

| 行 | 所引版本的位置 | 差值或近似值 |
|---:|---|---:|
| 77 | [1102.5649 (4.11)](sun_early_cauchy_zh.md) | $-0.000128333272932$ |
| 86 | [同文 (4.20)](sun_early_cauchy_zh.md) | $14.9226354361$ |
| 250 | [1911.05456 (5.1)](sun_zagier_zh.md) | $-1$ |
| 319 | [2009.04379 (5.7)](sun_F_square_zh.md) | $-6.81643965829$ |
| 333 | [2110.03651 II12S](sun_primed_S_zh.md) | $2631501.26926$ |
| 337 | [同文 7.3 第二式](sun_primed_S_zh.md) | $53756.9495793$ |
| 341 | [同文 7.5 第一式](sun_primed_S_zh.md) | $-2353595.25228$ |
| 344 | [同文 7.5 末式](sun_primed_S_zh.md) | $-6234077522125$ |
| 387 | [同文 8.5 第一式](sun_F_square_zh.md) | $2265131.41089$ |
| 437 | [1102.5649v19 (4.25)](sun_early_cauchy_history_zh.md) | $-18.0327423121$ |
| 438 | [同文 (4.26)](sun_early_cauchy_history_zh.md) | $18.0327423121$ |
| 466 | [1911.05456v5 III13′](sun_III13_prime_history_zh.md) | $5751160.15233$ |

## 可运行的核验代码

Python 3.10 以上，使用 SymPy 和 python-flint。在四卷所在目录或仓库根目录运行。`compute(i)` 依次返回序号、核名、取项数、$E$、最后八项的绝对值之和、估计的指数比、$\pi S$ 和 $\Lambda$。最后八项按加速前的原项计。`fixed=1` 在上表 12 行中恢复原文后返回有符号的差值。第 466 行用 `fixed=0` 复现原文误差，用 `fixed=2` 检查图谱中的替代式。

```python
import math,cmath,re
import sympy as sp
from sympy import sqrt,sympify
from pathlib import Path
from flint import arb,fmpq,fmpz,fmpz_poly,fmpz_mat,ctx

# 从四张 Markdown 表解析数值，输入只允许本表用到的算术符号
def clean(s):
    t=re.sub(r'\\(?:begin|end)\{(?:aligned|gathered)\}', '', s)
    return t.replace(' ','').replace(r'\\','').replace('&','').replace(r'\cdot','*').replace(r'\frac',r'\f')
def num(t):
    t=clean(t)
    def blk(y):
        if y[0]=='{':
            s,r=multi(y[1:])
            assert r[0]=='}', (y,s,r)
            return s,r[1:]
        if y.startswith('\\f'):
            a,y=blk(y[2:]);b,y=blk(y)
            return '(('+a+')/('+b+'))',y
        if y.startswith('\\sqrt'):
            if y[5]=='[':
                j=y.index(']');d=str(int(y[6:j]));a,y=blk(y[j+1:]);return '(('+a+')**(1/'+d+'))',y
            a,y=blk(y[5:])
            return 'sqrt('+a+')',y
        if y.startswith('\\root'):
            d,y=blk(y[5:]);a,y=blk(y)
            return '(('+a+')**(1/'+d+'))',y
        if y.startswith('\\pi'):return 'pi',y[3:]
        if y.startswith('('):
            s,r=multi(y[1:])
            assert r[0]==')',(y,s,r)
            return '('+s+')',r[1:]
        if y[0] not in '0123456789nv':raise ValueError(y)
        return y[0],y[1:]
    def multi(s):
        t='';last=False
        while s and s[0] not in '})':
            if s[0] in '+-*/':
                t+=s[0];s=s[1:];last=False;continue
            if s[0]=='^':
                r,s=blk(s[1:])
                t+='**('+r+')';last=True;continue
            if s[0].isdigit():
                r=re.match(r'\d+',s)[0];s=s[len(r):]
            else:r,s=blk(s)
            t+=('*' if last else '')+r;last=True
        return t,s
    h,r=multi(t)
    assert not r,(h,r)
    return sympify(h)

def readrows(folder):
 rows=[]
 v=(145+30*sqrt(6))**sp.Rational(1,3)+(145-30*sqrt(6))**sp.Rational(1,3)
 labels={r'f_+':'f+',r'f_-':'f-',r'\beta':'be',r'\tilde g':'g',r'g':'g1'}
 for u in ('a','bc','de','h'):
  md=(folder/('sun_register_'+u+'_zh.md')).read_text(encoding='utf8')
  for line in md.splitlines():
   if not re.match(r'\| \d+ \|',line):continue
   i,l,k,m,*w,y,o=(e.strip(' $') for e in line.strip('|').split('|'))
   assert int(i)==1+len(rows) and len(w) in (1,2)
   k,_,x=k.partition('(')
   k=labels.get(k,k)
   k=k.replace(r'\mathcal P','P').replace(r'\mathcal{','c').replace(r'\mathrm{','').replace('}','').replace('_{','').replace('_','')
   xs=list(map(lambda a:str(num(a)),x[:-1].split(','))) if x else []
   p=list(map(str,sp.Poly(num(w[-1]),sp.Symbol('n')).all_coeffs()))
   h=str(num(w[0])) if len(w)>1 else '1'
   val=num(y).subs(sp.Symbol('v'),v)
   rows.append((u,l,k,xs,str(num(m)),p,str(val),'',o,int('校' in o)+2*int('替' in o),h))
 assert len(rows)==466
 return rows
def tnorm(b,c):return abs(b)+2*math.sqrt(c) if c>=0 else math.sqrt(b*b-4*c)
def norm(k,xs):
 x,y,z,w=(list(map(lambda v:float(fmpq(v)),xs))+[None]*4)[:4]
 if k in ['cU','cV','cY','cZ']:return 1
 if k=="F":
  a,b=map(int,(fmpq(xs[0]).p,fmpq(xs[0]).q))
  return 4*max(float(abs(r))/b for r,d in fmpz_poly([-a**3,3*a**2,-3*a-27*b,1]).complex_roots())
 if k in ['I','II','III','IV','V','VI','VII','Z','f','g1','be','w']:
  return {'I':16,'II':27,'III':64,'IV':16,'V':27,'VI':1,'VII':4,'Z':8,'f':8,'g1':9,'be':(11+math.sqrt(125))/2,'w':math.sqrt(27)}[k]*tnorm(x,y)**{'IV':2,'V':3,'VI':3,'VII':2}.get(k,1)
 if k=='VIII':return tnorm(x,1)*tnorm(y,z)**2
 if k in ('IX','X'):return 4*tnorm(x,y)*tnorm(z,w)**(1 if k=='IX' else 2)
 if k=='A':
  v=fmpq(xs[0]);a,b=int(v.p),int(v.q)
  return 4*max(float(abs(r))/b for r,d in fmpz_poly([(a-b)*b*b,16*a*a-20*a*b+3*b*b,-8*a-3*b,1]).complex_roots())
 if k=='B':return 16*max(1,abs(x),abs(x+1))
 if k=='C':return 64*max(1,abs(x))
 if k=='D':return 16*max(4,abs(x))
 if k=='P':return 16*abs(2+cmath.sqrt(4+x))
 if k=='W':return max(16*abs(x),4*abs(cmath.sqrt(1+x)+cmath.sqrt(x))**2)
 if k=='f+':return 16*(1+x)
 if k=='f-':return 16*math.sqrt(1+x*x)
 if k=='g':return 4*abs(1+2*cmath.sqrt(x))**2
 if k=='o':return 56  # conservative for truncation, exact base 24+8*sqrt(10)
 if k=='S':return 4*tnorm(1,x)
 if k=='Db':return (1+math.sqrt(2/x))**4
 return {'Do':16,'Y':16,'Cf':32,'A3':17+12*math.sqrt(2),'t':27,'U3':108,'U4':256,'U6':1728,'G4':432,'G11':27648,'G12':1024/432}[k]
def mfloat(v):
 from sympy import sympify
 return float(sympify(v).evalf(40))
from flint import fmpq_poly
def Tseq(x,y,N):
 f=[fmpz(1),fmpz(x)]
 d=x*x-4*y
 for n in range(2,N):f.append(((2*n-1)*x*f[n-1]-(n-1)*d*f[n-2])//n)
 return f
def combs(N):
 C=[fmpz(1)]
 for n in range(1,N):C.append(C[-1]*(4*n-2)//n)
 return C
def simple(k,N):
 zz={'Z':(12,4,-32),'f':(7,2,8),'g1':(10,3,-9),'be':(11,3,1),'w':(9,3,-27)}
 if k not in zz:return
 a,b,c=zz[k]
 q,p=fmpz(0),fmpz(1)
 for i in range(N):
  yield p
  q,p=p,(((a*i*(i+1)+b)*p+c*i*i*q)//(i+1)**2)
def ck(k,x,n):
 one=fmpz(1)
 if k=='Db':
  h=x;P=[];C=one
  for j in range(n+1):
   P.append(C*C*h**(n-j))
   C=C*(n-j)//(j+1)
  return sum(u*sum(v*fmpz.bin_uiui(i+j,i) for j,v in enumerate(P)) for i,u in enumerate(P))
 a,b=x; c=one
 res=fmpz(0)
 if k in ('W','F'):
  c=a**n
  for j in range(n+1):
   if k=='W':
    res+=fmpz.bin_uiui(n+j,2*j)*fmpz.bin_uiui(2*j,j)**2*fmpz.bin_uiui(2*(n-j),n-j)*a**j*b**(n-j)
   else:
    res+=fmpz.bin_uiui(n,j)*fmpz.bin_uiui(n+2*j,2*j)*fmpz.bin_uiui(2*j,j)*a**(n-j)*b**j
  return res
 for j in range(n+1):
  if k=="S":res+=c*c*a[j]*a[n-j]
  elif k=='f+' or k=='f-':
   if j*2>=n:res+=c*c*fmpz.bin_uiui(2*j,n)*a**(2*j-n)*b**(2*(n-j))*(-1 if k=='f-' and j%2 else 1)
  elif k=='g':res+=c*c*fmpz.bin_uiui(2*j,j)*a**j*b**(n-j)
  elif k=='A':res+=c*c*fmpz.bin_uiui(n+j,j)*a**j*b**(n-j)
  elif k=='o':
   if j*2>=n:res+=c*fmpz.bin_uiui(2*j,n)*fmpz.bin_uiui(2*j,j)*fmpz.bin_uiui(2*n-2*j,n-j)*3**(2*j-n)
  elif k=='B':res+=c*fmpz.bin_uiui(2*j,j)*fmpz.bin_uiui(2*(n-j),n-j)*a**(n-j)*b**j
  elif k=='P':
   if j*2>=n:res+=fmpz.bin_uiui(2*j,j)**2*fmpz.bin_uiui(j,n-j)*a**(n-j)*b**j
  else:raise ValueError(k)
  c=c*(n-j)//(j+1)
 return res
def reca(z,lo=2):
 # f[j]=sum(c_j*n^d)...
 for length in range(lo,8):
  for d in [2,3,4,5,6,7]:
   count=(length+1)*(d+1)
   if count+length+6>len(z):break
   mat=fmpz_mat([[z[n-j]*n**e for j in range(length+1)for e in range(d+1)] for n in range(length,length+count+4)])
   W,t=mat.nullspace()
   if not t:continue
   w=[W[i,0] for i in range(count)]
   if not any(w[:d+1]):continue
   g=math.gcd(*w)
   if g!=1:w=[v//g for v in w]
   ps=[fmpz_poly(w[j:j+d+1]) for j in range(0,count,d+1)]
   if all(not sum(p(n)*z[n-j] for j,p in enumerate(ps)) for n in range(length+count+4,len(z))):return ps
def gen2(k,xs,N):
 x=fmpq(1) if not xs else fmpq(xs[0]);a=x.p;b=x.q
 y=(a,b)
 if k=="Db":y=a;b=a*a
 elif k=="S":y=(Tseq(1,a,N),1)
 elif k in ('f+','f-'):b=x.q
 elif k=='o':b=1
 r=min(N,65)
 z=[ck(k,y,i) for i in range(r)]
 if N>r:
  ps=reca(z)
  if ps is None:
   print('direct needed',k,xs,N);z.extend(ck(k,y,i) for i in range(r,N))
  else:
   for i in range(r,N):
    c=-sum(p(i)*z[i-j] for j,p in enumerate(ps) if j)
    v,r1=divmod(c,ps[0](i))
    assert not r1
    z.append(v)
   for i in [N//2,N-1]:assert z[i]==ck(k,y,i)
 return z,b


def Bseq(k,N):
 a,b=arb(0),arb(1)
 for n in range(N):
  yield b
  m=n*(n+1)
  if k=='Y':x,y=2*(2*n+1)*(3*m+1),4*n*(4*n-1)*(4*n+1)
  elif k=="Do":x,y=2*(2*n+1)*(5*m+2),-64*n**3
  elif k=="A3":x,y=(2*n+1)*(17*m+5),-n**3
  elif k=='t':x,y=(2*n+1)*(13*m+4),3*n*(3*n-1)*(3*n+1)
  a,b=b,((b*x+a*y)/(n+1)**3).mid()
def ts(x,y,N):
 a,b=arb(0),arb(1);d=x*x-4*y
 for n in range(N):
  yield b
  a,b=b,((b*((2*n+1)*x)-a*(n*d))/(n+1)).mid()
def products(k,x,N):
 from itertools import islice
 def tr(x,y,p=1):return islice(ts(x,y,N*p),0,None,p)
 b,c,X,Y=([int(fmpq(v).p)for v in x]+[1]*4)[:4]
 if k in ('I','II','III','IV','V'):
  d,p={'I':(2,1),'II':(3,1),'III':(4,1),'IV':(2,2),'V':(3,3)}[k]
  u=arb(1)
  for n,t in enumerate(tr(b,c,p)):
   yield t*u
   u=(u*((d*n+1)*(d*n+d-1)*{2:4,3:3,4:4}[d])/(n+1)**2).mid()
 elif k=='VI':
  for t in tr(b,c):yield t*t*t
 elif k=='VII':
  for c0,t in zip(combs(N),tr(b,c)):yield c0*t*t
 elif k=='VIII':
  for t,v in zip(tr(b,1),tr(c,X)):yield t*v*v
 elif k=='IX' or k=='X':
  for c0,t,v in zip(combs(N),tr(b,c),tr(X,Y,1 if k=='IX' else 2)):yield c0*t*v
 elif k=='Cf':
  for c0,a in zip(combs(N),simple('f',N)):yield c0*a
 elif k in ('Z','be','f','w','g1'):
  for t,a in zip(tr(b,c),simple(k,N)):yield t*a
 elif k in ('U3','U4','U6','G4','G11','G12'):
  for i in range(N):
   cn=fmpz.bin_uiui(2*i,i)
   if k=='U3':yield cn**2*fmpz.bin_uiui(3*i,i)
   elif k=='U4':yield cn**2*fmpz.bin_uiui(4*i,2*i)
   elif k=='U6':yield cn*fmpz.bin_uiui(3*i,i)*fmpz.bin_uiui(6*i,3*i)
   elif k=='G4':yield fmpz.bin_uiui(3*i,i)**2*fmpz.bin_uiui(4*i,i)
   elif k=='G11':yield fmpz.bin_uiui(3*i,i)*fmpz.bin_uiui(6*i,3*i)**2
   elif k=='G12':yield arb(cn**5)/(fmpz.bin_uiui(3*i,i)*fmpz.bin_uiui(6*i,3*i))
 elif k=='D':
  z=arb(fmpq(x[0])*4)
  z2=z*z
  a=arb(1);f=arb(1);g=h=arb(0)
  for i in range(N):
   yield a*f
   a=(a*(4*i+2)/(i+1)).mid()
   c1=(2*i*i+i)*z+z/2+4*(2*i+1)**2
   j=i-1
   c2=-z2*(2*j+1)**2/4-16*z*(2*j*j+3*j+1.5)
   c3=16*z2*(i-1)**2
   f,g,h=((c1*f+c2*g+c3*h)/(i+1)**2).mid(),f,g
 elif k.startswith('c'):
  d=int(x[0]);r,s={'cU':(2,2),'cV':(d,2),'cY':(1,d-1),'cZ':(1,d+1)}[k]
  def hyper(a,b):
   f=fmpq(1);z=[]
   for i in range(N):
    z.append(f)
    f=f*(2*d*i+a)*(2*d*i+b)/(2*d*(i+1))**2
   return fmpq_poly(z)
  product=hyper(r,s)*hyper(2*d-r,2*d-s)
  for i in range(N):yield product[i]
 elif k=='C':
  xx=fmpq(x[0]);B=combs(N);g=[];f=[];a=fmpz(1)
  for i in range(N):
   g.append(a*B[i]**2);f.append(g[-1]*xx**i);a*=i+1
  product=fmpq_poly(f)*fmpz_poly(g)
  a=fmpz(1)
  for i in range(N):
   yield product[i]*B[i]/a;a*=i+1
 elif k in ('Do','Y','A3','t'):yield from Bseq(k,N)
 elif k in ('g','f-','f+','o','W','A','B','P','S','Db','F'):
  vals,b=gen2(k,x,N)
  f=arb(1)
  for v,m in zip(vals,combs(N)):
   yield v*f if k in ('W','S','Db','o') else v*f*m
   f=(f/b).mid()
 else: raise ValueError(k)
def ar(v):
 if ('sqrt' not in v and '**' not in v and ' ' not in v):return arb(fmpq(v))
 from sympy import sympify
 return arb(str(sympify(v).evalf(ctx.dps+7)))
def conditional(m,e,j):
 w=(fmpz_poly([1]*m)**e)
 q=arb(1)/m**e
 su=fmpz(m)**e
 for _ in range(j+1):yield arb(1)
 for k in range(w.degree()):
  su-=w[k];yield su*q
def compute(i,bits=430,target=92,fixed=0):
 ctx.prec=bits
 src,tag,k,x,m,P,C,g,old,err,h=G[i-1]
 if fixed==1:
  if i==77:C='5/4'
  if i==86:C='16/sqrt(3)'
  if i==333:x=['40','1548']
  if i==337:P=['2733056','-1413552','1735253']
  if i==341:P=['24501204','511623432','17450401']
  if i==387:P=['3750642','0','-27618292']
  if i==437:C='64'
  if i==438:C='3*sqrt(6)'
 if i==466 and fixed in (0,1):
  P,C=['710798','-540521'],'5742041*sqrt(2451)'
 M=ar(m);p=[ar(u) for u in P];L=ar(C)
 r=norm(k,x)/abs(float(M))
 if r<.99999999:
  N=max(65,int((target+13)*(-math.log(10))/math.log(r))+11)
  w=[1]*N
 else:
  me={465:(24,3*target),286:(2,5*target),56:(2,5*target)}
  j,e=me[i];w=list(conditional(j,e,2*target));N=len(w)
 if fixed>2:N=fixed;w=[1]*N
 im=(1/M).mid()
 S=arb(0);last=arb(0);f=arb(1)
 if h!='1':
  num1,den1=sp.fraction(sp.cancel(sp.sympify(h)))
  a1,a2=[list(map(int,sp.Poly(vv,sp.Symbol('n')).all_coeffs())) for vv in (num1,den1)]
  def at(z,n):
   u=0
   for c in z:u=u*n+c
   return u
 for n,(wt,a) in enumerate(zip(w,products(k,x,N))):
  pol=p[0]
  for y in p[1:]:pol=pol*n+y
  if h!='1':pol*=arb(at(a1,n))/at(a2,n)
  y=f*a*pol
  if fixed==1:
   if i in (250,344) and n==0:y=arb(0)
   if i==319:y/=fmpz.bin_uiui(2*n,n)
  S+=y*wt
  f=(f*im).mid()
  if n>N-9:last+=abs(y)
 assert n==N-1
 a=abs(S*arb.pi()-L)/max(1,abs(L))
 if fixed==1:return float(S-L/arb.pi())
 return [i,k,N,float(a),float(last),float(r),float(S*arb.pi()),float(L)]

if __name__=='__main__':
 folder=Path.cwd()
 if not (folder/'sun_register_a_zh.md').exists():folder=folder/'notes'
 G=readrows(folder)
 print('i, kernel, terms, residual, last8, rho, pi*LHS, expected')
 for bits,order in [(315,72),(430,92)]:
  result=[compute(i,bits,order) for i in range(1,467)]
  print(bits,'bits',sum(t[2] for t in result),'terms, max (1:465)',max(result[:-1],key=lambda r:r[3]))
  print('466',result[-1])
  print('replacement',compute(466,bits,order,2))
 for i in (77,86,250,319,333,337,341,344,387,437,438,466):
  print(i,'original difference',compute(i,430,92,1))
```
