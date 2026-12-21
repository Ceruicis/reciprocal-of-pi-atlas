"""Exact certificates for Sun VI1--VI3. Run with Python 3 and SymPy."""
from sympy import Rational as Q, symbols, diff, sqrt, factor, cancel, together, simplify, pi

u, v, x, y, z = symbols("u v x y z")
P = u*(1-u)
# b, sqrt(c), original denominator, slope, intercept, sign, z, s, t,
# normalized prefactor, constant, numerator of 1/(2(x+L)), K, flux limits, RHS*pi
cases = [
    (10, 11, 55296, 66, 17, 1, -Q(1,7), -Q(1,2), Q(3,4),
     6*sqrt(3)/11, 14, -3*(5*u-3)*(6*u+7)/2, -32,
     -30*sqrt(6), 0, 540*sqrt(2)/11),
    (22, 21, -80**3, 126, 31, 1, Q(1,9), -Q(5,4), Q(1,4),
     10*sqrt(5)/21, 40, -3*(6*u-1)*(10*u+19)/2, 30,
     -88, 0, 880*sqrt(5)/21),
    (62, 95, -288**3, 3990, 1147, -1, -Q(7,25), -Q(7,2), Q(9,16),
     Q(108,95), 1882, -21*(65*u-9)*(126*u+67)/8, -1320-376/(u+1),
     -780*sqrt(14), 376*sqrt(2), 432*(195*sqrt(14)+94*sqrt(2))/95),
]

# r(u), H(u), weight, square constant, regularized b(u)
sections = [
    [
        (-3*u/2, 3*u-2, Q(45,2), Q(3,32), 2*(u-1)),
        (-(u+2)/2, u+2, Q(15,2), Q(3,32), 2*(u-1)),
        (-(u+1)**2/4, (u+1)*(u+3), Q(1,2), Q(1,128), 8*u),
    ],
    [
        (-u*(u+3)/4, (u+3)*(u+4), -Q(11,2), Q(1,256), 4*(2*u+3)),
        (-(u+2)**2/4, (u+2)*(u+4), -2, Q(1,256), 8*(u-1)),
    ],
    [
        (-9*u/2, 9*u-2, Q(4095,2), Q(63,128), 2*(u-1)),
        (-(7*u+2)/2, 7*u+2, Q(1365,2), Q(63,128), 2*(u-1)),
        ((u-1)*(3*u+1)**2*(9*u+7)/(16*(u+1)**2),
         (3*u+1)*(5*u+1)*(9*u+7)*(9*u**2+2*u-3)/(u+1)**3,
         Q(47,8), Q(1,8192), -32*u*(3*u+5)*(5*u+1)/(u+1)**2),
    ],
]

def zero(expr):
    if cancel(together(expr)) != 0:
        raise ArithmeticError(factor(expr))

def check(i):
    b, d, m, A, B, sign, z0, s0, t0, pref, C, E, K, F0, F1, answer = cases[i]
    h = Q(sign*b, 2*d)
    w = z/((h**2-1)*(1+h*z))
    s = 4*z*(1+h*z)/((1+h)*(1+z)**2)
    t = -4*z*(1+h*z)/((1-h)*(1-z)**2)
    R = (1+h*z)/sqrt(1-z**2)
    zero(w.subs(z,z0)-Q((sign*2*d)**3, m))
    assert (b+2*d)**3 < abs(m)
    zero(z*(1+h*z)*diff(w,z)-w)
    zero(R.subs(z,z0)-pref)
    # The two factors after integrating the third cosine.
    X, Y = 1-2*u, 1-2*v
    g = (h+z+(1+h*z)*X)*(h+z+(1+h*z)*Y)
    for eps, term in [(-1, 1-s*u*v), (1, 1-t*(1-u)*(1-v))]:
        zero((1+z*X)*(1+z*Y)-w*(h+eps)*g
             -(1-eps*z)*(1-z**2)/(1+h*z)*term)
    if i == 1:
        s, t = t, s
    zero(s.subs(z,z0)-s0)
    zero(t.subs(z,z0)-t0)
    ell = (1-s*u)*(1-t+t*u)
    L = factor(ell.subs(z,z0))
    zero((B+A*z*(1+h*z)*diff(R,z)/R).subs(z,z0)-C)
    zero((-A*z*(1+h*z)*diff(ell,z)).subs(z,z0)-E)
    J = 1-t0+t0*u
    V = J/(x+J)
    zero(V*(1-V)*(1-s0*u*V)*(1-t0*(1-u)*(1-V))
         -diff(V,x)**2*x*(x+1)*(x+L))

    D = P*x*(x+1)*(x+L)
    U, T = P*K, 0
    F = [0, 0]
    c0, c1 = diff(P,u)*K+2*P*diff(K,u), -P*K*diff(L,u)
    for r, H, k, delta, beta in sections[i]:
        zero(D.subs(x,r)+delta*(P*H)**2)
        zero(beta*r*(r+1)-P*H*diff(r,u))
        U += k*P*H/(x-r)
        T += k*beta*x*(x+1)/(x-r)
        c0 -= k*beta
        c1 += k*cancel((P*H*diff(L,u)+beta*L*(L-1))/(L+r))
        for j in (0, 1):
            if r.subs(u,j) == 0:
                speed = (2*j-1)*diff(r,u).subs(u,j)
                assert speed > 0
                F[j] += k*H.subs(u,j)/sqrt(speed*L.subs(u,j))
    zero(c0-2*C)
    zero(c1-E)
    # Direct bivariate divergence check, independently of the two scalar checks.
    zero(2*diff(U,u)+2*diff(T,x)-(U*diff(D,u)+T*diff(D,x))/D
         -2*C-E/(x+L))
    for actual, target in zip(F,[F0,F1]):
        zero(simplify(actual-target))
    zero(simplify(pref*(F[1]-F[0])-answer))
    # Sanity check against the original integer trinomial recurrence.
    a, t_n, total = 0, 1, 0
    for n in range(260):
        total += Q((A*n+B)*t_n**3, m**n)
        a, t_n = t_n, ((2*n+1)*b*t_n-n*(b*b-4*d*d)*a)//(n+1)
    error = abs((total-answer/pi).evalf(12))
    assert error < Q(1,10**38)
    print(f"VI{i+1} verified. Flux limits {simplify(F[0])}, {simplify(F[1])}. "
          f"Absolute error after 260 terms {error:.3e}")

if __name__ == "__main__":
    for i in range(3):
        check(i)
