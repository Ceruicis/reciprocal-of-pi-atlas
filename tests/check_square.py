"""Compare the displayed square-completion records with the proof data, then sum."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
import re
import runpy

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'notes' / 'square'


def tex_number(expr):
    """Read only the small arithmetic grammar used for q and C (no eval)."""
    text = re.sub(r'\\(?:left|right|cdot)|\s+', '', expr)
    tokens = re.findall(r'\\sqrt|\\frac|\d+|[-+^(){}]', text)
    assert ''.join(tokens) == text, expr
    tokens.reverse()

    def atom():
        op = tokens.pop()
        if op == r'\sqrt':
            return sp.sqrt(atom())
        if op == r'\frac':
            return atom() / atom()
        if op.isdecimal():
            return sp.Integer(op)
        assert op in ('{', '('), expr
        x = number()
        assert tokens.pop() == {'{': '}', '(': ')'}[op], expr
        return x

    def number():
        total = 0
        while tokens and tokens[-1] not in ('}', ')'):
            factor = 1
            if tokens[-1] in ('-', '+'):
                factor = -1 if tokens.pop() == '-' else 1
            x = atom()
            while True:
                if tokens and tokens[-1] == '^':
                    tokens.pop()
                    x **= atom()
                factor *= x
                if not tokens or tokens[-1] in ('}', ')', '-', '+'):
                    break
                x = atom()
            total += factor
        return total

    result = number()
    assert not tokens, expr
    return sp.expand(result)


def params(s):
    return tuple(sorted(map(Fraction, s.split(','))))


def compare(row, source):
    meta = row['square']
    assert params(row['A']) == params(source['upper'])
    assert params(row['B']) == params(source['extra_lower'])
    match = re.fullmatch(r'\\frac\{(.+)\}\{(\d*)\\pi\}', row['rhs'])
    c = tex_number(match[1]) / int(match[2] or 1)
    assert c.is_positive
    if 'radicand' in source:
        d = row['radicand']
        assert d == source['radicand'] and row['qParts'] == source['q']
        assert meta['kind'] == 'quadratic'

        def field(pair):
            return sp.Rational(pair[0]) + sp.Rational(pair[1]) * sp.sqrt(d)

        q = field(source['q'])
        assert not q.is_rational and q == tex_number(row['argument'])
        a, b = zip(*source['weights'])
        assert row['P'] == ','.join(map(str, a))
        assert row['P1'] == ','.join(map(str, b))
        assert sp.simplify(c**2 * field(source['h']) - sp.Rational(source['C_numerator'])**2) == 0
    else:
        assert row['P'] == source['weights'] and row['q'] == source['q']
        q = sp.Rational(row['q'])
        assert sp.expand(c**4) == sp.Rational(source['power'])
        factors = Counter(sp.factorint(abs(q.p)))
        factors.subtract(sp.factorint(q.q))
        assert meta['vp'] == [[p, k] for p, k in sorted(factors.items()) if k % p]
        assert meta['vp']
        if source.get('proof') == 'pair':
            assert meta['kind'] == 'pair' and meta['parentQ'] == source['parent']['q']
            assert sp.Rational(meta['parentQ'])**2 == q
        else:
            assert meta['kind'] == 'rational'
    assert abs(row['rho'] / abs(float(q)) - 1) < 1e-14
    return q


def main():
    raw = (ROOT / 'atlas.js').read_text(encoding='utf8')
    groups = json.loads(raw.strip().removeprefix('window.ATLAS=').removesuffix(';'))
    rows = {r['square']['code']: (f['id'], r)
            for f in groups for r in f['items'] if 'square' in r}
    index = (DATA / 'README.md').read_text(encoding='utf8')
    points, kernels = set(), set()
    for file in sorted(DATA.glob('*/*.json')):
        for i, source in enumerate(json.loads(file.read_text(encoding='utf8')), 1):
            code = 'SQ' + (source.get('id') or source.get('source_id') or f'T{i:02d}')
            family, row = rows.pop(code)
            assert row['square']['stage'] == file.parent.name
            assert f'#f/{family}/{row["id"]})' in index
            assert f'name="{code.lower()}"' in index
            points.add(compare(row, source))
            kernels.add((params(row['A']), params(row['B'])))
    assert not rows and len(points) == 76 and len(kernels) == 57
    print('76 records agree with the source data, including 57 parameter quotients.')
    runpy.run_path(str(DATA / 'check_sums.py'), run_name='__main__')


if __name__ == '__main__':
    main()
