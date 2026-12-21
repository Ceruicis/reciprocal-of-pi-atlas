const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const katex=require(path.join(root,'vendor','katex.min.js'));
const families=JSON.parse(fs.readFileSync(path.join(root,'atlas.js'),'utf8').trim().slice('window.ATLAS='.length,-1));
const notation=require(path.join(root,'notation.js'));
const ids=new Set(), sources=new Set(), exact=new Set();
const records=new Map(), boundary=[];
assert.equal(new Set(families.map(f=>f.id)).size,families.length);
let forms=0, rational=0;
function checkFactors(digits) {
  const parts=notation.frac(digits).split('\\cdot ');
  if (digits.length<4) return assert.deepEqual(parts,[digits]);
  let product=1n;
  for (const p of parts) {
    const match=/^(\d+)(?:\^\{(\d+)\})?$/.exec(p);
    assert(match,p);
    const v=BigInt(match[1]);
    assert(v>1n);
    for (let i=2n;i*i<=v;i++) assert.notEqual(v%i,0n,p);
    product*=v**BigInt(match[2]||1);
  }
  assert.equal(product,BigInt(digits));
}
assert.equal(notation.frac('-999/1000'),'-\\frac{999}{2^{3}\\cdot 5^{3}}');
assert.equal(notation.frac('-1/640000'),'-\\frac{1}{2^{10}\\cdot 5^{4}}');

function checkBlocks(r) {
  const [l,j] = r.blocks;
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const reduce=(a,b)=>a/gcd(a,b)+'/'+b/gcd(a,b);
  for(const key of ['A','B']) {
    const upper=key==='A';
    const values=[];
    for(const m of upper?[l,j,j-l,2*l-j]:[l,l,j]){
      for(let k=1;k<=(upper?m:m-1);k++){
        values.push(upper?reduce(2*k-1,2*m):reduce(k+m,m));
      }
    }
    for(let t=0;t<2;t++){
      const i=values.indexOf(upper?'1/2':'3/2');
      assert(i>=0,r.id);
      values.splice(i,1);
    }
    assert.deepEqual(values.sort(),r[key].split(',').sort(),r.id);
  }
}
function test(tex,id) {
  assert.doesNotMatch(tex, /\bK_(?:s|\{1\/\d\})\(n\)|B_(?:[nmkj]|\{[nmkj])/u, id);
  try {katex.renderToString(tex,{displayMode:true,throwOnError:true,strict:false,trust:false});forms++}
  catch(err){console.error(id,err.message.slice(0,220));process.exitCode=1}
}
for(const f of families){
 assert(f.items.length>0&&f.items.some(r=>r.id===f.pick),f.id);
 test(f.formula,f.id);
 for(const rule of f.rules||[]){
  test(rule.eq,rule.id);
  for(const d of rule.defs)test(d,rule.id);
 }
 for(const r of f.items){
  assert(!ids.has(r.id),r.id);
  ids.add(r.id);
  records.set(f.id+'/'+r.id,r);
  assert(r.rho>0&&r.rho<=1&&Number.isInteger(r.degree),r.id);
  assert.equal(!!r.boundary,r.rho===1,r.id);
  if(r.boundary){
   assert.equal(r.absRate,'1',r.id);
   boundary.push(r.id);
  }
  const eq=notation.formula(f,r);
  assert(eq.includes('\\pi')&&!eq.includes('\\pi^'),r.id);
  test(eq,r.id);
  if(r.blocks)checkBlocks(r);
  const parts=notation.formulaParts(f,r,true);
  if(f.splitFactors){
   assert.equal(eq,r.eq.replaceAll('\n',''),r.id);
   assert(parts.length<=4&&parts.every(s=>s.length>0),r.id);
  }
  const preview=notation.formula(f,r,true);
  assert.equal(preview,eq.replace(/^\\sum_\{n=0\}\^(?:\{\\infty\}|\\infty)/,'\\sum_{n\\ge0}'),r.id);
  assert.equal(parts.join(''),preview,r.id);
  test(preview,r.id+' preview');
  for(const part of parts)test(part,r.id+' fragment');
  const rhs=parts.at(-1);
  assert(rhs.startsWith('=') && rhs.includes('\\pi'),r.id);
  assert.doesNotMatch(rhs,/\\frac.*\\frac/,r.id);
  if(r.id==='DC014')assert.equal(rhs,'=\\frac{729 \\sqrt[6]{3}}{10\\pi}');
  if(r.id==='TA035')assert(preview.includes('2730+98t')&&preview.includes('344t-235'),r.id);
  const defs=notation.defs(f,r);
  for(const t of defs)test(t,r.id);
  const full=notation.texText(f,r);
  assert(!full.includes('undefined')&&!exact.has(full),r.id);
  exact.add(full);
  if(f.cat==='hyp') {
   assert(r.A && (r.q || r.argument),r.id);
   assert(eq.includes(notation.quotient(r)));
   assert.doesNotMatch(eq, /[^\\]!/, r.id);
   for (const key of ['A','B']) {
    const count=r[key]?r[key].split(',').length:0;
    const expected='\\prod_{'+key.toLowerCase()+'\\in '+key+'}';
    assert.equal(eq.includes(expected),count>6,r.id);
    if(count>6)assert(defs.some(t=>t.startsWith(key+'=')),r.id);
   }
   assert.equal(r.A.split(',').length,r.order);
   assert.equal((r.B?r.B.split(',').length:0)+3,r.order);
  }
  if(r.P){
   assert.equal(r.P.split(',').length,r.degree+1);
   assert(r.P.split(',').every(c=>/^-?\d+$/.test(c)));
  }
  const rationalRate=r.q||r.absRate;
  if (rationalRate) {
   rational++;
   const parts=rationalRate.replace(/^-/,'').split('/');
   parts.forEach(checkFactors);
   if(r.q)assert(eq.includes(notation.frac(r.q)),r.id);
   else assert(full.includes(notation.frac(r.absRate)),r.id);
   const [u,v=1]=parts.map(Number);
   assert(Math.abs(Math.abs(u/v)/r.rho-1)<1e-12,r.id);
  }
  sources.add(r.source||f.source);
 }
}
for(const [id,r] of records){
 if(r.related)assert.equal(records.get(r.related)?.related,id,id);
}
assert.deepEqual(boundary.sort(),['GT01','VI-L','WN-R']);
for (const src of sources)assert(fs.existsSync(path.join(root,'notes',src+'.md')),src);
console.log(rational+' rational rates checked');
console.log(families.length+' families, '+ids.size+' records, '+forms+' math expressions, '+sources.size+' source notes');
