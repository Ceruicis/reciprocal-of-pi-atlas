"""Check the 1/pi^2 supplement using only the Python standard library.

Integer intervals include rounding errors as well as a geometric tail. A
small residual checks the transcription; it does not prove a conjecture.
"""
import json
import math
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path
from urllib.parse import urlsplit

DATA = Path(__file__).resolve().parents[1] / 'pi2-data.js'
PROVED = {
    'AG': 'ag', 'G2401': 'g2401', 'G48': 'g48', 'G80': 'g80',
    'N05': 'c360', 'N06': 'c16807', 'N07': 'c3993',
    'N08': 'n08-n09', 'N09': 'n08-n09',
}
PLACES = 100
S = 10**260  # fixed-point scale for q, positive kernel, weights and pi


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


def argument(row):
    if 'q' in row:
        a, b, d = F(row['q']), 0, 1
        assert a and str(a) == row['q']
        assert row['vp'] and row['vp'] == valuations(a)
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


def check(row, seen, pi):
    rid = row['id']
    assert row['proved'] is (rid in PROVED)
    if row['proved']:
        link = urlsplit(row['proof'])
        assert link.scheme == 'https' and link.hostname == 'github.com'
        assert link.path.startswith('/Ceruicis/pi-series-notes/blob/')
        assert link.path.endswith('/' + PROVED[rid] + '.tex')
    else:
        assert 'proof' not in row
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


def main():
    text = DATA.read_text(encoding='utf8').strip()
    head, body = text.split('=', 1)
    assert head.strip() == 'window.PI_SQUARED' and body.endswith(';')
    rows = json.loads(body[:-1])
    ids = {row['id'] for row in rows}
    assert len(ids) == len(rows) == 38 and PROVED.keys() <= ids
    seen, pi = set(), pi_bounds()
    errors = {}
    for row in rows:
        try:
            errors[row['id']] = check(row, seen, pi)
        except Exception as exc:
            raise ValueError(f"failed check for {row['id']}") from exc
    worst = max(errors, key=errors.get)
    print(f'{len(rows)} distinct series, {len(PROVED)} marked proved, '
          f'{len(rows)-len(PROVED)} conjectural. Largest absolute error bound '
          f'({worst}) < {errors[worst]*Decimal("1.01"):.3E}.')


if __name__ == '__main__':
    main()
