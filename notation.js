'use strict';

const directLimit = 6;
const factored = new Map();

// Rational bases in the catalogue are reduced strings. Never round them via Number.
function primePowers(digits) {
  let n = BigInt(digits);
  if (n < 1000n) return digits;
  if (factored.has(digits)) return factored.get(digits);
  const terms = [];
  for (let p = 2n; p * p <= n; p += p === 2n ? 1n : 2n) {
    let k = 0;
    while (n % p === 0n) { n /= p; k++; }
    if (k) terms.push(String(p) + (k > 1 ? '^{' + k + '}' : ''));
  }
  if (n > 1n) terms.push(String(n));
  const value = terms.join('\\cdot ');
  factored.set(digits, value);
  return value;
}

function frac(q) {
  const [a, b] = q.replace(/^-/, '').split('/');
  return (q.startsWith('-') ? '-' : '') +
    (b ? '\\frac{' + primePowers(a) + '}{' + primePowers(b) + '}' : primePowers(a));
}

function poly(P) {
  return P.split(',').map((v,i) => [v,i]).reverse().filter(([v]) => v !== '0')
    .map(([v,i],j) => {
      const c = v.replace(/^-/,'');
      return (v[0] === '-' ? '-' : (j ? '+' : '')) + (c === '1' && i ? '' : c) +
        (i ? 'n' + (i > 1 ? '^{' + i + '}' : '') : '');
    }).join('');
}

// A and B are lists with multiplicity. Each side can independently use a product.
function side(values, key) {
  if (!values) return '';
  const list = values.split(',');
  if (list.length > directLimit) {
    const v = key.toLowerCase();
    return '\\prod_{' + v + '\\in ' + key + '}(' + v + ')_n';
  }
  const counts = new Map();
  for (const v of list) counts.set(v, (counts.get(v) || 0) + 1);
  const groups = new Map();
  for (const [value, multiplicity] of counts) {
    if (!groups.has(multiplicity)) groups.set(multiplicity, []);
    groups.get(multiplicity).push(value);
  }
  return Array.from(groups, ([n, group]) =>
    '(' + group.join(',') + ')_n' + (n === 1 ? '' : '^{' + n + '}')).join('');
}

function quotient(r) {
  return '\\frac{' + side(r.A, 'A') + '}{(1)_n^3' + side(r.B, 'B') + '}';
}

function parameters(r) {
  if (r.blocks) {
    // The three largest kernels have four half-step progressions above
    // and three unit-step progressions below, each with two cancellations.
    const [l,j] = r.blocks;
    return [
      'E_m=\\left\\{\\frac{2i-1}{2m}:1\\le i\\le m\\right\\},\\quad D_m=\\left\\{1+\\frac{i}{m}:1\\le i<m\\right\\}',
      'A=\\left(' + [l,j,j-l,2*l-j].map(x => 'E_{'+x+'}').join('\\sqcup ') +
        '\\right)\\setminus\\{1/2,1/2\\}',
      'B=\\left(D_{'+l+'}\\sqcup D_{'+l+'}\\sqcup D_{'+j+'}\\right)\\setminus\\{3/2,3/2\\}'
    ];
  }
  const lines = [];
  for (const key of ['A','B']) {
    if (!r[key]) continue;
    const values = r[key].split(',');
    if (values.length <= directLimit) continue;
    const rows = [];
    while (values.length) rows.push(values.splice(0,9).join(','));
    const list = rows.length === 1 ? rows[0] : '\\begin{gathered}' +
      rows.join(',\\\\') + '\\end{gathered}';
    lines.push(key + '=\\left(' + list + '\\right)');
  }
  return lines;
}

function basePower(r) {
  if (r.q) return '\\left(' + frac(r.q) + '\\right)^n';
  if (r.exponent) return '\\left(' + r.argument + '\\right)^{' + r.exponent + 'n}';
  if (r.argument === 'q' || r.argument.length > 48) return 'q^n';
  return '\\left(' + r.argument + '\\right)^n';
}

function formula(f,r,compact=false) {
  if (!r.A) return r.eq || f.formula;
  const weight = r.weight || (r.degree >= 4 ? 'P(n)' : '\\left(' + poly(r.P) + '\\right)');
  const rhs = r.rhs || (r.order > 9 ? '\\frac{C}{\\pi}' : '\\frac{' + r.C + '}{\\pi}');
  const sum = compact ? '\\sum_{n\\ge0}' : '\\sum_{n=0}^{\\infty}';
  return sum + quotient(r) + basePower(r) + (compact && r.P && r.degree > 2 ? 'P(n)' : weight) + '=' + rhs;
}

function defs(f,r) {
  if (!r.A) {
    const lines = [...f.defs, ...(r.defs || [])];
    if (r.absRate && !lines.some(v => v.includes('\\rho='))) lines.push('|\\rho|=' + frac(r.absRate));
    return lines;
  }
  const lines = parameters(r);
  if (r.argument && r.argument.length > 48) lines.push('q=' + r.argument);
  if (r.P && r.order > 9) {
    lines.push('C=' + r.C, 'P(n)=\\sum_{j=0}^{' + r.degree + '}p_jn^j');
  } else if (r.P && r.degree >= 4) {
    lines.push('P(n)=' + poly(r.P));
  }
  return [...f.defs, ...lines, ...(r.defs || [])];
}

function texText(f,r) {
  const lines = [formula(f,r), ...defs(f,r)];
  if (r.P && r.order > 9) lines.push(...r.P.split(',').map((a,j) => 'p_{'+j+'}='+a));
  return lines.map(a => '$$\n' + a + '\n$$').join('\n\n');
}

if (typeof module !== 'undefined') module.exports = {formula, defs, texText, frac, quotient, side};
