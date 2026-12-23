// Test the same data and notation scripts that the offline page loads.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const katex = require('../vendor/katex.min.js');
const env = vm.createContext({window:{}});
for (const file of ['notation.js','pi2-data.js','pi2.js']) {
  vm.runInContext(fs.readFileSync(path.join(__dirname,'..',file),'utf8'),env,{filename:file});
}
const rows = env.window.PI_SQUARED;
assert.equal(rows.length,38);
assert.equal(rows.filter(r=>r.proved).length,9);
assert.equal(rows.filter(r=>r.q).length,14);
let rendered=0;
for (const r of rows) {
  const latex=env.pi2Tex(r), parts=env.pi2Parts(r);
  assert.equal(latex.includes('\\overset{?}{=}'),!r.proved,r.id);
  assert(parts[0].includes('(1)_n^5'));
  assert.equal(parts[0].includes('\\prod_{a'), r.order>6);
  assert.equal(parts[0].includes('\\prod_{b'), r.order>11);
  assert.equal(latex.includes('A=\\left('),r.order>6);
  assert.equal(latex.includes('B=\\left('),r.order>11);
  assert.equal(latex.match(/p_\{\d+\}=/g)?.length || 0,
    r.P1||r.degree>=4?r.degree+1:0,r.id);
  assert(latex.includes('\\pi^2'));
  for (const src of [...parts,...latex.split('$$').filter(t=>t.trim())]) {
    katex.renderToString(src,{displayMode:true,throwOnError:true,strict:false});
    rendered++;
  }
}
const tex = id=>env.pi2Tex(rows.find(r=>r.id===id));
assert(tex('AG').includes('\\frac{375}{4\\pi^2}'));
assert(tex('AG').includes('\\frac{729}{5^{6}}'));
assert(tex('G48').includes('-\\frac{1}{48}'));
assert(tex('Q').includes('\\frac{13^{26}}{3^{3}\\cdot 5^{31}\\cdot 7^{7}}'));
assert(tex('M+').includes('-\\frac{612018696179906019695001600}{\\pi^2}'));
console.log(rows.length+' supplement entries, '+rendered+' rendered expressions');
