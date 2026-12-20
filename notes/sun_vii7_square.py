"""Sun VII7, two-angle proof. Python 3 + SymPy. All checks are exact.
Run with --derive to reconstruct the line D and the certificate numerator."""
import sys
import sympy as sp

s,t,q,p,x,y = sp.symbols('s t q p x y')
Q = 217*q + 242
E = (q-1)*(q+2)
D = 13*q + 14
A = 27*D**2 + 16*E
B = 27*D**2 - 16*E
C = 313*q**2 + 796*q + 484
F = B**2 + 3456*q*(q+2)*D**2
J = (q+1)*B**2
G = F*p + J
L = 339605*q**3 + 1016466*q**2 + 1008828*q + 331672
N = (453*q**2+932*q+484)*B + t*(s+3*t)*L

def P(s):
    return s*(1-s*s)

def zero(expr):
    if sp.expand(expr) != 0:
        raise AssertionError(sp.factor(expr))

def subst(expr):
    return expr.subs({q:s+t,p:s*t})

def verify_square():
    zero((q+2)*B**2 + 3456*q**3*D**2 - Q*C**2)
    zero((1-q)*F-J+2*q*A**2)
    zero((1+q)*F-J-3456*q*(q+1)*(q+2)*D**2)
    zero(q**2*F+4*J-(q+2)*Q*C**2)
    # On G=0 set p=-J/F and (s-t)^2=((q+2)Q C^2)/F.
    # Clear F^3 on both sides of Z^2=6912*R^2.
    zero(-Q*J*((F-J)**2-q*q*F**2)
         -6912*(q*(q+1)*D*A*B)**2*(q+2)*Q)
    print("Square identity on G=0 verified.")

def verify_divergence(num,den,target):
    # Z div V(num/den)=target/(2Q). Multiply by 2Q*den^2.
    Q0=subst(Q)
    num,den=map(subst,(num,den))
    if den.xreplace({s:t,t:s}).expand() != den.expand():
        raise AssertionError("Denominator must be symmetric")
    half = ((Q0*sp.diff(P(s),s)-217*P(s))*num*den
            +2*Q0*P(s)*(sp.diff(num,s)*den-num*sp.diff(den,s)))
    zero(half+half.xreplace({s:t,t:s})-subst(target)*den**2)

def verify():
    verify_square()
    verify_divergence(sp.Integer(1),q,-(242*q+217*(1+3*p)))
    verify_divergence(N,G,44-61*q)
    print("Two divergence identities verified.")
    H = 870-73*(x+y)-48*x*y
    U = (73+48*x)*(73+48*y)/sp.Integer(217)**2
    zero(217**2*(1-U)-48*H)
    zero(217**3*(435257+964999*U)-48*47089*(6330324-4447*H))
    zero(sp.cancel(H.subs({x:(3*s-1)/(1+s),y:(3*t-1)/(1+t)})
                   *(1+s)*(1+t)-4*subst(Q)))
    X=(3*s-1)/(1+s)
    zero(sp.cancel(sp.diff(X,s)**2/(1-X**2)-2/((1+s)*P(s))))
    zero(6330324*(1+q+p)/4-4447*Q-2431*(242*q+217*(1+3*p))
         -480*(61*q-44))
    zero(sp.simplify(47089/sp.sqrt(48)*4862/sp.sqrt(242)
                     -10406669/(2*sp.sqrt(6))))
    print("Weight, angle substitution and normalization verified.")

def find_line():
    # Q=0 singles out four possible D(-242/217).
    r=-sp.Rational(242,217)
    z,u=sp.symbols('z u')
    poly=(q+2)*(27*z**2-16*E)**2+3456*q**3*z**2
    roots=sp.solve(poly.subs(q,r),z)
    if len(roots)!=4:
        raise AssertionError("Unexpected number of intercepts")
    lines=[]
    for w in roots:
        if w>0:  # D and -D give the same square.
            continue
        line=w+u*(q-r)
        a,b,c,d,e=sp.Poly(sp.cancel(poly.subs(z,line)/Q),q).all_coeffs()
        # Square of a quadratic up to a scalar, a>0 for rational u.
        g=sp.gcd(8*a*a*d-b*(4*a*c-b**2),64*a**3*e-(4*a*c-b**2)**2)
        for slope in sp.polys.polytools.ground_roots(g,u):
            lines.append(sp.expand(line.subs(u,slope)))
    if lines!=[D]:
        raise AssertionError(lines)
    print("Rational line up to sign:",lines[0])
    print("Square quotient:",sp.factor(poly.subs(z,D)/Q))

def derive_numerator():
    # Write a+b*s in Z[q,p][s]/(s^2-q*s+p). Multiply the congruence
    # P(s)*N = -2*R*G_t by C*F^4 after setting p=-J/F.
    def poly(f):
        return sp.Poly(f,q,domain=sp.ZZ)
    fp,jp=poly(F),poly(-J)
    powers=[[fp**(i-k)*jp**k for k in range(i+1)] for i in range(5)]
    def reduce_on_curve(expr,m,fac):
        r=sp.Poly(sp.rem(expr,s**2-q*s+p,s),s,p)
        ans=[poly(0),poly(0)]
        for (i,k),coef in r.terms():
            if i>1 or k>m:
                raise AssertionError((i,k))
            ans[i]+=poly(coef)*powers[m][k]
        return [a*poly(fac) for a in ans]
    monomials=[s**i*t**j for i in range(6) for j in range(6-i)]
    cols=[reduce_on_curve(P(s)*mon.subs(t,q-s),4,C) for mon in monomials]
    # R=q(q+1)DAB(s-t)/(F*C),  G_t=F'p+J'+F*s.
    rhs=reduce_on_curve((2*s-q)*(sp.diff(F,q)*p+sp.diff(J,q)+s*F),
                         3,-2*q*(q+1)*D*A*B)
    top=max(a.degree() for col in cols+[rhs] for a in col)
    def vector(pair):
        return [int(a.nth(i)) for a in pair for i in range(top+1)]
    mat=sp.Matrix([vector(c) for c in cols]).T
    coeffs,params=mat.gauss_jordan_solve(sp.Matrix(vector(rhs)))
    if params.rows:
        raise AssertionError("Nonunique numerator")
    result=sum(c*mon for c,mon in zip(coeffs,monomials))
    zero(result-subst(N))
    print("Unique numerator recovered from the residue condition (21 coefficients).")

if __name__=='__main__':
    verify()
    if '--derive' in sys.argv:
        find_line()
        derive_numerator()
