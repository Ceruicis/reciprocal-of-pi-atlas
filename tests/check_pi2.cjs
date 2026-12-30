// Test the same data and notation scripts that the offline page loads.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const katex = require('../vendor/katex.min.js');
const env = vm.createContext({window:{},norm:s=>s.toLowerCase().replace(/−/g,'-')});
for (const file of ['notation.js','pi2-data.js','pi2-quintic.js','pi2-more.js','pi2-finite.js','pi2.js']) {
  vm.runInContext(fs.readFileSync(path.join(__dirname,'..',file),'utf8'),env,{filename:file});
}
const rows = env.window.PI_SQUARED;
assert.equal(rows.length,38);
const extra=env.window.PI_QUINTIC;
const more=env.window.PI_MORE;
const finite=vm.runInContext("finiteRows",env);
assert.equal(rows.filter(r=>r.proved).length,34);
assert.equal(rows.filter(r=>!r.proved).map(r=>r.id).sort().join(','),'AG5,B+,B-,Q');
assert.equal(more.length,6);
assert(more.every(r=>r.proved&&r.supplement==='more'&&r.proofCheck&&r.proof));
assert.equal(finite.length,4);
assert.equal(new Set([...rows,...extra,...more,...finite].map(r=>r.id)).size,76);
assert.equal(rows.filter(r=>r.q).length,14);
assert.equal(rows.filter(r=>r.direction).length,8);
assert.equal(extra.length,28);
assert(extra.every(r=>r.proved && r.supplement==='quintic' &&
  r.id==='V'+r.direction[0]+'_'+r.direction[1]+(r.direction[2]===1?'+':'-')));
assert.equal(env.pi2Results().length,38);
assert.equal(env.pi2Results('quintic').length,28);
assert.equal(env.pi2Results('more').length,6);
assert.equal(vm.runInContext("pi2Filter.status='open'; pi2Results().length",env),4);
assert.equal(vm.runInContext("quinticFilter.query='T36a'; pi2Results('quintic')[0].id",env),'V3_5+');
assert.equal(vm.runInContext("quinticFilter.query=''; quinticFilter.sign='-1'; pi2Results('quintic').length",env),
  extra.filter(r=>r.direction[2]===-1).length);
assert.equal(vm.runInContext("moreFilter.method='wz'; pi2Results('more').length",env),5);
assert.equal(vm.runInContext("moreFilter.method='sphere'; pi2Results('more')[0].id",env),'T24a');
assert.equal(vm.runInContext("moreFilter.method=''; moreFilter.field='rational'; pi2Results('more').length",env),5);
assert.equal(env.pi2Results().length,4);
assert.equal(vm.runInContext("pi2Filter.status=''; pi2Filter.query='V3_1-'; pi2Results()[0].id",env),'P+');
assert.equal(vm.runInContext("quinticFilter.sign=''; quinticFilter.sort='fast'; pi2Results('quintic')[0].id",env),'V6_1+');
function gcd(a,b){return b?gcd(b,a%b):a}
let rendered=0;
for (const r of [...rows,...extra,...more]) {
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
  if(r.supplement==='quintic'){
    assert(latex.includes('q='+r.argument));
    assert(parts[3].includes('\\cdot'));
    for(const [s,key] of ['A','B'].entries()){
      const frac=[];
      for(const d of env.quinticDenominators(r[key],s)) {
        for(let i=1;i<d;i++) if(gcd(i,d)===1) frac.push((i+s*d)+'/'+d);
      }
      assert.deepEqual(frac.sort(),r[key].split(',').sort(),r.id+' '+key);
    }
  }
  for (const src of [...parts,...latex.split('$$').filter(t=>t.trim())]) {
    katex.renderToString(src,{displayMode:true,throwOnError:true,strict:false});
    rendered++;
  }
}
for (const r of finite) {
  const latex=env.finiteTex(r);
  assert(latex.includes('q='+r.ratio)&&latex.includes('\\pi^2'));
  for(const src of [...r.parts,...latex.split('$$').filter(t=>t.trim())]){
    katex.renderToString(src,{displayMode:true,throwOnError:true,strict:false});
    rendered++;
  }
}
assert.equal(finite[2].defs,finite[3].defs);
assert.equal(finite.map(r=>r.ratio).join(','),'\\frac13,\\frac{1}{2+2\\cos(\\pi/m)},\\frac7{10},-\\frac34');
const tex = id=>env.pi2Tex([...rows,...more].find(r=>r.id===id));
assert(tex('W2').includes('-\\frac{5^{5}}{2^{19}}'));
assert(tex('T0').includes('\\frac{16}{729}'));
assert(tex('MN1').includes('-\\frac{2^{32}}{3^{15}\\cdot 5^{5}}'));
assert(tex('MN2').includes('-\\frac{2^{24}}{3^{15}\\cdot 5^{5}}'));
assert(tex('AG').includes('\\frac{375}{4\\pi^2}'));
assert(tex('AG').includes('\\frac{729}{5^{6}}'));
assert(tex('G48').includes('-\\frac{1}{48}'));
assert(tex('Q').includes('\\frac{13^{26}}{3^{3}\\cdot 5^{31}\\cdot 7^{7}}'));
assert(tex('M+').includes('-\\frac{612018696179906019695001600}{\\pi^2}'));
assert(tex('P+').includes('-\\frac{5280598998069763183593750}{\\pi^2}'));
assert(tex('N15').includes('\\frac{2048\\sqrt{5}}{\\pi^2}'));
console.log(rows.length+' main entries, '+extra.length+' quintic, '+more.length+' further series, '+finite.length+' finite sums, '+rendered+' rendered expressions');
