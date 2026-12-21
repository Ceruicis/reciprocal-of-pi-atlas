import flint as fl
from flint import fmpz_poly as Poly, fmpz_mat as Mat, fmpz_mpoly_ctx
from math import gcd
ctx=fmpz_mpoly_ctx.get(('X','Y'))
X,Y=ctx.gens()
K={2:16,3:27,4:64}
def guess(d,N):
    # Interpolation only. No modular parametrization is needed in the proof.
    if (d,N)==(3,15):
        A,B,T=fmpz_mpoly_ctx.get(('A','B','T')).gens()
        def cp(U,V,n):
            return sum(c*U**int(i)*V**int(j) for (i,j),c in guess(3,n).to_dict().items())
        P=cp(A,T,3).resultant(cp(T,B,5),2)
        return ctx.from_dict({(int(i),int(j)):c for (i,j,k),c in P.to_dict().items()})
    if N==1:
        # Non-diagonal factors of a resultant eliminating q^2 or q^3.
        a=X+Y; b=X*Y
        if d==2:return a-b
        if d==4:return 81*b*b-144*a*b+64*a*a+80*b-64*a
        if d==3:return 512*b**3-1728*b*b*a+1944*b*a*a-216*b*b-729*a**3-486*b*a+729*(a*a-b)
    sym=(d,N) not in [(2,2),(3,3),(4,2)]
    m=12 if N==9 else N+int(sym)
    L=(m+1)**2+10
    z=Poly([0,1])
    one=Poly([1])
    if d==2:
        h=16*z
        den=one
        for i in range(1,L//2+1):
            h=h.mul_low((one+z**(2*i))**8,L)
            den=den.mul_low((one+z**(2*i-1))**8,L)
    else:
        h=K[d]*z
        den=one
        for i in range(1,L):
            if i%(3 if d==3 else 2)!=0:
                den=den.mul_low((one-z**i).pow_trunc(12 if d==3 else 24,L),L)
        den+=h
    def substN(t):
        return Poly([t[i//N] if i%N==0 else 0 for i in range(L)])
    g,b=substN(h),substN(den)
    if sym:
        u,v=g.mul_low(h,L),(b-g).mul_low(den-h,L)
        U,V=X*Y,(1-X)*(1-Y)
        basis=[(i,j) for i in range(m+1) for j in range(i+1) if i+j<=m]
        t=b.mul_low(den,L)
        def column(i,j,sgn):
            w=u.pow_trunc(i,L).mul_low(v.pow_trunc(j,L),L)
            if i!=j:w+=sgn*v.pow_trunc(i,L).mul_low(u.pow_trunc(j,L),L)
            return w.mul_low(t.pow_trunc(m-i-j,L),L)
    else:
        basis=[(i,j) for i in range(m+1) for j in range(m+1)]
        def column(i,j,sgn):
            return g.pow_trunc(i,L).mul_low(b.pow_trunc(m-i,L),L).mul_low(h.pow_trunc(j,L),L).mul_low(den.pow_trunc(m-j,L),L)
    for sgn in [1,-1]:
        bs=[(i,j) for i,j in basis if sgn==1 or i!=j]
        cols=[column(i,j,sgn) for i,j in bs]
        M=Mat([[w[k] for w in cols] for k in range(L)])
        A,n=M.nullspace()
        if n==0:continue
        assert n==1
        vec=[int(A[i,0]) for i in range(len(bs))]
        f=gcd(*vec)
        def term(i,j):
            if not sym:return X**i*Y**j
            return U**i*V**j+(sgn*U**j*V**i if i!=j else 0)
        return sum(term(i,j)*(v//f) for v,(i,j) in zip(vec,bs))
    raise ValueError((d,N))

def check(P,d,N):
    # Branch and Schwarzian
    h=P.to_dict()
    m=min(i*N+j for i,j in h)
    face={int(i):int(h[i,j]) for i,j in h if i*N+j==m}
    if N==1 and d==3:
        assert face=={0:face[0],1:face[0],2:face[0]}
    else:
        ratio=1 if N==1 else -K[d]**(N-1)
        assert face=={0:face[0],1:ratio*face[0]}
    F=P.derivative(0);E=-P.derivative(1)
    def D(R):return E*R.derivative(0)+F*R.derivative(1)
    T=F*D(E)-E*D(F)
    V=E*F**2
    gx=X*(1-X);gy=Y*(1-Y)
    def s(g):return d*d-4*(d-1)*g
    # 2{X,Y}= (2(D(T)V-TD(V))/F-T^2)/V^2
    res=(2*(D(T)*V-T*D(V))-F*T**2)*d**2*gx**2*gy**2 + (s(gx)*E**2*gy**2-s(gy)*F**2*gx**2)*E**2*F**3
    assert not (res%P)

def generate():
    import time,json
    for d,orders in [(2,[1,2,3,5,7,9,13,17,19]),(3,[1,2,3,5,7,13,15,17]),(4,[1,2,3,5,7,13,17])]:
        for N in orders:
            start=time.time()
            P=guess(d,N)
            print('guessed',d,N,P.degrees(),len(P.to_dict()),round(time.time()-start,2),flush=True)
            check(P,d,N)
            print('verified',round(time.time()-start,2),flush=True)
            (root/f'p{d}_{N}.json').write_text(json.dumps([[int(i),int(j),int(c)] for (i,j),c in P.to_dict().items()]))
from pathlib import Path
root=Path(__file__).resolve().parent/'sun_curves'
if __name__=='__main__':
    root.mkdir(exist_ok=True)
    generate()
