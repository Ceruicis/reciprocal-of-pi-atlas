"""Check the 1/pi^2 supplement using only the Python standard library.

Integer intervals include rounding errors as well as a geometric tail. A
small residual checks the transcription; it does not prove a conjecture.
"""
import json
import math
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path
import re
from urllib.parse import urlsplit

DATA = Path(__file__).resolve().parents[1] / 'pi2-data.js'
NEW_PROOFS = {
    'A': 'A', 'K-': 'K_minus', 'O-': 'O',
    **{k+s: k for k in ('E','M','N') for s in '+-'},
    **dict.fromkeys(('G+','G-','J+','J-'), 'GJ'),
}
MORE = {
    'W1': 'linear_pair', 'W2': 'linear_pair', 'T0': 'linear_pair',
    'T24a': 'T24a', 'MN1': 'mn_wz', 'MN2': 'mn2_wz',
}
PROOF_BASE = 'https://github.com/Ceruicis/pi-series-notes/blob/d6d7f16582ac16b19b6327f35f3f23334bdeb5fa/sphere-series/atlas-more/'
PROVED = {
    'AG': 'ag', 'G2401': 'g2401', 'G48': 'g48', 'G80': 'g80',
    'N05': 'c360', 'N06': 'c16807', 'N07': 'c3993',
    'N08': 'n08-n09', 'N09': 'n08-n09',
    **dict.fromkeys(('N15','N18','C','D'), 'four-series'),
    **dict.fromkeys(('F+','F-','H-','I+','I-','L-','P+','P-'), 'quintic-wz'),
    **NEW_PROOFS,
}
PLACES = 100
# In V6_11+ the weight has degree 89 and coefficients of up to 179 digits.
S = 10**800  # fixed-point scale for q, positive kernel, weights and pi


def valuations(q):
    """All odd primes p with p not dividing v_p(q), including negative orders."""
    out = []
    for value, sign in ((abs(q.numerator), 1), (q.denominator, -1)):
        while value % 2 == 0:
            value //= 2
        p = 3
        while p*p <= value:
            count = 0
            while value % p == 0:
                value //= p
                count += 1
            if count % p:
                out.append([p, sign*count])
            p += 2
        if value > 1:
            out.append([value, sign])
    return sorted(out)


def bounds(a, b, d):
    """Enclose S*(a+b*sqrt(d)) between integers."""
    x = a*S + b*math.isqrt(d*S*S)
    return math.floor(min(x, x+b)), math.ceil(max(x, x+b))


def atan_inv(m):
    # The first omitted term and each previous rounding cost at most one unit.
    power, total, k = m, 0, 0
    while True:
        t = S // ((2*k+1)*power)
        if t == 0:
            return total-k-1, total+k+1
        total += t if k % 2 == 0 else -t
        power *= m*m
        k += 1


def pi_bounds():
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    return 16*a-4*d, 16*b-4*c


def quintic_ratio(row):
    """Read the displayed powers, including the sign of the golden-ratio exponent."""
    a, b, sign = row['direction']
    assert a in range(1,7) and b>=0 and math.gcd(a,b)==1 and sign in (1,-1)
    assert (a*a+b*b)**2 < 20*a**4
    num, den = row['argument'].removeprefix(r'\frac{').split('}{',1)
    den, power = den.split(r'}\left(\frac{1+\sqrt5}{2}\right)^{')
    assert int(power.removesuffix('}')) == -5*a*sign
    assert den.endswith(r'\sqrt{5}') == bool(a%2)
    def product(text):
        out = 1
        for t in text.split(r'\cdot '):
            v,k = re.fullmatch(r'(\d+)(?:\^\{(\d+)\})?',t).groups()
            out *= int(v)**int(k or 1)
        return out
    h = F(product(num),product(den.removesuffix(r'\sqrt{5}')))
    # (sqrt(5)-sign)/2 is phi^(-sign). An odd a needs 1/sqrt(5).
    x,y = (0,h/5) if a%2 else (h,0)
    for _ in range(5*a):
        x,y = (5*y-sign*x)/2,(x-sign*y)/2
    assert [x,y] == list(map(F,row['qParts']))


def argument(row):
    if 'q' in row:
        a, b, d = F(row['q']), 0, 1
        assert a and str(a) == row['q']
        assert row['vp'] == valuations(a)
        assert bool(row['vp']) == (row.get('supplement') != 'more')
        assert not {'qParts', 'radicand', 'P1'} & row.keys()
    else:
        a, b = map(F, row['qParts'])
        d = row['radicand']
        assert b and d in (2, 5) and 'vp' not in row
    lo, hi = bounds(a, b, d)
    assert row['negative'] is (hi < 0)
    if hi < 0:
        lo, hi = -hi, -lo
    assert 0 < lo <= hi < S and math.isclose(row['rho'], lo/S, rel_tol=1e-14)
    return (a, b, d), lo, hi


def sum_bounds(a, b, weights, qlo, qhi, negative):
    """Return endpoints on scale S^2, including the entire infinite tail."""
    degree = len(weights)-1
    norm = sum(max(abs(u), abs(v)) for u, v in weights)
    den_a = math.prod(x.denominator for x in a)
    den_b = math.prod(x.denominator for x in b)
    tlo = thi = S  # absolute value of the unweighted term
    low = high = 0
    for n in range(100000):
        u = v = 0
        for x, y in reversed(weights):
            u, v = n*u+x, n*v+y
        if negative and n % 2:
            u, v = -v, -u
        low += u*(tlo if u >= 0 else thi)
        high += v*(thi if v >= 0 else tlo)
        num = den_b * math.prod(n*x.denominator+x.numerator for x in a)
        den = S * den_a * math.prod(n*x.denominator+x.numerator for x in b)
        tlo = (tlo*qlo*num) // den
        thi = -((-thi*qhi*num) // den)

        # At k >= N, |P(k)| <= norm*k^degree/S. Since all a_i < 1 <= b_i,
        # successive majorants have ratio at most |q|*((N+1)/N)^degree.
        N = n+1
        top, bottom = qhi*(N+1)**degree, S*N**degree
        if top < bottom:
            tail = -((-thi*norm*N**degree*bottom) // (bottom-top))
            if tail*10**(PLACES+10) < S*S:
                return low-tail, high+tail
    raise ArithmeticError('tail failed to converge')


def check_new(row, proof):
    rid = row['id']
    assert row['proof'] == PROOF_BASE + proof + '_zh.md'
    stem = {'A':'a6proof','N':'n6proof','K_minus':'kproof','T24a':'t24proof',
            'E':'eproof','GJ':'gjproof','O':'oproof','M':'mproof'}.get(proof,proof)
    assert row['proofCheck'] == PROOF_BASE + stem + '.py'
    if proof in ('linear_pair','mn_wz','mn2_wz'):
        assert row['method'] == 'wz'
        assert row['step'] == [1,{'W1':1,'W2':2,'T0':3,'MN1':5,'MN2':4}[rid]]
        assert row['companion'] == PROOF_BASE + ('linear' if proof=='linear_pair' else 'mn')+'_shift_zh.md'
        if rid=='T0':
            assert row['proofAlt']==PROOF_BASE+'T0_WZ_zh.md'
            assert row['checkAlt']==PROOF_BASE+'verify_T0.py'
        return
    label = rid[0] if proof=='GJ' else proof
    assert row['certificate'] == PROOF_BASE + label + '_certificate.json'
    if proof in ('M','N'):
        assert row['construction'] == PROOF_BASE + proof + '_construction_zh.md'
    if proof == 'O':
        assert row['method']=='stokes' and row['differential']==PROOF_BASE+'O_horizontal.json'
    elif proof == 'M':
        assert row['method']=='residue'
    else:
        assert row['method']=='sphere' and row['sphere']==(6 if proof=='N' else 4)
        assert row['mapDegree']=={'A':2,'E+':2,'E-':-2,'G+':-2,'G-':-2,
                                 'J+':-6,'J-':2,'K-':-4,'N+':4,'N-':-12,'T24a':2}[rid]


def check(row, seen, pi):
    rid = row['id']
    is_extra = row.get('supplement') == 'quintic'
    proof = 'quintic-wz' if is_extra else PROVED.get(rid, MORE.get(rid))
    if is_extra:
        quintic_ratio(row)
    assert row['proved'] is bool(proof)
    if row['proved']:
        link = urlsplit(row['proof'])
        assert link.scheme == 'https' and link.hostname == 'github.com'
        assert link.path.startswith('/Ceruicis/pi-series-notes/blob/')
        if rid in NEW_PROOFS or rid in MORE:
            check_new(row, proof)
        else:
            assert link.path.endswith('/' + proof + '.tex')
        if proof in ('four-series','quintic-wz'):
            pdf = urlsplit(row['proofPDF'])
            page = {'N15':2,'N18':8,'C':5,'D':10}.get(rid,1)
            assert pdf.hostname == 'ceruicis.github.io' and pdf.fragment == f'page={page}'
            assert pdf.path == '/reciprocal-of-pi-atlas/notes/pi2/'+proof+'.pdf'
            assert (DATA.parent/'notes'/'pi2'/(proof+'.pdf')).read_bytes().startswith(b'%PDF-')
            assert re.fullmatch(r'L[0-9]+', link.fragment)
            verifier = ('verify.py' if proof=='quintic-wz' else
                        'n15.py' if rid=='N15' else 'jacobians.py')
            assert row['proofCheck'] == row['proof'].rsplit('/',1)[0]+'/'+verifier
            assert ('direction' in row) == (proof=='quintic-wz')
    else:
        assert not {'proof','proofPDF','proofCheck','direction'} & row.keys()
        if rid in ('B+','B-'):
            assert row['reduction']==PROOF_BASE+'twins_zh.md'
    a = tuple(sorted(map(F, row['A'].split(','))))
    extra = row['B'].split(',') if row['B'] else []
    b = (F(1),)*5 + tuple(sorted(map(F, extra)))
    assert len(a) == len(b) == row['order'] == row['degree']+3
    assert 0 < min(a) and max(a) < 1 and all(x > 1 for x in b[5:])
    assert sum(b)-sum(a) == row['degree'] + F(1, 2)
    q, qlo, qhi = argument(row)
    key = (a, b, q)
    assert key not in seen, (rid, 'duplicate kernel and argument')
    seen.add(key)

    p = list(map(int, row['P'].split(',')))
    r = list(map(int, row['P1'].split(','))) if 'P1' in row else [0]*len(p)
    assert len(p) == len(r) == row['degree']+1 and (p[-1] or r[-1])
    weights = [bounds(x, y, q[2]) for x, y in zip(p, r)]
    low, high = sum_bounds(a, b, weights, qlo, qhi, row['negative'])
    c, h = row['constant']
    assert F(c) and type(h) is int and h > 0
    # Compare both signs of C with the correct endpoints of the pi interval.
    targets = [F(x*S**3, y*y) for x in bounds(0, F(c), h) for y in pi]
    left, right = math.floor(min(targets)), math.ceil(max(targets))
    err = max(abs(low-right), abs(high-left))
    assert left*right > 0 and err*10**PLACES < min(S*S, abs(left), abs(right)), rid
    return Decimal(err)/Decimal(S*S)


def read_js(path, name):
    text = path.read_text(encoding='utf8').strip()
    head, body = text.split('=', 1)
    assert head.strip() == 'window.'+name and body.endswith(';')
    return json.loads(body[:-1])


def main():
    if not __debug__:
        raise RuntimeError('These checks need assertions. Run without -O.')
    rows = read_js(DATA,'PI_SQUARED')
    extra = read_js(DATA.with_name('pi2-quintic.js'),'PI_QUINTIC')
    more = read_js(DATA.with_name('pi2-more.js'),'PI_MORE')
    ids = {row['id'] for row in rows}
    assert len(ids) == len(rows) == 38 and PROVED.keys() <= ids and len(PROVED)==34
    assert ids - PROVED.keys() == {'AG5','B+','B-','Q'}
    assert all('supplement' not in r for r in rows)
    assert sum('q' in r and r['proved'] for r in rows)==13
    assert len(extra)==28 and all(r.get('supplement')=='quintic' for r in extra)
    assert len(more)==6 and {r['id'] for r in more}==MORE.keys()
    assert all(r.get('supplement')=='more' for r in more)
    assert sum('q' in r for r in more)==5
    assert len({r['id'] for r in rows+extra+more})==72
    assert len({tuple(r['direction']) for r in rows+extra if 'direction' in r})==36
    assert [r['id'] for r in extra if r.get('name')=='T36a']==['V3_5+']
    seen, pi = set(), pi_bounds()
    errors = {}
    for row in rows+extra+more:
        try:
            errors[row['id']] = check(row, seen, pi)
        except Exception as exc:
            raise ValueError(f"failed check for {row['id']}") from exc
    worst = max(errors, key=errors.get)
    print(f'Main: {len(rows)} distinct series, {len(PROVED)} marked proved, '
          f'{len(rows)-len(PROVED)} conjectural. Separate quintic family: '
          f'{len(extra)} proved. Further series: {len(more)} proved. Largest absolute error bound '
          f'({worst}) < {errors[worst]*Decimal("1.01"):.3E}.')


if __name__ == '__main__':
    main()
