from flint import acb,arb,fmpq,fmpz_poly,ctx
import json,math
from pathlib import Path
ctx.prec=256
def ev(A,h):
 v=acb(0)
 for a in A:v=v*h+arb(fmpq(a))
 return v
def isolate(N,j,h,D,a,b,V):
 r={3:3,4:4,5:((1+arb(5).sqrt())/2)**5,6:8}[N]
 z0={3:3,4:4,5:ev(V[0],h)**5,6:8}[N]
 g={3:3,4:1,5:ev(V[0],h)+2,6:3}[N]
 L={3:3,4:2,5:1,6:1}[N]
 assert not (abs(D)-r).contains(0) or abs(float(abs(D)-r))<1e-30
 if not abs(D)>r:return
 q=(r/D)**L
 rho=abs(q)
 scale=arb.pi()*acb(g).sqrt()*(1-z0/D).sqrt()/D
 T=acb(1);s=acb(0);u=1;v=0
 for n in range(50000):
  if N<5:
   p=6 if N==3 else 4
   s+=T*q**n*(a+b*n)
   T*=(arb(n*p+1))*(2*n+1)*(n*p+p-1)/(2*p*p*(n+1)**3)
  else:
   s+=T*u*(a+b*n)
   T*= (2*n+1)/(D*(2*n+2))
   A0,A1=(11,3) if N==5 else (7,2)
   u,v=(((A0*n*(n+1)+A1)*u+(1 if N==5 else 8)*n*n*v)//(n+1)**2,u)
  if n%4==0:
   err=abs(scale)*rho**(n+1)*((abs(a)+abs(b)*(n+1))/(1-rho)+abs(b)*rho/(1-rho)**2)
   if err<arb('0.0001'):
    m=int(round(float((s*scale).real)))
    v0=s*scale
    assert m is not None and abs(v0-int(m))<arb('0.001'),(N,h,D,v0,err)
    return int(m),q,n+1
 raise ValueError(q)
def records():
 for l in Path(__file__).with_name('cycles_3_6.jsonl').read_text().splitlines():
  N,i,j,f,U,A,B,V=json.loads(l)
  for h,_ in fmpz_poly(f).complex_roots():
   D,a,b=[ev(c,h) for c in (U,A,B)]
   ans=isolate(N,j,h,D,a,b,V)
   if ans:
    m,q,it=ans
    yield (N,i,j,f,U,A,B,V,h,D,a,b,m,q,it)
def groups():
 from collections import defaultdict
 g=defaultdict(list)
 for row in records():
  N,i,j,f,U,A,B,V,h,D,a,b,m,q,it=row
  if not m or h.imag<0:continue
  g[(N,i,j,tuple(f))].append(row)
 seen=[]
 for key,rows in sorted(g.items(),key=lambda kv:(kv[0][0],len(kv[0][3]),sum(len(str(z)) for z in kv[1][0][4:7]),abs(kv[0][1])+abs(kv[0][2]))):
  new=[]
  for row in sorted(rows,key=lambda r:float(abs(r[-2]))):
   N,i,j,f,U,A,B,V,h,D,a,b,m,q,it=row
   if any(N==n and (q.overlaps(w) or q.overlaps(w.conjugate())) for n,w in seen):continue
   seen.append((N,q));new.append(row)
  if new:yield new

from fractions import Fraction as F
from collections import defaultdict
def vec(A):
 a=list(map(F,A))
 den=math.lcm(*(v.denominator for v in a))
 t=','.join(str(int(v*den)) for v in a[::-1]) or '0'
 return ('['+t+']' if ',' in t else t)+('/'+str(den) if den!=1 else '')
def short(z,d=6):
 a,b=float(z.real),float(z.imag)
 if abs(b)<1e-28:return f'{a:.{d}g}'
 return (f'{a:.{d}g}' if abs(a)>1e-28 else '')+('+' if b>0 and abs(a)>1e-28 else '')+f'{b:.{d}g}i'
base=Path(__file__).parent
def make():
 sets=defaultdict(lambda:defaultdict(list))
 for rows in groups():
  N,i,j=rows[0][:3]
  sets[N][(i,j) if N!=5 else (0,0)].append(rows)
 def best(G):return min((r for v in G for r in v),key=lambda t:float(abs(t[-2])))
 def speed(G):return float(abs(best(G)[-2]))
 out=[]
 for N in (3,4,5,6):
  entry=sets[N]
  out+=['## '+{3:'三阶 · 六分之一核',4:'四阶 · 四分之一核',5:'五阶 · Apéry 数',6:'六阶 · Franel 数'}[N],'']
  for number,G in enumerate(sorted(entry.values(),key=speed),1):
   N,i,j,f,U,A,B,V,h,D,a,b,m,q,it=best(G)
   label=f'{N}.{number}'
   count=sum(map(len,G))
   tag=fr'$(u,v)=({i},{j})$' if N!=5 else r'二次轨道多项式 $1+\sqrt h\,z+z^2$'
   out+=[f'**{label}　{tag}**　共 {count} 个代表，最快的 $D\\approx {short(D,11)}$，$|\\rho|\\approx {float(abs(q)):.5g}$。','']
   for rows in sorted(G,key=lambda g:float(abs(g[0][-2]))):
    N,i,j,f,U,A,B,V=rows[0][:8]
    root=',\\quad '.join('('+short(r[8],8)+','+str(r[12])+ (',+' if ev(r[7][0],r[8]).real>0 else ',-' if N==5 else '')+')' if N==5 else '('+short(r[8],8)+','+str(r[12])+')' for r in rows)
    out+=['$$',r'\begin{aligned}',r'f&='+vec(f[::-1])+r',\qquad '+(r'(h,m,\pm)' if N==5 else r'(h,m)')+r'\simeq '+root+r',\\',r'D&='+vec(U)+r',\\',r'a&='+vec(A)+r',\\',r'b&='+vec(B)+'.',r'\end{aligned}','$$','']
  print(N,len(entry),sum(map(len,entry.values())),sum(len(g) for groups0 in entry.values() for g in groups0))
 return '\n'.join(out)
if __name__=='__main__':
 target=base/'cycles_3_6_zh.md'
 txt=target.read_text(encoding='utf8').split('<!-- results -->')[0]
 target.write_text(txt+'<!-- results -->\n\n'+make(),encoding='utf8')
