"""Render the 20 formulas from the same coefficients as the verifier."""
from verify import records,sum_check
from pathlib import Path
import math
# Exact optional cube factorizations of M
cub={1:(1,1023,0),2:(1,-300,0),3:(1,-258,0),4:(4,63,0),5:(1,645,0),6:(1,-34,0),7:(1,33,0),8:(1,60,0),9:(1,412836,180336),10:(1,9228,1632),11:(1,57,81),12:(1,636,-60),14:(1,264,36),15:(1,264,-42),16:(1,41,19),17:(1,48,-6),19:(1,-4,16),20:(1,264,-36)}
def simple(a,b,s):
    if not b:return str(a)
    m=('-' if b<0 else '+' if a else '')+('' if abs(b)==1 else str(abs(b)))+s
    return (str(a) if a else '')+m
def make(i,key,row):
    d,b,c,M,A,B,R,g,e,N,L,j,*_=row
    rho,n=sum_check(row)
    if i<=8:s=r'\sqrt{'+str(d)+'}'
    else:s='s'
    def pp(t):return simple(*t,s)
    K=r'\binom{2n}{n}\binom{3n}{n}T_{3n}('+pp(b)+','+pp(c)+')'
    heading=f'**{key}**　'
    if i>8:heading+=r'$s=\sqrt{'+str(d)+r'}$，'
    heading+=r'$\rho\approx '+("%.9g"%rho).replace('e-0',r'\times10^{-').replace('e-',r'\times10^{-')+('}' if 'e-' in '%.9g'%rho else '')+'$'
    if i in cub:
        a,x,y=cub[i]
        assert M==(a*x*(x*x+3*d*y*y),a*y*(3*x*x+d*y*y))
        m=simple(x,y,s)
        if y:m='('+m+')'
        den=((str(a)+'^n') if a!=1 else '')+m+'^{3n}'
    else:
        den='('+pp(M)+')^n'
    neg=M[0]<0 and not M[1]
    if neg:
        den=den.removeprefix('-')
    if B[1]:
        weight='('+pp(B)+')n'
    else: weight=('' if B[0]==1 else str(B[0]))+'n'
    weight+=('' if pp(A).startswith('-') else '+')+pp(A)
    rhs=r'\frac{'+('' if g==1 else str(g))+r'\sqrt{'+pp(R)+'}}{'+('' if e==1 else str(e))+r'\pi}'
    left=r'\sum_{n=0}^\infty'+('(-1)^n' if neg else '')+K
    if i in (7,9):
        form=r'\begin{aligned}'+'\n&'+left+r'\\'+'\n'+r'&\qquad{}\times\frac{'+weight+'}{'+den+'}='+rhs+'.\n'+r'\end{aligned}'
    else:form=left+r'\frac{'+weight+'}{'+den+'}='+rhs+'.'
    return heading+'\n\n$$\n'+form+'\n$$\n'
intro=r"""# 20 条孙智伟 V 型级数

定义 $T_m(b,c)=[x^m]\,(x^2+bx+c)^m$。下列各式都取一次权重，且 $c\ne0$、$b^2\ne4c$。原图的 $T_{3n}(62,1)$ 一式未计入。利用 $T_{3n}(ub,u^2c)=u^{3n}T_{3n}(b,c)$，逐一比较 $(c/b^2,M/b^3)$，已排除缩放重复。这里 $M^n$ 是含符号的分母。

- V01–V06 的级数参数全为整数。V07 的参数在 $\mathbb Q(\sqrt7)$ 中。这七式的右端均为二次无理数除以 $\pi$。
- V08 的级数参数也全为整数。V09–V20 的参数分别在一个实二次域内。这十三式右侧写作 $C/\pi$，其中 $C^2$ 是二次无理数，$C$ 为四次代数数。
- 收敛因子取 $\rho=\limsup_{n\to\infty}|\text{第 }n\text{ 项}|^{1/n}$。V09 最快，每项约增加 $8.91$ 位十进制精度。V14 与 V20 的左侧参数互为共轭，两个和的右端独立确定。

[配平方证明](proof.md) · [参数及证书](data.txt) · [核验程序](verify.py) · [逐条核验记录](check.txt)

## 右端系数为二次无理数
"""
if __name__=='__main__':
    contents=[intro]
    for i,(key,row) in enumerate(records().items(),1):
        if i==8:contents.append("## 右端系数的平方为二次无理数\n")
        a,b=row[6]
        norm=a*a-row[0]*b*b
        assert (norm>=0 and math.isqrt(norm)**2==norm)==(i<=7)
        contents.append(make(i,key,row))
    assert len(contents)==22
    Path(__file__).with_name('README.md').write_text('\n'.join(contents),encoding='utf-8')
