const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const katex=require(path.join(root,'vendor','katex.min.js'));
const base=JSON.parse(fs.readFileSync(path.join(root,'atlas.js'),'utf8').trim().slice('window.ATLAS='.length,-1));
const extra=JSON.parse(fs.readFileSync(path.join(root,'sun.js'),'utf8').trim().slice('window.SUN_SERIES='.length,-1));
const families=require('../collection.js')(base,extra);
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
  if((f.splitFactors||r.sun||r.pairing)&&r.eq){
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
  if(r.sun)assert.doesNotMatch(full,/\\(?:log|ln)\b/,r.id);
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
assert.deepEqual(boundary.sort(),['GT01','VI-L','WN-R','ZW056']);
const sun=[...records.values()].filter(r=>r.sun);
assert.equal(records.size,1773);
const iv=families.find(f=>f.id==='SIV').items;
const ivg=iv.filter(r=>r.ivg);
assert.equal(iv.length,82);
assert.equal(ivg.length,18);
assert.equal(ivg.filter(r=>r.related).length,10);
assert.equal(ivg.filter(r=>r.absRate).length,7);
const kernels=new Set(iv.filter(r=>!r.ivg&&!r.pairing).map(ivKernel));
function ivKernel(r){
 const [,b,c]=r.eq.match(/T_\{2n\}\((\d+),(-?\d+)\)/);
 return Number(b)**2/Number(c);
}
for(const [i,r] of ivg.entries()){
 assert.equal(r.id,'IVG'+String(i+1).padStart(2,'0'));
 assert(r.rho<1&&r.degree===1&&!r.sun&&!r.denDegree,r.id);
 assert(!kernels.has(ivKernel(r)),r.id);
 kernels.add(ivKernel(r));
 assert(r.ivg.plus>0&&r.ivg.minus>0,r.id);
 assert.equal(r.ivg.d,i<8?1:2);
 if(i>=8)assert(records.get(r.related)?.sun,r.id);
 else assert(!r.related,r.id);
}
const sv=families.find(f=>f.id==='SV').items;
assert.equal(sv.length,25);
const paired=[...iv,...sv].filter(r=>r.pairing);
assert.equal(paired.length,40);
const diagonal=[...records.values()].filter(r=>r.trinomial);
assert.equal(diagonal.length,7);
const ivFamily=families.find(f=>f.id==='SIV');
for(const r of diagonal){
 const v=r.trinomial;
 assert.equal(records.get('K4/'+r.id),r);
 assert(!ids.has(v.id)&&r.sun&&v.pairing.diagonal,v.id);
 assert(Math.abs(v.rho/r.rho-1)<1e-13,v.id);
 const parts=notation.formulaParts(ivFamily,v);
 assert.equal(parts.join(''),v.eq.replaceAll('\n',''),v.id);
 for(const part of [...parts,parts.join(''),...notation.defs(ivFamily,v)])test(part,v.id);
 sources.add(v.source);
 paired.push(v);
}
for(const [prefix,size] of [['IVQ',12],['IVD',15],['VG',20]]){
 const group=paired.filter(r=>r.id.startsWith(prefix));
 assert.equal(group.length,size);
 assert.equal(new Set(group.map(r=>r.id)).size,size);
 for(const r of group){
  const p=r.pairing;
  assert(r.rho>0&&r.rho<1&&r.degree===1&&!r.sun,r.id);
  assert([1,2].includes(p.d)&&[2,4].includes(p.rhsDegree),r.id);
  assert.equal(!!p.diagonal,prefix==='IVD');
  assert(p.minus>0&&(p.diagonal||p.plus>0),r.id);
  assert(r.eq.includes(prefix==='VG'?'T_{3n}':'T_{2n}'),r.id);
 }
}
assert.equal(families.length,71);
const square=[...records.values()].filter(r=>r.square);
assert.equal(square.length,76);
assert.equal(new Set(square.map(r=>r.square.code)).size,76);
assert.equal(square.filter(r=>r.square.stage==='second').length,30);
assert.equal(square.filter(r=>r.P1).length,35);
assert.equal(square.filter(r=>r.square.kind==='pair').length,8);
assert.equal(records.get('P19/TA055').square.code,'SQR12');
for(const r of square){
 const s=r.square;
 assert.equal(r.degree,r.order-2,r.id);
 assert(r.order>=8&&r.order<=12,r.id);
 if(r.P1){
  assert.equal(r.P1.split(',').length,r.degree+1);
  assert(r.P1.split(',').every(c=>/^-?\d+$/.test(c)));
  assert(r.qParts[1]!=='0'&&!Number.isInteger(Math.sqrt(r.radicand)));
 }else{
  assert(s.vp.length>0);
  for(const [p,k] of s.vp){
   let valuation=0;
   const [num,den]=r.q.replace(/^-/,'').split('/').map(BigInt);
   for(let a=num;a%BigInt(p)===0n;a/=BigInt(p))valuation++;
   for(let b=den;b%BigInt(p)===0n;b/=BigInt(p))valuation--;
   assert.equal(k,valuation,r.id);
   assert.notEqual(k%p,0,r.id);
   test('v_{'+p+'}(q)='+k,r.id);
  }
  if(s.kind==='pair'){
   const [a,b]=s.parentQ.split('/').map(BigInt);
   assert.equal(r.q,(a*a)+'/'+(b*b));
   test('q_0='+notation.frac(s.parentQ),r.id);
  }
 }
 const full=notation.texText({defs:[]},r);
 for(const [j,c] of notation.coefficients(r).entries()){
  const line='p_{'+j+'}='+c;
  assert(full.includes(line),r.id);
  test(line,r.id);
 }
}
assert.equal(sun.length,494);
assert.equal(families.filter(f=>f.items.some(r=>r.sun)).length,40);
assert.equal(sun.filter(r=>r.denDegree).length,57);
assert.equal(new Set(sun.map(r=>r.sun.no)).size,494);
assert.equal(sun.filter(r=>r.sun.correction).length,14);
assert.equal(sun.filter(r=>r.sun.kind==='replacement').length,1);
assert.equal(extra.records.filter(r=>!r.entry).length,126);
for(const r of sun){
 const s=r.sun;
 assert(s.url&&s.loc&&s.no>0&&s.no<=494,s.code);
 assert.equal(s.code,'ZW'+String(s.no).padStart(3,'0'));
 if(s.dual){
  const other=records.get(s.dual);
  assert(other?.sun?.dual&&records.get(other.sun.dual)===r,r.id);
 }
 if(s.also)assert(s.also.url,s.code);
 if(s.more)sources.add(s.more);
 sources.add(s.proof);
}
assert.equal(sun.filter(r=>r.sun.dual).length,40);
for (const src of sources)assert(fs.existsSync(path.join(root,'notes',src+'.md')),src);
// Each register and the supplement link back to the canonical family and ID.
const notes=path.join(root,'notes');
const routes=new Set();
for (const file of fs.readdirSync(notes).filter(name=>/^sun_.*\.md$/.test(name))){
 const text=fs.readFileSync(path.join(notes,file),'utf8');
 for(const [,target] of text.matchAll(/\]\(([^()\s]+?\.(?:md|py|js|json))(?:#[^()\s]+)?\)/g)){
  if(!/^https?:\/\//.test(target))assert(fs.existsSync(path.resolve(notes,target)),file+' → '+target);
 }
 for(const [,route] of text.matchAll(/https:\/\/ceruicis\.github\.io\/reciprocal-of-pi-atlas\/#sun\/([^)\s]+)/g)){
  assert(records.get(route)?.sun,file+' → '+route);
  if(/^sun_(register_|public_1pi_index_)/.test(file))routes.add(route);
 }
}
assert.equal(routes.size,sun.length);
console.log(rational+' rational rates checked');
console.log(families.length+' families, '+ids.size+' records, '+forms+' math expressions, '+sources.size+' source notes');
