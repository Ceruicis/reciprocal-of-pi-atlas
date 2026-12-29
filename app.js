'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const repo='https://github.com/Ceruicis/reciprocal-of-pi-atlas', notes=repo+'/blob/main/notes/';
const data=window.ATLAS, count=data.reduce((n,f)=>n+f.items.length,0);
let en=false;
try{en=localStorage.getItem('atlas.lang')==='en'}catch{}
const t=(zh,eng)=>en?eng:zh, fmt=n=>n.toLocaleString('en-US');
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
const ic={
 github:'<path stroke="none" fill="currentColor" d="M12 .7A11.6 11.6 0 0 0 8.3 23.3c.6.1.8-.2.8-.6v-2.3c-3.3.7-4-1.4-4-1.4-.5-1.4-1.3-1.7-1.3-1.7-1.1-.7.1-.7.1-.7 1.1.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.8.4-1.3.8-1.6-2.6-.3-5.4-1.3-5.4-5.7 0-1.3.5-2.3 1.2-3.2-.1-.3-.5-1.5.2-3.1 0 0 1-.4 3.2 1.2a11 11 0 0 1 5.8 0c2.3-1.6 3.3-1.2 3.3-1.2.6 1.6.2 2.8.1 3.1a4.7 4.7 0 0 1 1.2 3.2c0 4.4-2.7 5.4-5.4 5.7.5.4.9 1.1.9 2.2v3.3c0 .4.2.7.8.6A11.6 11.6 0 0 0 12 .7Z"/>',
 north:'<path d="M6 18 18 6M6 6h12v12"/>',arrow:'<path d="M4 12h16m-6-6 6 6-6 6"/>',
 chevron:'<path d="m9 6 6 6-6 6"/>',down:'<path d="m6 9 6 6 6-6"/>',
 search:'<circle cx="10.6" cy="10.6" r="6.9"/><path d="m16 16 5 5"/>',
 filter:'<path d="M4 7h8m4 0h4M4 17h4m4 0h8"/><circle cx="14" cy="7" r="2.2"/><circle cx="10" cy="17" r="2.2"/>',
 sort:'<path d="M8 4v16m-4-4 4 4 4-4M16 20V4m-4 4 4-4 4 4"/>',
 download:'<path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/>',
 copy:'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 5V3H4v12h1"/>',
 link:'<path d="m9 15 6-6m-5-3 1-1a5.65 5.65 0 0 1 8 8l-3 3m-2 2-1 1a5.65 5.65 0 0 1-8-8l3-3"/>',
 globe:'<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M2.5 12h19"/>',
 close:'<path d="M6 6l12 12M18 6 6 18"/>',check:'<path d="m5 12 4 4 10-10"/>',
 book:'<path d="M12 6Q7 3 3 5v14q4-2 9 1 5-3 9-1V5q-4-2-9 1v14"/>',
};
const icon=(key,w=18)=>'<svg aria-hidden="true" width="'+w+'" height="'+w+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'+ic[key]+'</svg>';
function math(src,display=false){
 return katex.renderToString(src,{displayMode:display,throwOnError:false,strict:false,trust:false,maxExpand:2000});
}
const block=(expr,cls='')=>'<div class="equation '+cls+'" tabindex="0">'+math(expr,true)+'</div>';
function ext(h,text,cls=''){return '<a class="'+cls+'" href="'+h+'" target="_blank" rel="noopener">'+text+icon('north',14)+'</a>'}
const cats=()=>({all:t('全部','All'),hyp:t('超几何','Hypergeometric'),bin:t('组合数','Binomial'),tri:t('三项式','Trinomial'),conv:t('卷积','Convolution'),cyc:t('循环','Cyclic')});
const catMatch=(f,cat)=>cat==='all'||cat===f.cat||cat===f.also;
const sunData=data.filter(f=>f.items.some(r=>r.sun)).map(f=>{
 const items=f.items.filter(r=>r.sun).sort((a,b)=>a.sun.no-b.sun.no);
 return {...f,items,pick:items.some(r=>r.id===f.pick)?f.pick:items[0].id};
}).sort((a,b)=>a.items[0].sun.no-b.items[0].sun.no);
const sunRecords=sunData.flatMap(f=>f.items);
let sunMode=false;
const catalogue=()=>sunMode?sunData:data;
const collectionURL=()=>sunMode?'#sun':'#atlas';
const entryURL=(f,r)=>(sunMode?'#sun/':'#f/')+f.id+'/'+r.id;
const inSection=(s,section)=>{
 switch(section){
  case 'main':return s.no<=424;
  case 'history':return s.no>424&&s.no<=466;
  case 'extra':return s.no>466;
  case 'fixed':return !!s.correction&&s.kind!=='replacement';
  case 'replacement':return s.kind==='replacement';
  default:return true;
 }
};
function sectionLabel(section){
 return {all:t('全部','All'),main:t('主表','Main list'),history:t('旧版','Earlier versions'),
  extra:t('补充','Supplements'),fixed:t('校正','Corrections'),replacement:t('替代','Replacement')}[section];
}
function sourceLabel(ref){
 if(ref==='NJU')return t('南京大学讲稿','Nanjing lecture');
 return /^\d/.test(ref)?'arXiv:'+ref:ref;
}
function sunKind(s){
 return ({dual:t('对偶式','Dual'),corollary:t('推论','Corollary'),harmonic:t('调和数','Harmonic sum'),
  comparison:t('对照式','Comparison'),replacement:t('同核替代式','Replacement')})[s.kind]
  ||sectionLabel(s.no<=424?'main':'history');
}
function sunHeading(){
 const report=ext(notes+'sun_public_1pi_index_zh.md',t('收录说明与证明索引','Sources and proof index'));
 return '<section class="hero collection"><div class="wrap"><div><div class="eyebrow"><span></span>ZHI-WEI SUN · 1/π</div>'+
  '<h1>'+t('孙智伟专题','Zhi-Wei Sun’s series')+'</h1>'+
  '<p>'+t('查阅猜想、早期版本和相关推论。可同时输入论文编号与式号，如 <span class="example">1102.5649 3.28</span>。','Search conjectures, earlier versions and related identities by paper and equation, e.g. <span class="example">1102.5649 3.28</span>.')+'</p></div>'+
  '<div class="overview"><strong>'+sunData.length+'</strong> '+t('族','families')+' <strong>'+sunRecords.length+'</strong> '+t('条','series')+report+'</div></div></section>';
}
function sunFilters(){
 const refs=[...new Set(sunRecords.flatMap(({sun:s})=>[s.ref,s.also?.ref]).filter(Boolean))].sort();
 const buttons=['all','main','history','extra','fixed','replacement'].map(section=>{
  const num=sunRecords.filter(r=>inSection(r.sun,section)).length;
  return '<button data-section="'+section+'" aria-pressed="'+(state.section===section)+'">'+sectionLabel(section)+' <span>'+num+'</span></button>';
 });
 return '<div class="scope"><div class="sections">'+buttons.join('')+'</div>'+
  select('paper',[['',t('全部文献','All sources')],...refs.map(ref=>[ref,sourceLabel(ref)])],state.paper)+'</div>';
}
function squareInfo(r){
 const s=r.square;
 const label=s.kind==='pair'?t('合并相邻项 · 派生式','Derived by pairing terms'):
  s.kind==='quadratic'?t('二次无理收敛比','Quadratic ratio'):t('有理收敛比','Rational ratio');
 const detail=s.vp?math(s.vp.map(([p,k])=>'v_{'+p+'}(q)='+k).join(',\\quad ')):
  math('q\\in\\mathbb{Q}(\\sqrt{'+r.radicand+'})\\setminus\\mathbb{Q}');
 const parent=s.parentQ?'<span>'+t('原式','Original')+' '+math('q_0='+frac(s.parentQ)+',\\quad q=q_0^2')+'</span>':'';
 const link=ext(notes+'square/README.md#'+s.code.toLowerCase(),t('公式索引','Formula index'));
 return '<div class="provenance"><div><span class="pubtag">'+label+'</span>'+detail+parent+link+'</div></div>';
}
const trinomialGroups=['ivg','ivq','ivd','vg','ivv'];
function pairingHeading(r){
 const degree=(r.pairing||r.ivg).d;
 return esc(r.id)+' · '+(degree===2?t('二次无理参数','Quadratic parameters'):t('有理参数','Rational parameters'));
}
function pairingInfo(r){
 const {plus,minus,diagonal,rhsDegree,code}=r.pairing;
 const group=diagonal?'ivd':r.id.startsWith('VG')?'vg':'ivq';
 const label=diagonal?t('对角特例','Diagonal case'):t('直接配平方','Direct square completion');
 const maps=diagonal?'N='+minus:'N_+='+plus+',\\quad N_-='+minus;
 const rhs=rhsDegree===4?t('右端系数为四次代数数','RHS coefficient of degree four'):t('右端系数为二次无理数','Quadratic RHS coefficient');
 return '<div class="provenance"><div><span class="pubtag">'+label+'</span>'+
  (code?'<span class="code">'+esc(code)+'</span>':'')+
  '<span>'+math(maps)+'</span><span>'+rhs+'</span>'+
  '<a href="#atlas/'+group+'">'+t('查看本组','View group')+' · '+group.toUpperCase()+'</a></div></div>';
}
function provenance(f,r){
 if(r.pairing)return pairingInfo(r);
 if(r.square)return squareInfo(r);
 if(r.ivg){
  const {plus,minus}=r.ivg;
  const kind=r.related?t('换元派生式','By substitution'):t('直接配平方','Direct square completion');
  const degrees=math('N_+='+plus+',\\quad N_-='+minus);
  return '<div class="provenance"><div><span class="pubtag">'+kind+'</span>'+
    '<span>'+(r.related?t('起始式的配平方次数','Map degrees for the starting series'):t('配平方次数','Map degrees'))+' '+degrees+'</span>'+
    '<a href="#atlas/ivg">'+t('查看全部 18 条','View all 18 series')+'</a></div></div>';
 }
 const s=r.sun;
 if(!s)return '';
 const cite=({url,ref,loc})=>ext(url,esc(sourceLabel(ref)+(loc?' · '+loc:'')));
 const code=s.code;
 const dual=s.dual?'<a href="'+(sunMode?'#sun/':'#f/')+s.dual+'">'+t('对偶式 ','Dual ')+esc(s.dual.split('/')[1])+icon('arrow',14)+'</a>':'';
 const status=s.kind==='replacement'?sunKind(s):s.correction?sunKind(s)+' · '+sectionLabel('fixed'):sunKind(s);
 return '<div class="provenance"><div><span class="pubtag'+(s.correction?' edited':'')+'">'+status+'</span>'+
   (sunMode?(code===r.id?'':'<span class="code">'+code+'</span>'):'<a class="code" href="#sun/'+f.id+'/'+r.id+'">'+code+'</a>')+cite(s)+(s.also?cite(s.also):'')+dual+'</div>'+
   (s.correction?'<p>'+esc(s.correction[en?1:0])+'</p>':'')+'</div>';
}
const title=f=>esc(en?f.en:f.zh);
const fixed=(v,d=3)=>parseFloat(v.toPrecision(d)).toString();
const speed=r=>(-Math.log10(r.rho));
const rate=(r,d=5)=>r.rho<.0001?math(r.rho.toExponential(d-1).replace(/e([+-]?\d+)/,'\\times10^{$1}')):fixed(r.rho,d);
function detailRate(r) {
 if(r.boundary)return '<span class="rate-pair">1<span>'+t('边界收敛','Boundary convergence')+'</span></span>';
 const value=r.absRate||r.q?.replace(/^-/,'');
 if(!value)return rate(r,8);
 // Compare the eight displayed digits as a fraction, without floating-point equality.
 const [num,den]=value.split('/').map(BigInt);
 const [digits,exp]=r.rho.toExponential(7).split('e');
 const exact=BigInt(digits.replace('.',''))*den===num*10n**BigInt(7-Number(exp));
 return '<span class="rate-pair">'+math('\\displaystyle '+frac(value))+'<span>'+(exact?'= ':'≈ ')+rate(r,8)+'</span></span>';
}
const norm=s=>s.toLowerCase().normalize('NFKC').replace(/[−–]/g,'-').replaceAll('，',',')
 .replace(/\\prime|[’′]/g,"'").replace(/^arxiv:/,'').replace(/[\s\\{}]/g,'');
const familySearch=new Map(),recordSearch=new Map(),exactIds=new Map(),equations=new Map();
const sourceKeys=new Set();
function locKeys(loc){
 if(!loc)return [];
 const labels=loc.split(' · ');
 // Keep the numbers in remarks and examples searchable alongside numbered formulas.
 return labels.concat(loc.match(/\d+\.\d+[′']*/g)||[]).map(norm)
  .filter(v=>/^(?:\d+\.\d+|[ivx]+\d+)/.test(v));
}
function indexEquation(id,{loc,ref}){
 if(ref&&/^\d/.test(ref)){
  sourceKeys.add(ref);
  sourceKeys.add(ref.replace(/v\d+$/,''));
 }
 for(const code of locKeys(loc)){
  if(!equations.has(code))equations.set(code,new Set());
  equations.get(code).add(id);
 }
}
for(const f of data){
 familySearch.set(f.id,norm([f.zh,f.en,f.id,f.terms,f.formula,...f.defs,...(f.rules||[]).map(r=>r.id)].join(' ')));
 for(const r of f.items){
  exactIds.set(norm(r.id),r.id);
  if(r.trinomial)exactIds.set(norm(r.trinomial.id),r.id);
  const s=r.sun;
  if(s){
   exactIds.set(norm(s.code),r.id);
   indexEquation(r.id,s);
   if(s.also)indexEquation(r.id,s.also);
  }
  for(const alias of r.aliases||[]){
   const m=/^Sun \((\d+\.\d+)\)$/.exec(alias);
   if(m)indexEquation(r.id,{loc:m[1]});
  }
  const label=r.order?String(r.order)+'F'+(r.order-1)+' '+r.order+'阶':'';
  const tag=r.degree+'次 degree'+r.degree;
  const publication=s?[s.ref,s.loc,s.also?.ref,s.also?.loc,s.code,s.kind,'Sun Zhi-Wei 孙智伟',
    s.kind==='dual'?'对偶 conjugate':s.kind==='replacement'?'替代':s.kind==='corollary'?'推论':'',
    s.correction&&s.kind!=='replacement'?'校正 勘误 correction corrected':'',s.kernel?'卷积'+s.kernel+' type'+s.kernel:''].join(' '):'';
  const alt=r.trinomial;
  recordSearch.set(r,norm([r.id,alt?.id,alt?.terms,alt?.eq,alt?.defs.join(' '),r.aliases?.join(' '),label,tag,r.name,r.terms,r.boundary?'边界收敛 boundary':'',r.eq,r.q,r.absRate,r.weight,r.argument,r.rhs,r.A,r.B,r.C,r.P,r.P1,r.defs?.join(' '),r.rho.toString(),r.rho.toFixed(10),publication,r.denDegree?'有理权重 rational weight':''].join(' | ')));
 }
}
const filterTokens=q=>q.trim().split(/\s+/).map(norm).map(v=>v.replace(/^\((\d+\.\d+)\)$/,'$1')).filter(Boolean);
function recMatch(r,token){
 if(exactIds.has(token))return r.id===exactIds.get(token);
 if(token==='ivv')return !!(r.pairing||r.trinomial);
 if(trinomialGroups.includes(token))return (r.trinomial||r).id.toLowerCase().startsWith(token);
 if((r.trinomial||r).pairing?.code?.toLowerCase()===token)return true;
 if(r.square&&token===r.square.code.slice(2).toLowerCase())return true;
 if(equations.has(token))return equations.get(token).has(r.id);
 if(['孙智伟','sun','zhi-wei'].includes(token))return !!r.sun;
 if(/^(sc\d\d|dc\d{3}|ta\d{3}|ho\d{3}|(i{1,3}|iv|v|vii|[untrhcab])\d+|cy\d-\d+)$/.test(token))return r.id.toLowerCase()===token||!!r.aliases?.some(a=>token===a.toLowerCase());
 if(/^\d{4,}$/.test(token))return new RegExp('(^|\\D)'+token+'(\\D|$)').test(recordSearch.get(r));
 return recordSearch.get(r).includes(token);
}
const defaults=()=>({q:'',cat:'all',sort:'default',degree:'',order:'',fast:'',filters:false,m:5,section:'all',paper:''});
const atlasState=defaults(),sunState=defaults();
let state=atlasState;
const byId=(f,id)=>f.items.find(r=>r.id===id);
// When a record has two references, require the paper and the equation
// to belong to the same one. For example (5.9) is (5.1) in the later paper.
function citationFilter(tokens,paper=''){
 const refs=tokens.filter(tok=>sourceKeys.has(tok));
 const keys=tokens.filter(tok=>equations.has(tok));
 if(!refs.length&&!paper)return ()=>true;
 return ({sun:s})=>!!s&&[s,s.also].some(c=>c&&(!paper||c.ref===paper)
   &&refs.every(ref=>ref===c.ref||ref===c.ref.replace(/v\d+$/,''))
   &&keys.every(key=>locKeys(c.loc).includes(key)));
}
function results(){
 const query=filterTokens(state.q), found=[];
 const matchesPaper=citationFilter(query,state.paper);
 const matchesSpeed=r=>!state.fast||(state.fast==='boundary'?r.boundary:speed(r)>=Number(state.fast));
 const matchesDegree=r=>{
  if(!state.degree)return true;
  if(state.degree==='rational')return !!r.denDegree;
  return !r.denDegree&&(state.degree==='5+'?r.degree>=5:+state.degree===r.degree);
 };
 for(const f of catalogue()){
  if(!catMatch(f,state.cat))continue;
  const left=query.filter(token=>exactIds.has(token)||equations.has(token)||['sun','孙智伟','zhi-wei'].includes(token)||!familySearch.get(f.id).includes(token));
  const items=f.items.filter(r=>matchesDegree(r)&&(!state.order||(+state.order===r.order))&&matchesSpeed(r)
   &&(!sunMode||inSection(r.sun,state.section))
   &&matchesPaper(r)
   &&left.every(tok=>recMatch(r,tok)));
  if(!items.length)continue;
  if(state.sort==='fast'||state.sort==='slow')items.sort((a,b)=>(state.sort==='fast'?1:-1)*(a.rho-b.rho));
  let pick=items[0];
  if(!['fast','slow'].includes(state.sort))pick=items.find(r=>r.id===f.pick)||pick;
  found.push({f,items,pick});
 }
 if(state.sort==='fast'||state.sort==='slow')found.sort((a,b)=>(state.sort==='fast'?1:-1)*(a.pick.rho-b.pick.rho));
 if(state.sort==='count')found.sort((a,b)=>b.items.length-a.items.length);
 return found;
}
function shell(section){
 const item=(where,zh,eng)=>'<a '+(section===where?'aria-current="page" ':'')+'href="#'+where+'">'+t(zh,eng)+'</a>';
 document.documentElement.lang=en?'en':'zh-CN';
 $('#mast').innerHTML='<a class="logo" href="#atlas"><img src="mark.svg" alt="" width="35" height="35">Pi Atlas</a><nav>'+item('atlas','公式图谱','Atlas')+item('sun','孙智伟专题','Zhi-Wei Sun')+item('pi2','1/π² 附录','1/π²')+item('methods','方法笔记','Methods')+item('about','关于','About')+'</nav><div class="right"><button id="lang" aria-label="'+t('Switch to English','切换中文')+'">'+icon('globe',17)+t('EN','中文')+'</button><span></span>'+ext(repo,icon('github',19)+'<span>GitHub</span>','github')+'</div>';
 $('#lang').onclick=()=>{en=!en;try{localStorage.setItem('atlas.lang',en?'en':'zh')}catch{};route(true)};
 $('#foot').innerHTML='<a href="#atlas"><img src="mark.svg" alt="" width="24" height="24">Pi Atlas</a><span>'+t('公式、参数与推导笔记','Series, parameters and derivations')+'</span>'+ext(repo,'GitHub');
}
const heroTitle=()=>t('<i>1<span>/</span>π</i> 级数图谱','Series for <i>1<span>/</span>π</i>');
function rosette(m){
 const tau=2*Math.PI, r=n=>Math.round(100*n)/100;
 let lines='',curve='',mark,axes='',ticks='';
 for(let i=-12;i<=12;i++){
  axes+='<path d="M'+i*23+' -155v310"/>';
  if(Math.abs(i)<=6)axes+='<path d="M-295 '+i*23+'h590"/>';
 }
 for(let i=0;i<72;i++){
  ticks+='<path transform="rotate('+i*5+')" d="M0 -130v'+(i%6?3:7)+'"/>';
 }
 for(let j=0;j<41;j++){
  let points='';
  const h=j/40;
  for(let i=0;i<=540;i++){
   const a=i*tau/540, b=(1-m)*a + .93*(h-.5);
   const x=(69+h*21)*Math.cos(a)+(56-21*h)*Math.cos(b);
   const y=(69+h*21)*Math.sin(a)+(56-21*h)*Math.sin(b);
   let phi=-.30+1.4*(h-.5),xx=x*Math.cos(phi)-y*Math.sin(phi),yy=x*Math.sin(phi)+y*Math.cos(phi);
   points+=(i===0?'M':'L')+r(xx)+' '+r(yy);
   if(j===28&&i===0)mark=[xx,yy];
  }
  if(j===28)curve=points;
  else lines+='<path stroke-opacity="'+(.48+.37*Math.abs(2*h-1))+'" d="'+points+'Z"/>';
 }
 return '<svg class="plot" role="img" aria-label="'+t('具有 '+m+' 重旋转对称的曲线族','Curves with '+m+'-fold rotational symmetry')+'" viewBox="-290 -152 580 304"><defs><radialGradient id="fade"><stop offset="0.22" stop-color="white"/><stop offset="1" stop-color="black"/></radialGradient><mask id="mask"><rect x="-290" y="-152" width="580" height="304" fill="url(#fade)"/></mask></defs><g fill="none"><g mask="url(#mask)" stroke="#aac0ec" stroke-width=".75">'+axes+'</g><g stroke="#b3c6e6" stroke-width=".75"><path d="M-237 0h474M0-146v292"/><circle r="125" stroke-dasharray="3 4"/><circle r="69" stroke-dasharray="2 4"/>'+ticks+'</g><g stroke="#224fbc" stroke-width=".92">'+lines+'</g><path d="'+curve+'Z" stroke="#e25730" stroke-width="1.45"/><circle r="4.3" cx="'+mark[0]+'" cy="'+mark[1]+'" fill="#e25730" stroke="#fff" stroke-width="1.2"/></g><g fill="#687e9e" font-size="12" font-style="italic" font-family="Georgia"><text x="214" y="-9">Re</text><text x="7" y="-134">Im</text></g></svg>';
}
function draw(){
 $('#plot').innerHTML=rosette(state.m);
 $('#orderLabel').innerHTML='<i>m</i> = '+state.m;
}
function select(id,options,current,cls=''){
 return '<div class="select '+cls+'">'+(id==='sort'?icon('sort',16):'')+'<select id="'+id+'" aria-label="'+esc(options[0][1])+'">'+options.map(([k,v])=>'<option value="'+k+'" '+(String(k)===current?'selected':'')+'>'+esc(v)+'</option>').join('')+'</select>'+icon('down',14)+'</div>';
}
function search(id,ph,val=''){
 return '<div class="search">'+icon('search',19)+'<input id="'+id+'" type="search" aria-label="'+esc(ph)+'" placeholder="'+esc(ph)+'" value="'+esc(val)+'" autocomplete="off" spellcheck="false"><kbd>/</kbd></div>';
}
function home(){
 document.title=(sunMode?t('孙智伟专题','Zhi-Wei Sun'):t('1/π 级数图谱','Series for 1/π'))+' · Pi Atlas';
 const orders=Array.from(new Set(catalogue().flatMap(f=>f.items.map(r=>r.order).filter(Boolean)))).sort((a,b)=>a-b);
 const stat=(n,w)=>'<div><b>'+n+'</b>'+w+'</div>';
 const selectSet=select('degree',[['',t('全部权重次数','All degrees')],...[1,2,3,4,5,6,7,8,'5+'].map(n=>[n,t(n+' 次权重','Degree '+n)]),['rational',t('有理函数权重','Rational weights')]],state.degree)+select('order',[['',t('全部超几何阶数','All orders')],...orders.map(n=>[n,n+'F'+(n-1)])],state.order)+select('fast',[['',t('全部收敛速度','All speeds')],...[1,2,4,8,12].map(n=>[n,'≥ '+n+t(' 位 / 项',' digits / term')]),['boundary',t('边界收敛 · |ρ| = 1','Boundary · |ρ| = 1')]],state.fast);
 $('#main').innerHTML=(sunMode?sunHeading():'<section class="hero"><div class="wrap intro"><div class="introtext"><div class="eyebrow"><span></span>RECIPROCAL OF PI ATLAS</div><h1>'+heroTitle()+'</h1><p>'+t('按参数族整理的 Ramanujan 型级数，收录公式、收敛比与推导。','An index of Ramanujan-type series, grouped by family, with convergence rates and derivations.')+'</p><div class="stats">'+stat(data.length,t('公式族','families'))+stat(fmt(count),t('具体公式','series'))+stat(Math.max(...orders),t('最高阶数','max. order'))+'</div></div><div class="art"><div id="plot"></div><div class="plotnav"><button id="prevM" aria-label="'+t('减小对称阶数','Decrease symmetry order')+'">'+icon('chevron',16)+'</button><span id="orderLabel"></span><button id="nextM" aria-label="'+t('增加对称阶数','Increase symmetry order')+'">'+icon('chevron',16)+'</button></div></div></div></section>')+
 '<section class="wrap catalog">'+(sunMode?sunFilters():'')+'<div class="toolbar">'+search('find',sunMode?t('输入式号、论文编号或参数','Equation, paper ID or parameter'):t('搜索公式、参数、编号或作者','Find a series, parameter, ID or author'),state.q)+'<button id="filters" class="btn" aria-expanded="'+state.filters+'">'+icon('filter',17)+t('筛选','Filter')+'<i></i></button>'+select('sort',[['default',t('默认排序','Default order')],['fast',t('收敛最快','Fastest first')],['slow',t('收敛最慢','Slowest first')],['count',t('条目最多','Most entries')]],state.sort)+'<button class="btn export" id="export">'+icon('download',17)+t('导出数据','Export')+'</button></div>'+
 '<div id="advanced" '+(state.filters?'':'hidden')+'>'+selectSet+'<button class="bare" data-reset>'+t('清除筛选','Clear filters')+'</button></div><div class="tabrow"><div id="cats"></div><span id="matches" aria-live="polite"></span></div><div id="rows"></div></section>';
 if(sunMode){
  $('#paper').onchange=e=>{state.paper=e.target.value;table()};
 }else{
  draw();
  $('#prevM').onclick=()=>{state.m=state.m===3?9:state.m-1;draw()};
  $('#nextM').onclick=()=>{state.m=state.m===9?3:state.m+1;draw()};
 }
 $('#find').oninput=e=>{state.q=e.target.value;table()};
 $('#filters').onclick=()=>{state.filters=!state.filters;$('#advanced').hidden=!state.filters;$('#filters').setAttribute('aria-expanded',state.filters)};
 $('#export').onclick=()=>exportData(results().map(({f,items,pick})=>({...f,items,pick:pick.id})),sunMode?'pi-atlas-sun':'pi-atlas');
 for(const key of ['sort','degree','order','fast'])$('#'+key).onchange=e=>{state[key]=e.target.value;table()};
 table();
}


function motif(f){
 const idx=data.findIndex(g=>g.id===f.id),m=[5,4,7,6,3,8,6,4,5,5,7,6,4,5,6,7][idx%16];
 let g='';
 for(let j=0;j<m;j++){
  const deg=360*j/m;
  let path=['<ellipse rx="8.6" ry="13" cy="-6"/>','<ellipse rx="11" ry="15.8" cy="-4" transform="rotate(28)"/>','<path d="M0-20C-16-9-16 7 0 11C16 7 16-9 0-20Z"/>','<circle r="11.7" cy="-8"/>','<path d="M0-19Q-21-8-4 13Q12 16 0-19Z"/>'][idx%5];
  g+='<g transform="rotate('+deg+')">'+path+'</g>';
 }
 return '<svg aria-hidden="true" class="motif" viewBox="-22 -22 44 44" fill="none" stroke="currentColor" stroke-width=".85">'+g+'</svg>';
}
function series(f,r,compact=false){
 const parts=formulaParts(f,r,compact);
 return '<div class="'+(compact?'sample':'equation primary')+'" data-parts="'+esc(JSON.stringify(parts))+'">'+math(parts.join(''),true)+'</div>';
}
// Keep whole factors together. Fit a single line first, then balance the
// available breaks, retaining the weight and the value even on narrow screens.
function fitRows(){
 if($('#list'))centerEntry();
 const entries=$$('[data-parts]');
 for(const el of entries)el.style.fontSize='';
 const pending=[];
 for(const el of entries){
  const style=getComputedStyle(el);
  const width=el.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight)-5;
  if(width<=0)continue;
  const size=parseFloat(style.fontSize);
  if(!el.measures)el.measures={full:el.querySelector('.katex').getBoundingClientRect().width/size};
  pending.push({el,width,size,parts:JSON.parse(el.dataset.parts)});
 }
 for(const {el,width,size,parts} of pending){
  if(el.measures.full*size*.78>width && !el.measures.factors){
   el.innerHTML=parts.map(p=>math(p,true)).join('');
  }
 }
 for(const item of pending){
  const {el,width,size,parts}=item;
  const m=el.measures;
  if(m.full*size*.78<=width)continue;
  m.factors??=Array.from(el.querySelectorAll('.katex-display>.katex'),k=>k.getBoundingClientRect().width/size);
  let best=Infinity;
  // There are at most four factors, so at most seven ways to wrap.
  for(let mask=1;mask<1<<(parts.length-1);mask++){
   const lines=[''],widths=[0];
   for(let i=0;i<parts.length;i++){
    if(i && mask&(1<<(i-1))){
     const product=!parts[i].startsWith('=')&&!parts[i].startsWith('\\overset');
     lines.push(product?'{}\\times ':'');
     widths.push(product?1.6:0);
    }
    lines[lines.length-1]+=parts[i];
    widths[widths.length-1]+=m.factors[i];
   }
   const longest=Math.max(...widths);
   // If several layouts fit near full size, prefer fewer, better balanced lines.
   const cost=Math.max(longest,width/(size*.86))*(1+.065*(lines.length-2))+.01*longest;
   if(cost<best){best=cost;item.lines=lines}
  }
 }
 for(const {el,parts,lines} of pending){
  const tex=lines?'\\begin{gathered}\\displaystyle '+lines.join('\\\\[.45em]\\displaystyle ')+'\\end{gathered}':parts.join('');
  if(el.layout!==tex && (lines||el.layout))el.innerHTML=math(tex,true);
  el.layout=tex;
 }
 for(const item of pending)item.natural=item.el.querySelector('.katex').getBoundingClientRect().width;
 for(const {el,size,width,natural} of pending){
  el.style.fontSize=Math.max(9,size*Math.min(1,width/natural))+'px';
 }
}
function table(){
 const out=results(),size=out.reduce((n,r)=>n+r.items.length,0);
 $('#cats').innerHTML=Object.entries(cats()).map(([id,label])=>'<button data-cat="'+id+'" aria-pressed="'+(id===state.cat)+'">'+label+'<span>'+catalogue().filter(f=>catMatch(f,id)).length+'</span></button>').join('');
 $('#matches').textContent=t(out.length+' 族 · '+fmt(size)+' 条',out.length+' families · '+fmt(size)+' series');
 $('#export').disabled=!size;
 const nf=['degree','order','fast'].reduce((n,k)=>n+!!state[k],0);
 $('#filters i').textContent=nf||'';
 const reset='<button class="bare" data-reset>'+t('重置搜索与筛选','Reset search and filters')+'</button>';
 if(!size){$('#rows').innerHTML='<div class="empty">'+icon('search',28)+'<h3>'+t('没有匹配的公式','No matching series')+'</h3>'+reset+'</div>';return}
 let rows='<div class="grid labels"><div>'+t('公式族','Family')+'</div><div>'+t('代表公式 / 参数','Series / parameters')+'</div><div>'+t('收敛因子','Rate')+' '+math('|\\rho|')+'</div><div>'+t('条目','Entries')+'</div><div></div></div>';
 for(const {f,items,pick:r} of out){
  const name=f.id+' <span>·</span> '+cats()[f.cat]+'<span class="mobile-count"> · '+items.length+'</span>',digits=speed(r);
  rows+='<a class="grid row" href="'+entryURL(f,r)+'" aria-label="'+title(f)+' · '+r.id+'"><div class="name">'+motif(f)+'<div><b>'+title(f)+'</b><small>'+name+'</small></div></div>'+
   (r.trinomial&&filterTokens(state.q).some(k=>k==='ivv'||k.startsWith('ivd')||k===r.trinomial.pairing.code.toLowerCase())?series(ivFamily,r.trinomial,true):series(f,r,true))+
   '<div class="rho" title="'+esc('|ρ| ≈ '+r.rho.toPrecision(8)+' · '+digits.toPrecision(6)+t(' 位 / 项',' digits per term'))+'"><span>'+rate(r,5)+'</span><div class="bar"><i style="width:'+Math.min(100,Math.max(2,100*Math.log1p(digits)/Math.log(30)))+'%"></i></div></div><div class="num">'+items.length+'</div><div class="go">'+icon('arrow',19)+'</div></a>';
 }
 $('#rows').innerHTML=rows;fitRows();
}
function notify(msg){let s=$('#status');s.textContent=msg;s.classList.add('pop');clearTimeout(notify.timer);notify.timer=setTimeout(()=>s.classList.remove('pop'),2400)}
function exportData(rows,id){
 if(!rows.length)return;
 rows=rows.map(f=>({...f,items:f.items.map(r=>{
  const entry={...r,latex:texText(f,r)};
  if(r.trinomial)entry.trinomial={...r.trinomial,latex:texText(ivFamily,r.trinomial)};
  return entry;
 })}));
 saveJSON(rows,id);
}
function saveJSON(rows,id){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(rows,null,2)],{type:'application/json'}));a.download=id+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500);
 notify(t('已导出当前结果','Exported current selection'));
}
async function copy(text){
 try{await navigator.clipboard.writeText(text)}catch{
  const a=document.createElement('textarea');a.value=text;a.style.cssText='position:fixed;left:0;bottom:0;height:1px;opacity:.01';document.body.append(a);a.select();
  const ok=document.execCommand('copy');a.remove();if(!ok){prompt(t('请复制以下内容','Copy the following'),text);return}
 }
 notify(t('已复制到剪贴板','Copied to clipboard'));
}
// Seven type IV specializations already have K4 entries. Keep the
// published normalization and the trinomial normalization on one page.
const ivFamily=data.find(f=>f.id==='SIV');
function diagonalVersion(alt){
 if(!alt)return '';
 return '<section class="params"><h3>'+t('等价的 IV 型写法','Equivalent type IV series')+'</h3>'+
  block('T_{2n}(2,1)=\\binom{4n}{2n}')+
  '<div class="formula"><div class="fbar"><strong>'+pairingHeading(alt)+'</strong><div>'+
  ext(notes+alt.source+'.md',t('配平方证明','Proof'),'textbtn')+
  '<button class="textbtn" id="copyIV">'+icon('copy',16)+t('复制 LaTeX','Copy LaTeX')+'</button></div></div>'+
  series(ivFamily,alt)+'</div>'+pairingInfo(alt)+alt.defs.map(s=>block(s)).join('')+'</section>';
}
let selected='',inside='',groupLimited=false;
function choose(f,r){
 selected=r.id;
 const origin=r.source||f.source;
 const basic=[['ID',r.id],[t('收敛因子','Rate')+' '+math('|\\rho|'),detailRate(r)],[t('渐近位数 / 项','Digits / term'),fixed(speed(r),7)],[r.denDegree?t('权重次数 · 分子 / 分母','Degree · num / den'):r.sun?.kind==='harmonic'?t('多项式次数','Polynomial degree'):t('权重次数','Degree'),r.denDegree?r.degree+' / '+r.denDegree:r.degree]];
 if(r.order)basic.push([t('超几何阶数','Order'),r.order]);
 const info=basic.map(([a,b])=>'<div><small>'+a+'</small><span>'+b+'</span></div>').join('');
 const sources=[origin,...(f.id==='SC'&&r.id!=='SC11'?['ten_corner_series_zh']:[]),...(origin==='cycles_3_6_zh'?['cycles_3_6_proof_zh']:[]),...(f.id==='DCU'?['circle_hour_families_zh']:[])];
 const lab=key=>key==='ten_corner_series_zh'?t('十条公式表','Table of ten series'):key==='cycles_3_6_proof_zh'?t('推导','Derivation'):key==='circle_hour_families_zh'?t('参数通式','Parameter formulas'):key==='two_angle_one_over_pi_results_zh'||key==='cycles_3_6_zh'?t('原始公式表','Source table'):t('推导笔记','Derivation notes');
 if(r.sun?.proof&&origin!==r.sun.proof)sources.push(r.sun.proof);
 if(r.sun?.more)sources.push(r.sun.more);
 if(r.square?.prior)sources.push(r.square.prior);
 const label=key=>key===r.square?.prior?t('原始公式表','Source table'):key==='sun_primed_S_list_zh'?t('权重表','Weights'):key==='sun_old_super_catalan_zh'?t('两种写法','Two forms'):key==='sun_pairing_I_V_zh'?t('配平方证明','Square completion'):key==='sun_I1_seven_zh'?t('七次配方','Degree seven'):key===r.sun?.proof&&key!==origin?t('文献对应与证明','Source and proof'):lab(key);
 const heading=(r.ivg||r.pairing)?pairingHeading(r):r.name&&(!en||!/[\u3400-\u9fff]/.test(r.name))?esc(r.name):title(f);
 let panels=defs(f,r).map(s=>block(s)).join('');
 if(coefficientTable(r))panels+='<details><summary>'+t('展开多项式系数','Polynomial coefficients')+' · '+(r.degree+1)+'</summary><div class="coeff">'+coefficients(r).map((v,i)=>'<div>'+math('p_{'+i+'}')+(r.P1?math(v):'<code>'+esc(v)+'</code>')+'</div>').join('')+'</div></details>';
 const aliases=r.aliases?.length?'<p class="aliases">'+t('原表编号','Source IDs')+'　'+r.aliases.map(esc).join(' · ')+'</p>':'';
 const mainEq=series(f,r);
 const exact=texText(f,r);
 const shared=f.items.length>1&&formula(f,r)!==f.formula?'<details><summary>'+t('本族记号与通式','Family notation')+'</summary>'+block(f.formula)+f.defs.map(s=>block(s)).join('')+'</details>':'';
 const ruleTitle=f.id==='SVI'?t('五个参数族与勒让德边界公式','Five parameter families and the Legendre boundary formula'):t('三个连续参数通式','Three parameter identities');
 const ruleLinks=f.id==='SVI'?'<div class="sources">'+ext(notes+'sun_vi_rational_zh.md',t('三次权重通式','Cubic weights'))+ext(notes+'sun_vi_rational_weights.txt',t('五族系数表','Coefficient table'))+ext(notes+'sun_vi_telescoping_zh.md',t('相邻项消元','Eliminating adjacent terms'))+'</div>':'';
 const rules=f.rules?'<details id="rules"><summary>'+ruleTitle+'</summary>'+f.rules.map(v=>'<h4>'+esc(v.id)+'</h4>'+v.defs.map(s=>block(s)).join('')+block(v.eq)).join('')+ruleLinks+'</details>':'';
 const related=r.related?'<a href="'+(sunMode&&sunRecords.some(z=>z.id===r.related.split('/')[1])?'#sun/':'#f/')+esc(r.related)+'">'+(r.ivg?t('起始式 ','Starting series '):r.related.startsWith('SIV/IVG')?t('换元派生式 ','Transformed series '):t('对应公式 ','Related series '))+esc(r.related.split('/')[1])+icon('arrow',15)+'</a>':'';
 const aliasSearch=filterTokens(state.q);
 const coef=coefficientTable(r)?'<span class="cue">'+t('系数见下表','See coefficients below')+'</span>':'';
 $('#focus').innerHTML='<div class="summary">'+info+'</div><div class="formula"><div class="fbar"><strong>'+heading+'</strong><div>'+ext(r.sun?.url||notes+origin+'.md',r.sun?t('原文','Paper'):t('出处','Source'),'textbtn')+'<button class="textbtn" id="copy">'+icon('copy',16)+t('复制 LaTeX','Copy LaTeX')+'</button><button id="link" title="'+t('复制链接','Copy link')+'" aria-label="'+t('复制链接','Copy link')+'">'+icon('link',17)+'</button></div></div>'+mainEq+coef+'</div>'+provenance(f,r)+
 (panels?'<section class="params"><h3>'+t('定义与参数','Definitions and parameters')+'</h3>'+(r.order>6?'<p class="caption">'+t('参数按重数取积。','Products count each parameter with its multiplicity.')+'</p>':'')+panels+'</section>':'')+diagonalVersion(r.trinomial)+aliases+rules+shared+
 '<details><summary>LaTeX</summary><pre>'+esc(exact)+'</pre></details>'+
 '<div class="sources">'+icon('book',18)+[...new Set(sources)].map(v=>ext(notes+v+'.md',label(v))).join('')+related+'</div>'+
 '<p class="caption">'+t('长公式可横向滚动。收敛因子按通项绝对值的根值上极限计算。','Scroll long equations sideways. The rate is the root limsup of the absolute summands. Source notes are in Chinese.')+'</p>';
 if(f.rules?.some(v=>aliasSearch.includes(v.id.toLowerCase())))$('#rules').open=true;
 $('#copy').onclick=()=>copy(exact);
 if(r.trinomial)$('#copyIV').onclick=()=>copy(texText(ivFamily,r.trinomial));
 $('#link').onclick=()=>copy(location.href);
 document.title=r.id+' · '+(en?f.en:f.zh)+' · Pi Atlas';
}
function centerEntry(){
 const el=$('#list [aria-current]');
 if(el)$('#list').scrollTop=el.offsetTop-Math.max(10,($('#list').clientHeight-el.offsetHeight)/2);
}
function sidebar(f,items){
 const tokens=filterTokens(inside);
 const matchesPaper=citationFilter(tokens);
 const subset=items.filter(r=>matchesPaper(r)&&tokens.every(k=>recMatch(r,k)));
 if(state.sort==='fast'||state.sort==='slow')subset.sort((a,b)=>(state.sort==='fast'?1:-1)*(a.rho-b.rho));
 $('#subcount').textContent=fmt(subset.length)+' / '+fmt(f.items.length);
 $('#list').innerHTML=subset.length?subset.map(r=>'<a href="'+entryURL(f,r)+'" '+(selected===r.id?'aria-current="true"':'')+'><strong>'+r.id+'</strong><span>'+rate(r,4)+'</span></a>').join(''):'<button class="bare" id="resetIn">'+t('清空族内搜索','Reset family search')+'</button>';
 centerEntry();
 document.fonts.ready.then(centerEntry);
 return subset;
}
function detail(f,r,same){
 // Keep paper and status filters available when a result opens a large family.
 const paired=filterTokens(state.q).some(k=>trinomialGroups.includes(k));
 const matches=sunMode||paired?results().find(g=>g.f.id===f.id)?.items:null;
 const partial=matches?.length>0&&matches.length<f.items.length;
 if(!same){
  inside='';
  groupLimited=partial&&(matches.length>1||!exactIds.has(norm(state.q)));
 }
 if(!partial||!matches.includes(r))groupLimited=false;
 const limit=partial?'<label class="group-limit"><input type="checkbox" id="groupOnly"'+(groupLimited?' checked':'')+'>'+t('只看筛选结果','Show matches only')+' · '+matches.length+'</label>':'';
 $('#main').innerHTML='<article class="wrap detail"><a class="back" href="'+collectionURL()+'">'+icon('arrow',17)+(sunMode?t('返回孙智伟专题','Back to Sun’s series'):t('返回图谱','Back to atlas'))+'</a><div class="familyHead">'+motif(f)+'<div><span class="eyebrow">'+f.id+'　/　'+cats()[f.cat]+'</span><h1>'+title(f)+'</h1></div><button id="familyDL" class="btn">'+icon('download',17)+(sunMode?t('导出本组','Export group'):t('导出本族','Export family'))+'</button></div>'+
 '<div class="split"><aside><div class="subhead"><b>'+(sunMode?t('专题内同族','In this collection'):t('族内公式','Entries'))+'</b><span id="subcount"></span></div>'+search('inside',t('编号、参数或系数','ID or parameter'),inside)+limit+'<div class="subhead tiny"><span>'+t('编号','ID')+'</span><span>'+math('|\\rho|')+'</span></div><div id="list"></div></aside><div id="focus"></div></div></article>';
 const download=$('#familyDL');
 function refreshList(){
  const shown=sidebar(f,groupLimited?matches:f.items);
  const limited=(sunMode||paired)&&shown.length<f.items.length;
  download.disabled=limited&&!shown.length;
  if(sunMode||paired)download.innerHTML=icon('download',17)+(limited?t('导出所示','Export shown'):sunMode?t('导出本组','Export group'):t('导出本族','Export family'));
  download.onclick=()=>exportData([limited?{...f,items:shown,pick:shown[0]?.id}:f],(sunMode?'pi-atlas-sun-':'pi-atlas-')+f.id);
 }
 choose(f,r);refreshList();fitRows();
 $('#inside').oninput=e=>{inside=e.target.value;refreshList()};
 if(partial)$('#groupOnly').onchange=e=>{groupLimited=e.target.checked;refreshList()};
}


function article(mode){
 const isAbout=mode==='about';
 const name=isAbout?t('关于图谱','About the atlas'):t('从角点到级数','From corners to series');
 document.title=name+' · Pi Atlas';
 const sc=byId(data[0],'SC05');
 const para=(zh,en)=>'<p>'+t(zh,en)+'</p>', h=(zh,en)=>'<h2>'+t(zh,en)+'</h2>';
 const homeLink='<a href="#atlas" class="back">'+icon('arrow',17)+t('返回图谱','Back to atlas')+'</a>';
 let body;
 if(isAbout){
  body=para('Pi Atlas 汇集 '+fmt(count)+' 条关于 1/π 的级数，按参数族或共同的构造分成 '+data.length+' 组。每组在目录中只出现一次，点开即可切换具体取值。','Pi Atlas groups '+fmt(count)+' series for 1/π into '+data.length+' families by shared parameters or construction. Open a family to inspect individual specializations.')+
  '<p><a href="#pi2">'+t('1/π² 附录','The 1/π² supplement')+'</a>'+t('单独收录超几何级数，并逐条标记证明状态。',' lists hypergeometric series separately and records the proof status of each entry.')+'</p>'+
  h('收录范围','Scope')+
  para('双圆表的 836 条记录与另行计算的 124 个高阶特例按构造合并。二角表中与它们重合的条目沿用双圆编号。三至六阶循环的解按核归类，三、四阶也可从超几何分类找到。共轭复根取一个代表。','The two-circle catalogue contains 836 records plus 124 higher-order cases. Overlaps with the two-angle table retain their original IDs as aliases. Cyclic solutions are grouped by kernel. Orders three and four also occur in the hypergeometric filter. One representative is shown for each complex conjugate pair.')+
  para('三项式部分包括孙智伟的原式及配平方得到的其他取值。可用 5.4、6.3、7.11、8.1 或 9.2 等原文式号检索。Franel 数与 gₙ 的对应公式可从详情页互相跳转。相同通项只计一次，通式另列在族内。收录顺序与文献优先权无关。','The trinomial families include series from Zhi-Wei Sun’s lists and further evaluations obtained by completing squares. Search by an original equation number such as 5.4, 6.3, 7.11, 8.1 or 9.2. Links connect the corresponding Franel and gₙ series. A repeated summand counts once. General identities appear inside their families. Inclusion makes no claim of priority.')+
  para('本批<a href="#atlas/ivv">47 条三项式级数</a>包含 <a href="#atlas/ivq">12 条 IV 型</a>、<a href="#atlas/ivd">15 条 IV 型对角特例</a>和 <a href="#atlas/vg">20 条 V 型</a>。其中 7 条对角式与 K4 共用条目。','The <a href="#atlas/ivv">47 trinomial evaluations</a> include <a href="#atlas/ivq">12 type IV series</a>, <a href="#atlas/ivd">15 diagonal cases</a> and <a href="#atlas/vg">20 type V series</a>. Seven diagonal cases share entries with K4.')+
  para('IV 型另收录<a href="#atlas/ivg">18 条几何收敛级数</a>。前八条直接配平方，后十条由换元得到，详情页可以跳转到起始式。','The <a href="#atlas/ivg">18 geometric type IV series</a> include eight direct square completions and ten transformations linked to their starting identities.')+
  para('<a href="#sun">孙智伟专题</a>把主表、预印本旧版和补充式汇在一起。每条都列出对应文献与式号，校正和同核替代式有单独标记。有理函数权重按分子和分母分别列出次数。','The <a href="#sun">Zhi-Wei Sun collection</a> groups the main list, historical versions and supplements. Entries link to the paper and equation and flag corrections and replacements. For rational weights we give both numerator and denominator degrees.')+
  h('怎样读表','Reading the index')+para('目录和族内列表用小数显示收敛因子。收敛因子为有理数时，详情页同时给出精确值和小数。默认列出每族的一条代表式。按速度排序时，改用当前筛选结果中该族最快或最慢的一条。每个条形的长度按每项位数的对数缩放。','The index and family lists show decimal rates. For rational rates the entry also gives the exact value. Each row displays a representative. Sorting by speed picks the fastest or slowest matching member in each family. Bars use a logarithmic scale for digits per term.')+
  block('|\\rho|=\\limsup_{n\\to\\infty}|u_n|^{1/n},\\qquad d=-\\log_{10}|\\rho|')+
  para('收敛因子为 1 的条目有普通收敛的证明。此时每项增加的渐近位数为零，可用“边界收敛”筛选。','Entries with a rate of 1 have proofs of ordinary convergence. Their asymptotic gain in digits per term is zero. Use the boundary filter to find them.')+
  para('同一公式可以有多个来源编号。输入 SC05、VII7、1103、−1/640000 或 109F108 即可查找。按 / 定位搜索框。导出数据保存当前筛选结果，族内的导出按钮保存整个族。','Try SC05, VII7, 1103, −1/640000 or 109F108. Press / to focus search. Export saves the current selection. On a detail page it saves the whole family.')+
  h('高阶配平方','Higher-order square completions')+
  para('<a href="#atlas/square">76 条八至十二阶级数</a>的权重次数均为阶数减二。可按<a href="#atlas/square/vp">素数赋值</a>或<a href="#atlas/square/quadratic">二次无理收敛比</a>查看。前者含 <a href="#atlas/square/paired">8 条合并相邻项的派生式</a>。','The <a href="#atlas/square">76 series of orders 8 through 12</a> have polynomial weights of degree two below the order. Browse by <a href="#atlas/square/vp">prime valuation</a> or <a href="#atlas/square/quadratic">quadratic ratio</a>. The former includes <a href="#atlas/square/paired">eight series derived by pairing terms</a>.')+
  h('数据与笔记','Data and notes')+
  para('式中 (a)ₙ 是上升阶乘。每排至多六个参数时直接列出，较长的列表用乘积表示，重复参数按重数计入。约分后的有理收敛比中，四位数及以上的分子或分母写成质因数幂的乘积。DC、HO 和高阶配平方条目的多项式系数按次数升序保存。搜索“高阶配平方”“素数赋值”“二次无理数”或“合并相邻项”可查看对应的公式。近似值用于排序或选取代数根。原始推导与核验范围见各条所附资料。','Lists of up to six parameters are written out. Longer lists use products with multiplicities. Numerators and denominators of reduced rational rates are factored separately from four digits onward. DC, HO and square-completion coefficients are stored in ascending order. Search for “square completion”, “valuation”, “quadratic irrational” or “paired terms” to find the corresponding series. Decimals specify sorting values or identify algebraic roots. The linked notes describe the derivations and scope of checks.')+
  block('(a)_n=\\prod_{j=0}^{n-1}(a+j),\\qquad (A)_n=\\prod_{a\\in A}(a)_n')+
  para('封面用两种相反方向的复旋转绘制曲线。调节 m 可以改变旋转对称的阶数。','The cover draws curves from two counter-rotating complex exponentials. Change m to vary their rotational symmetry.')+
  '<div class="sources">'+ext(repo+'/tree/main/notes',t('中文笔记与脚本','Notes and scripts'))+ext(repo,t('GitHub 仓库','GitHub repository'))+'</div>';
 }else{
  body=para('以 <a href="#f/SC/SC05">SC05</a> 为例。为什么权重是 31 + 182n？先把组合数写成两个角的平均，再看哪两个积分能给出这个一次式。','Take <a href="#f/SC/SC05">SC05</a>. Where does the weight 31 + 182n come from? Write the binomial sum as an average over two angles, then look for two integrals whose linear combination gives the weight.')+
  block(formula(data[0],sc,true))+data[0].defs.map(s=>block(s)).join('')+
  h('把内和写成矩','The inner sum as a moment')+
  para('取独立均匀的两角，令 x 和 y 分别等于各自余弦加一后的一半。用尖括号表示平均。两次应用贝塔积分得到','Choose two independent uniform angles. Let x and y be half of one plus the corresponding cosine. With brackets denoting expectation, two beta integrals give')+
  block('p=xy,\\quad h=(1-x)(1-y),\\quad w=\\frac{p}{9}-\\frac{25h}{144},\\qquad\\langle w^n\\rangle=\\frac{A_n(16,-25)}{(16\\cdot144)^n}.')+
  para('这里 |w| ≤ 25/144，可逐项展开并求导。把级数左边乘以 π，得到','Since |w| ≤ 25/144, termwise expansion and differentiation are valid. Multiplying the series by π gives')+
  block('\\pi\\left\\langle\\frac{31+60w}{(1-w)^{3/2}}\\right\\rangle,\\qquad 60=182/2-31.')+
  h('用两条曲线消元','Elimination with two curves')+
  block('\\mathcal L(a,b,c)=\\pi\\left\\langle\\frac{a+bp+ch}{(1-w)^{3/2}}\\right\\rangle.')+
  para('沿两条代数曲线配平方，分别得到下列边界积分。曲线的具体选择和角点通量计算见文末证明。','Completing a square along two algebraic curves gives two boundary integrals. The linked proof gives the curves and the corner flux calculation.')+
  block('\\mathcal L(18,2,-5)=54,\\qquad \\mathcal L(3,-19,10)=0.')+
  para('消去与 w 无关的方向，剩下的分子恰好是 31 + 60w。','Eliminate the direction independent of w to leave exactly 31 + 60w in the numerator.')+
  block('\\tfrac74(18,2,-5)-\\tfrac16(3,-19,10)=\\left(31,\\tfrac{20}3,-\\tfrac{125}{12}\\right).')+
  para('因此常数为 7 × 54 / 4 = 189/2。把积分展开，就得到开头的公式。','The constant is 7 × 54 / 4 = 189/2. Expanding the integral gives the stated series.')+
  '<div class="sources">'+ext(notes+'ten_corner_proof_zh.md',t('完整证明','Proof in Chinese'))+ext(notes+'ten_corner_series.py',t('精确核验脚本','Verification script'))+'<a href="#f/SC/SC05">'+t('看同族公式','Explore this family')+icon('arrow',16)+'</a></div>'+
  h('其他构造','Further constructions')+
  '<div class="sources">'+ext(notes+'ramanujan_1103_two_angle_proof_zh.md','Ramanujan 1103')+ext(notes+'sun_vii7_square_zh.md',t('孙智伟 VII7','Sun VII7'))+ext(notes+'circle_hour_families_zh.md',t('双圆参数族','Two-circle families'))+ext(notes+'cycles_3_6_proof_zh.md',t('循环构造','Cyclic constructions'))+'</div>';
 }
 $('#main').innerHTML='<article class="wrap prose">'+homeLink+'<div class="eyebrow"><span></span>'+(isAbout?'PI ATLAS':'METHODS')+'</div><h1>'+name+'</h1>'+body+'</article>';
}
let last='',page='';
const scrollPositions={atlas:0,sun:0,pi2:0,'pi2-quintic':0};
function route(keep=false){
 const [mode,key,id]=location.hash.slice(1).split('/');
 const y=scrollY;
 if(Object.hasOwn(scrollPositions,page)&&!keep)scrollPositions[page]=y;
 sunMode=mode==='sun';
 state=sunMode?sunState:atlasState;
 if(mode==='atlas'&&trinomialGroups.includes(key)&&!keep){
  Object.assign(state,defaults(),{q:key.toUpperCase(),m:state.m});
  scrollPositions.atlas=0;
 }
 if(mode==='atlas'&&key==='square'&&!keep){
  const search={vp:'素数赋值',quadratic:'二次无理数',paired:'合并相邻项'};
  Object.assign(state,defaults(),{q:search[id]||'高阶配平方',m:state.m});
  scrollPositions.atlas=0;
 }
 const f=catalogue().find(g=>g.id===key);
 const section=(mode==='about'||mode==='methods'||mode==='pi2')?mode:sunMode?'sun':'atlas';
 const same=last===section+'/'+key&&!!key;
 shell(section);
 if(section==='pi2'){
  page=pi2Page(key,id);
 }else if((mode==='f'||sunMode)&&f){
  detail(f,byId(f,id)||byId(f,f.pick),same);
  page='detail';
 }else if(section==='atlas'||section==='sun'){home();page=section}
 else{article(section);page=section}
 last=section+'/'+(key||'');
 window.scrollTo(0,keep?y:scrollPositions[page]||0);
}
document.addEventListener('click',e=>{
 const scope=e.target.closest('[data-section]');
 if(scope){
  state.section=scope.dataset.section;
  for(const el of $$('[data-section]'))el.setAttribute('aria-pressed',String(el===scope));
  table();return;
 }
 const cat=e.target.closest('[data-cat]');if(cat){state.cat=cat.dataset.cat;table();return}
 if(e.target.closest('[data-reset]')){
  Object.assign(state,defaults(),{m:state.m,filters:state.filters});home();$('#find').focus({preventScroll:true});return;
 }
 if(e.target.closest('#resetIn')){$('#inside').value='';$('#inside').dispatchEvent(new Event('input'))}
});
document.addEventListener('keydown',e=>{
 if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!e.altKey&&!e.target.closest('input,textarea,select')){
  const el=$('input[type=search]');if(el){e.preventDefault();el.focus();el.select()}
 }
 if(e.key==='Escape'&&page==='pi2-entry'&&!e.target.closest('input'))location.hash='pi2';
 if(e.key==='Escape'&&page==='pi2-quintic-entry'&&!e.target.closest('input'))location.hash='pi2/quintic';
 if(e.key==='Escape'&&page==='detail'&&!e.target.closest('input'))location.hash=collectionURL();
});
window.addEventListener('hashchange',()=>route());
let pending;
window.addEventListener('resize',()=>{cancelAnimationFrame(pending);pending=requestAnimationFrame(fitRows)});
if('scrollRestoration' in history)history.scrollRestoration='manual';
route();
document.fonts.ready.then(()=>{
 for(const el of $$('[data-parts]')){
  if(el.layout)el.innerHTML=math(JSON.parse(el.dataset.parts).join(''),true);
  delete el.layout;delete el.measures;
 }
 fitRows();
});
