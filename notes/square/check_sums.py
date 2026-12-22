"""Independent interval checks by direct summation, using python-flint.
The positive denominator parameters all exceed or equal 1, and the
numerator parameters are strictly between 0 and 1. The ratio test for the
absolute polynomial majorant thus supplies a rigorous bound on the tail.
"""
from pathlib import Path
from fractions import Fraction
import json
from flint import arb,ctx

BASE=Path(__file__).resolve().parent
ctx.dps=200

def rat(t):
    x=Fraction(t)
    return arb(x.numerator)/x.denominator

def evaluate(rec,tol):
    def field(t):
        if isinstance(t,list):
            a,b=t
            return rat(a)+rat(b)*arb(rec["radicand"]).sqrt()
        return rat(t)
    q=field(rec["q"])
    A=list(map(rat,rec["upper"].split(",")))
    B=[arb(1)]*3+list(map(rat,rec["extra_lower"].split(",")))
    if isinstance(rec["weights"],str):
        p=list(map(rat,rec["weights"].split(",")))
        C=rat(rec["power"]).sqrt().sqrt()
    else:
        p=list(map(field,rec["weights"]))
        C=rat(rec["C_numerator"])/field(rec["h"]).sqrt()
    assert 8<=len(A)<=12 and len(A)==len(B)==len(p)+1
    assert all(0<x<1 for x in A) and all(1<=x<2 for x in B)
    assert abs(p[-1])>0 and C>0 and 0<abs(q)<1
    def poly(P,n):
        v=arb(0)
        for c in reversed(P):
            v=v*n+c
        return v
    maj=list(map(abs,p))
    w=arb(1)
    total=arb(0)
    for n in range(40000):
        total+=w*poly(p,n)
        w*=q
        for a,b in zip(A,B):
            w*=(n+a)/(n+b)
        if n%8==7:
            r=abs(q)*(arb(n+2)/(n+1))**(len(p)-1)
            if r<1:
                tail=abs(w)*poly(maj,n+1)/(1-r)
                if tail*arb.pi()/C<tol/10:
                    delta=abs(total*arb.pi()/C-1)
                    assert delta+tail*arb.pi()/C<tol, (rec["q"],delta,tail)
                    return n+1
    raise ArithmeticError(rec["q"])

def main():
    if not __debug__:raise RuntimeError("Run without -O.")
    data=[]
    for stem in ["first/cover","first/rational","first/quadratic","second/rational","second/quadratic"]:
        data.extend(json.loads((BASE/(stem+".json")).read_text(encoding="utf8")))
    terms=[evaluate(z,arb("1e-100")) for z in data]
    print(len(data),"sums verified. Relative error including tails < 10^-100. Max terms:", max(terms))

if __name__=="__main__":
    main()
