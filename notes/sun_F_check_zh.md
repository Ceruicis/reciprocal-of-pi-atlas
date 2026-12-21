# $F_n(X)$ 配方的精确核验

[专题索引](sun_public_1pi_index_zh.md) · [打开图谱](https://ceruicis.github.io/reciprocal-of-pi-atlas/#sun)

[正文和记号](sun_F_square_zh.md)　[两个数域中的配方](sun_F_radicals_zh.md)

从本目录运行。只需 Python、SymPy 和 python-flint。复用[带撇式计算附录](sun_primed_S_check_zh.md)开头的有理函数运算、超几何递推和消元。这里的代码不读搜索时的中间文件。

- 数据字典的前四项是 $X,M,A,B$。最后一项是主项的根式标识，核验时从配方重新计算平方类，不用这一项。
- 函数 `pts` 逐行给出 $r_1,r_2$。其中 $p(t)=(b-4t^3)/(3t-a)$，式中 $t$ 是有理函数。输出依次为行号、权重序号、乘数和边界。序号零是线性主式。
- `polytest` 逐次用 Schur 判据检查 $4a^3-27b$ 在闭单位圆盘无零点。`nz` 按 Sturm 定理检查闭实区间。每次消元后都在有理函数域中代回等式。
- 高次多项式的系数按次数递增排列。第 9 行还附带三条零和，未计入 $1/\pi$ 级数。

```python
from pathlib import Path
# Read the rational arithmetic and the Gauss connection from the companion note.
source=Path('sun_primed_S_check_zh.md').read_text(encoding='utf-8').split(chr(96)*3+'python')[1]
exec(source[:source.index('from sympy import Rational')])
from sympy import Rational as T,sqrt,sympify as sp,factor as f
dat={i+1:(v,v*v,A,C,d) for i,(v,A,C,d) in enumerate([(-9,7,2,3),(-20,9,2,1),(36,95,13,15),(-64,310,49,15),(196,495,53,7),(-324,13685,1474,5),(1296,3245,268,2),(5776,6420,443,95)])}
dat.update({9:(-324,2160,357,103,1),10:(486,3645,1,0,1),11:(-324,-1728,6,1,0),12:(-20,-160,4,1,0),13:(-2160,27648,1290,289,15),14:(12096,276480,804,49,15),15:(T(-27,8),T(135,2),24,5,6)})
def coeffs(i):
    v,m,*_=dat[i]
    a=1-4*v*u/m;b=16*u/m
    return a,b

def sqroot(v):
    c,d=(v.n,v.d)
    def g1(t):
        s,F=t.factor()
        assert all(j%2==0 for h,j in F)
        return T(str(s)), math.prod([h**(j//2) for h,j in F],start=Poly([1]))
    (a,A),(b,B)=map(g1,[c,d])
    z=a/b
    D=S.prod(k for k,e in S.factorint(int(z.p*z.q)).items() if e%2)
    l=S.sqrt(z/D)
    G=F(A,B)*F(l)
    assert not (G**2*int(D)-v)
    return D,G
def plus(s):
    return S.sign(s.as_leading_term(u).subs(u,1))
def cvector(k,r0):
    a,b=map(F,coeffs(k));r=F(r0)
    h=(a*r+b)**2+r**3
    D,H=sqroot(h/P)
    assert D
    hs=f(H.expr())
    s=int(plus(hs))
    if s<0:H=-H;hs=-hs
    R=h.D()/h;Z=P*H
    j=-R
    l=2*a*a.D()+3*r.D()-(a**2+r)*R
    t=2*(a*b).D()+2*a*a*r.D()-2*a*b*R+r*l
    A=Z*(a*t-b*l)/(2*a*b**2)
    C=Z*(-2*a**4*t+2*a**3*b*l-2*a**2*b**2*j+12*a*b*t-9*b**2*l)/(6*a*b**3)
    return (A,C),hs,D
def jets(i,d=5):
    a,b=map(F,coeffs(i))
    w=27*b/(4*a**3);h=1/a-1
    wk=[w]+[w*(math.comb(j+2,2)*h**j+math.comb(j+1,2)*h**(j-1)) for j in range(1,d+1)]
    Y=moments(wk,[h**j for j in range(d+1)],d,Q(2,9))
    return a**2,w,Y
polys={9:[[0,-200413,-27417879,3750642],[0,0,-249182264449,44777877957,7297838982],[0,0,0,1636493480946725,-604571242044753,1296246139663698],[-66987,-234124,-266193,36414],[0,7732736,29646217,40060179,30114378],[0,0,-7684943257,356871786301,-131104215018,281579848704]],15:[[0,-559,-10980,1440],[0,0,37303,-99894,6192],[0,0,0,241469595,-1995628400,93108288]]}

def polytest(i):
    a,b=coeffs(i)
    assert a.subs(u,1)>0 and a.subs(u,-1)>0
    L=S.Poly(4*a**3-27*b,u).all_coeffs()[::-1]
    while len(L)>1:
        assert abs(L[0])>abs(L[-1])
        L=[L[0]*k-L[-1]*l for k,l in zip(L,L[::-1])][:-1]
for i in dat:polytest(i)
def nz(g):
    g=S.Poly(g,u)
    return not g.is_zero and g.count_roots(0,1)==0
def pts(i):
    return {
        1:['-16*u/81', '-(4*u - 3)/(9*u)'],
        2:['-u/25', 'p((2*u - 5)/(5*(2*u + 1)))'],
        3:['-u/81', 'p(-(2*u - 3)/9)'],
        4:['-u/256', 'p((11*u - 16)/(16*(4*u + 1)))'],
        5:['-u/2401', 'p(-(8*u**3 - 420*u**2 + 2450*u - 2401)/(49*(20*u**2 + 196*u + 147)))'],
        6:['-u/6561', 'p(-(8*u**3 + 3204*u**2 - 20250*u + 19683)/(81*(8*u**3 + 324*u**2 + 2070*u + 243)))'],
        7:['-u/104976', 'p(-(81*u**5 - 31266*u**4 + 2098364*u**3 - 26707842*u**2 + 78471747*u - 57395628)/(324*(115*u**4 + 34982*u**3 + 1013452*u**2 + 1984554*u + 531441)))'],
        8:['-u/2085136', 'p(-(256*u**7 - 500992*u**6 + 221541007*u**5 - 22531917885*u**4 + 538614738185*u**3 - 3513081832903*u**2 + 7214768126636*u - 4347792138496)/(1444*(48*u**6 + 691296*u**5 + 244268845*u**4 + 7821832125*u**3 + 56175518655*u**2 + 56526864071*u + 9032809152)))'],
        9:['u*(2*u - 5)/675', 'p(-(2*u - 5)/(15*(2*u + 1)))'],
        10:['-16*u*(4*u + 5)/18225', 'p((8*u - 9)/9)'],
        13:['u*(u - 4)/6912', 'p(-(875*u**2 + 2460*u - 5184)/(48*(500*u**2 + 1025*u + 324)))'],
        14:['-u*(u + 5)/86400', '-(452984832*u**7 - 6794772480*u**6 + 42107801600*u**5 - 138963968000*u**4 + 264703680000*u**3 - 290433600000*u**2 + 170688515625*u - 41518828125)/(172800*u*(16*u**2 - 2480*u - 2025)**2)'],
        15:['p((u - 3)/3)', '-(512*u**2 - 1175*u + 675)/(27*(4*u - 5)**2)']
    }[i]
targets={1:'9*sqrt(3)/5',2:'4',3:'18*sqrt(15)',4:'32*sqrt(15)',5:'70*sqrt(7)',6:'1944*sqrt(5)',7:'1215/sqrt(2)',8:'1292*sqrt(95)/9',9:'90',10:'10/3',13:'96*sqrt(15)',14:'120*sqrt(15)',15:'3*(5*sqrt(6)+4*sqrt(15))/2'}
higher={9:['6028830','56371645440','-56023236343530/7','0','0','0'],15:['3*(4255*sqrt(6)+5904*sqrt(15))/8','-3*(168935*sqrt(6)+171648*sqrt(15))/64','3*(3562267392*sqrt(15)-403810135*sqrt(6))/128']}
def verify(i):
    a,b=coeffs(i)
    ys=[];phi=[]
    for formula in pts(i):
        r=sp(formula,locals={'u':u,'p':lambda t:f((b-4*t**3)/(3*t-a))})
        vec,H,d=cvector(i,r)
        ys.append(vec)
        assert (r+a**2/3).subs(u,1)>0
        if d<0:
            assert r.subs(u,0)==0
            assert all(nz(g) for g in f(r+a**2/3).as_numer_denom())
            phi.append(0)
        elif r.subs(u,0)==-1:
            assert nz(f(r).as_numer_denom()[1])
            assert all(nz(g) for g in f(H).as_numer_denom())
            phi.append(1/sqrt(d))
        else:
            assert f(u*r).subs(u,0)>0 and nz(f(u*r).as_numer_denom()[1])
            assert all(nz(g) for g in f(u**2*H).as_numer_denom())
            phi.append(-1/sqrt(d))
    a2,w,Y=jets(i)
    _,_,A,B,_=dat[i]
    ps=[[B,A]]+polys.get(i,[])
    ts=[add(*(mul(z,h) for z,h in zip(p,Y))) for p in ps]
    out=reducevecs(a2,w,ys,ts,extra=4,sg=Q(2,9),returnh=True,addD=P.n*a2.n)
    for j,(soln,t) in enumerate(zip(out,[targets[i]]+higher.get(i,[]))):
        assert soln is not None
        m,h=soln
        assert S.simplify(sum(T(str(r))*s for r,s in zip(m,phi))-sp(t))==0
        print(i,j,m,phi)
for i in targets:verify(i)
```
