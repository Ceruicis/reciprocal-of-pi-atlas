const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const katex=require(path.join(root,'vendor','katex.min.js'));
const families=JSON.parse(fs.readFileSync(path.join(root,'atlas.js'),'utf8').trim().slice('window.ATLAS='.length,-1));
const notation=require(path.join(root,'notation.js'));
const ids=new Set(), sources=new Set(), exact=new Set();
let forms=0;
function test(tex,id) {
  try {katex.renderToString(tex,{displayMode:true,throwOnError:true,strict:false,trust:false});forms++}
  catch(err){console.error(id,err.message.slice(0,220));process.exitCode=1}
}
for(const f of families){
 assert(f.items.length>0&&f.items.some(r=>r.id===f.pick),f.id);
 test(f.formula,f.id);
 for(const rule of f.rules||[])test(rule.eq,rule.id);
 for(const r of f.items){
  assert(!ids.has(r.id),r.id);
  ids.add(r.id);
  assert(r.rho>0&&r.rho<1&&Number.isInteger(r.degree),r.id);
  const eq=notation.formula(f,r);
  assert(eq.includes('\\pi')&&!eq.includes('\\pi^'),r.id);
  test(eq,r.id);
  const defs=notation.defs(f,r);
  for(const t of defs)test(t,r.id);
  const full=notation.texText(f,r);
  assert(!full.includes('undefined')&&!exact.has(full),r.id);
  exact.add(full);
  if(r.A){
   assert.equal(r.A.split(',').length,r.order);
   assert.equal(r.B.split(',').length+3,r.order);
   assert.equal(r.P.split(',').length,r.degree+1);
   assert(r.P.split(',').every(c=>/^-?\d+$/.test(c)));
   const [u,v]=r.q.split('/').map(Number);
   assert(Math.abs(Math.abs(u/v)/r.rho-1)<1e-12,r.id);
  }
  sources.add(r.source||f.source);
 }
}
for (const src of sources)assert(fs.existsSync(path.join(root,'notes',src+'.md')),src);
console.log(families.length+' families, '+ids.size+' records, '+forms+' math expressions, '+sources.size+' source notes');
