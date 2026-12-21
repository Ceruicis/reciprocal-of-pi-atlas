# 哪些权重能给出代数数除以 $\pi$

[总表](sun_public_1pi_index_zh.md) · [两条配方](sun_pairing_I_V_zh.md) · [带撇和高次式的约化](sun_primed_S_zh.md) · [第 466 条的来历](sun_III13_prime_history_zh.md)

**结论。** 把三项式参数、分母底数和求和起点固定。在下面表列的权重空间内，能使级数等于非零代数数除以 $\pi$ 的权重只差一个整体倍数。这适用于 I–V 型的 **54 条主式和 78 条变体**，按各卷的校订值计。另有一个未计入 132 条的应用，旧版 III13′ 不能只改右端。这里用了一个超越数论定理，前面各稿的求值证明可以独立阅读。

## 从配平方到线性无关

取[配平方稿](sun_pairing_I_V_zh.md)的记号。令 $G=W F(x)F(y)$ 为无权和，$\theta=z\,d/dz$ 在乘积公式的变量上作用，最后取给定的代数点。记
$$
w=\frac{\theta W}{W},\qquad X=\frac{\theta x}{x(1-x)},\qquad
Y=\frac{\theta y}{y(1-y)}.
$$
第一条配方给出
$$
\frac{F(y)}{F(x)}\in\overline{\mathbb Q}^{\,\times},\qquad
L(y)=uL(x)-h_+ .
$$
前者也可直接由配方的周期行列式为零看出。两个非零周期在同一个格中共线，故其比为有理数，再除以配方的代数乘子即可。于是
$$
G=\gamma F(x)^2,\qquad
\frac{\theta G}{G}=w-Yh_++(X+uY)L(x)
\tag{1}
$$
且 $\gamma\ne0$ 为代数数。由于配平方稿 (4) 的右端非零，$X+uY\ne0$。

这里使用 G. V. Chudnovsky 关于周期与拟周期的定理，见 [M. Waldschmidt，*Elliptic Functions and Transcendence*，第 166 页推论 31](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf#page=24)。对 Weierstrass 不变量均为代数数的椭圆曲线，若 $\omega$ 是非零周期、$\eta$ 为相应拟周期，则 $\pi/\omega$ 和 $\eta/\omega$ 代数独立。本处 $g_2=-4U_x,\ g_3=-4V_x$ 均为代数数，曲线光滑，$\omega=\pi F(x)$。配平方稿的 $\eta_x=\int\wp_x\,dv$ 与文献的拟周期只差负号。因此 $F(x)$ 与 $L(x)=p_x+q\eta_x/\omega$ 代数独立。

由 (1)，$G$ 与 $\theta G$ 代数独立。又有一条已证主式
$$
 A G+B\theta G=C/\pi,\qquad BC\ne0.
\tag{2}
$$
故 $G,\pi$ 也代数独立。若再有一组代数系数给出另一条一次式，两式消元便知权重必成比例。

还可以再走一步。先在邻域内对乘积公式求导，用高斯方程消去每个因子的二阶及以上导数，最后代入特殊点。每个 $\theta^kG/G$ 都是 $1,L(x),L(y),L(x)L(y)$ 的代数线性组合。于是它是 $L(x)$ 的至多二次多项式。特别地，二阶导数中次数最高的项来自两个因子各微分一次，
$$
 \frac{\theta^2G}{G}=2uXY L(x)^2+c_1L(x)+c_0,\qquad c_0,c_1\in\overline{\mathbb Q}.
$$
54 个主式的 $XY$ 均非零。这里没有对仅在一点成立的关系 $L(y)=u L(x)-h_+$ 求导。结合 (1)、(2)，有
$$
\boxed{\operatorname{span}_{\overline{\mathbb Q}}\{\theta^kG:k\ge0\}
=\operatorname{span}_{\overline{\mathbb Q}}\{G,\theta G,\theta^2G\}
=\operatorname{span}_{\overline{\mathbb Q}}\left\{G,\frac1\pi,\frac1{\pi^2G}\right\}.}
\tag{3}
$$
这三个空间的维数都是 $3$。因此对任意多项式权重，和乘以 $\pi$ 后必为 $aZ+b+c/Z$，其中 $Z=\pi G$，$a,b,c$ 为代数数。它为代数数当且仅当 $a=c=0$。尤其在这些固定的核和分母下，**不存在真正二次的多项式权重**给出代数数除以 $\pi$。分母含 $n+1$ 等因子的有理函数权重另作约化。

## 78 个权重空间

设每一行的权重为下表的固定因子乘上待定多项式 $P(n)$，系数允许取任意代数数。各式的参数和 $k$ 见[逐式表](sun_primed_S_list_zh.md)。末两列的秩由下文计算给出。

| 对象 | 条数 | 固定因子 | $\deg P$ 上界 | $D$ 的秩 | $E$ 的秩 |
|---|---:|---|---:|---:|---:|
| I、II、III 型单撇 | 28 | $n/(n+1)$ | 1 | 2 | 1 |
| I 型双撇 | 5 | $1/(2n-1)^2$ | 2 | 3 | 2 |
| IV 型单撇 | 21 | $1/((n+1)(2n-1))$ | 2 | 3 | 2 |
| I–V 型高次式 | 24 | 原式的 $n^k$ 或 $n^2+1$ | 2 | 3 | 2 |

对 $P$ 的降幂基逐个做[有理微分约化](sun_primed_S_zh.md)，得到
$$
 c_0G+c_1\theta G+c_2\partial_b G+c_3\theta^2G.
$$
这里 $\partial_b$ 的下标指三项式的第一个参数。用[一阶系数表](sun_primed_S_check_zh.md)中的 $\partial_bG=jG+l\theta G$，对应的列为 $(c_0+c_2j,c_1+c_2l,c_3)^{\mathsf T}$。把各列拼为 $D$，令
$$
 E=\begin{pmatrix}B&-A&0\\0&0&1\end{pmatrix}D.
$$
根据 (2)、(3)，权重给出代数数除以 $\pi$ 当且仅当其系数向量在 $\ker E$。表中每个 $E$ 的核均为一维，每个 $D$ 均为列满秩，故非零解的求和值也非零。下方程序同时核对所列权重就在这条直线上，且给出原来的常数。

例如第 337、341 条印出的符号使权重离开这条直线，保留错误的符号便无法只改右端。第 333 条改了三项式参数，属于不同的核，此处对它只断言校正后权重的唯一性。第 344 条漏掉首项，左端与校正值之差为非零整数，也不能通过另选代数常数除以 $\pi$ 来补救。

## 为什么旧版 III13′ 必须改权重

取[第 466 条的记号](sun_III13_prime_history_zh.md)，$G$ 对应 III13，$L(a,b)$ 的权重为 $n(an+b)/(n+1)$。把该稿的 $\partial_b G$ 和 $\theta G$ 两式直接代入，整理为
$$
\begin{aligned}
\pi L(a,b)
={}&\frac{7097090237a+255838792b}{384688920}\,\pi G\\
&+\frac{817(7379a-32b)}{1028580}\sqrt{2451}.
\end{aligned}
$$
因此 $\pi L(a,b)$ 为代数数的充要条件是
$$
7097090237a+255838792b=0,\qquad a,b\in\overline{\mathbb Q}.
$$
在 [v5 第 12 页](https://arxiv.org/pdf/1911.05456v5#page=12) 的 $(a,b)=(710798,-540521)$ 处，$\pi G$ 的系数是 $13118479429381/1028580$。所以原左端乘 $\pi$ 后为超越数。取互素整数并规定最高次项系数为正，唯一可用的权重就是
$$
\boxed{\frac{n(255838792n-7097090237)}{n+1}.}
$$
这也解释了[替代式](sun_III13_prime_history_zh.md)中两个较大整数的由来。

## 复核程序

在本目录或仓库根目录运行。程序读取两份 Markdown 计算附录及其表格。先用区间检查 $X,Y$，再用有理函数检查每一列，最后在代数数域中求秩。这里复用带撇式的消元函数，无需原稿的模方程文件。

```python
from pathlib import Path
folder=Path.cwd()
if not (folder/'sun_register_a_zh.md').exists():folder=folder/'notes'
def src(name):
 return (folder/('sun_'+name+'_zh.md')).read_text(encoding='utf8').split(chr(96)*3+'python')[1]
ns={}
exec(src('pairing_I_V_check').split("def solve(case")[0],ns)
JL=ns['jl']
OP={}
for name,d,kind,row,_ in ns["cases"]():
 if name in ('A','B','C'):continue
 b,c,M,A,B,C=row
 ell={'IV':2,'V':3}.get(kind,1)
 if ell==1:z=ns["points123"](row,d,True)
 elif ell==2:z=ns["points4"](row,True)
 else:z=ns["points5"](True)
 assert B and abs(z[4])>0 and abs(z[5])>0
 OP[name]=(d,ell,b,c,M,(B,A),C)
assert len(OP)==54
K={2:16,3:27,4:64}
r=src('primed_S_check')
exec(r[:r.index('import json,re')])
exec(r[r.index("PP={"):r.index('def calc(key')])
def testspace(key,pol,rhs,k=0,mode=0):
 global ell,P
 d,ell,b,c,M,(B,A),v=OP[key]
 P=4*c-(X-b)**2
 w=Q(K[d],M)*X**ell
 sg=Q(d-1,d*d)
 mm=weights(w,sg,d=7)
 basis=[one,mm[1],vd(0,ell/X),mm[2]]
 R=vd(0,(1-w)/(sg*w))
 L=vd(w-1,2*(w-1))
 L2=vd(1-w,4*(1-w))
 if mode==1:
  vec=[add(vd(-1,1),R),add(one,mul(-1,R))]
 elif mode==2:
  vec=[mul(Q(1,4),add(one,mul(2,L),L2)),mul(Q(1,2),add(L,L2)),L2]
 elif mode==3:
  vec=[mul(Q(1,6),add(mul(3,one),mul(-2,R),L)),mul(Q(1,3),add(L,R)),mul(Q(1,3),add(mul(2,L),mul(-1,R)))]
 else:
  vec=[mm[j] if mode==0 else add(mm[j],mm[j+2]) for j in [k+2,k+1,k]]
 res=reducevecs(F(1),w,basis,vec,3,sg=sg)
 assert all(z is not None for z in res)
 j0,l0=JL[key]
 def tocol(z):
  a,h,t,e=[T(str(i))for i in z]
  return [a+t*j0,h+t*l0,e]
 D=S.Matrix([tocol(z) for z in res]).T
 N0=S.Matrix([[B,-A,0],[0,0,1]])*D
 rt=(N0*S.Matrix(pol)).applyfunc(simp)
 assert rt==S.zeros(2,1)
 assert D.rank()==len(pol) and N0.rank()==len(pol)-1
 assert simp((D*S.Matrix(pol))[1]*v-B*sp(rhs))==0
 return len(pol)-N0.rank()
from collections import defaultdict
groups=defaultdict(list)
for tag,(pol,rhs) in PP.items():
 if tag.endswith("'"):
  key=tag.rstrip("'")
  mode=2 if tag.endswith("''") else (3 if key.startswith("IV") else 1)
  ans=testspace(key,pol,rhs,mode=mode)
  groups[mode,ans].append(tag)
for tag,(k,a,b,c,rhs) in SP.items():
 ans=testspace(tag[:-1],[a,b,c],rhs,k,4 if tag=='V1c' else 0)
 groups[0,ans].append(tag)
assert [len(groups[i,1]) for i in (1,2,3,0)]==[28,5,21,24]
assert testspace("III13",[255838792,-7097090237],"58796347818*sqrt(2451)/35",mode=1)==1
print("54 + 28 + 5 + 21 + 24, plus the replacement for III13'")
```
