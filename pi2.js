'use strict';

// The supplement has separate IDs, filters and totals. Repeated parameters count.
const pi2Rows = window.PI_SQUARED;
const quinticRows = window.PI_QUINTIC;
const pi2Filter = {query:'', status:'', field:'', order:'', sort:''};
const quinticFilter = {query:'', a:'', sign:'', order:'', sort:''};
const pi2IsExtra = r => r.supplement==='quintic';
const pi2Link = r => (pi2IsExtra(r)?'#pi2/quintic/':'#pi2/') + r.id;
const pi2Direction = r => '('+r.direction.slice(0,2).join(',')+','+(r.direction[2]>0?'+1':'-1')+')';
const pi2GeneratorID = r => 'V'+r.direction[0]+'_'+r.direction[1]+(r.direction[2]>0?'+':'-');
const pi2Base = r => r.q ? frac(r.q) : r.argument;
const pi2Decimal = r => (r.negative ? '−' : '') + rate(r,8);
const pi2Title = r => r.id + (r.name ? ' · ' + r.name : '');
const pi2Table = r => r.degree >= 4 || !!r.P1;
function pi2Badge(r) {
  return '<span class="pi2-badge '+(r.proved?'proved':'open')+'">'+
    (r.proved?t('已证','Proved'):t('猜想','Conjecture'))+'</span>';
}
function pi2Value(r) {
  const [a,d] = r.constant, [num,den] = a.replace(/^-/, '').split('/');
  const c = pi2IsExtra(r) ? primePowers(num) : num;
  const top = (num==='1' && d!==1 ? '' : c) + (d===1 ? '' : '\\sqrt{'+d+'}');
  return (a.startsWith('-')?'-':'')+'\\frac{'+top+'}{'+(den||'')+'\\pi^2}';
}
function pi2Parts(r) {
  const kernel = '\\frac{'+side(r.A,'A')+'}{(1)_n^5'+side(r.B,'B')+'}';
  return ['\\sum_{n=0}^{\\infty}'+kernel, pi2IsExtra(r)?'q^n':'\\left('+pi2Base(r)+'\\right)^n',
    pi2Table(r) ? 'P(n)' : '\\left('+poly(r.P)+'\\right)',
    (r.proved?'=':'\\overset{?}{=}')+pi2Value(r)];
}
function pi2Defs(r) {
  const lines = parameters(r,5);
  if (pi2IsExtra(r)) lines.unshift('q='+pi2Base(r));
  if (pi2Table(r)) lines.push('P(n)=\\sum_{j=0}^{'+r.degree+'}p_j n^j');
  return lines;
}
function pi2Tex(r) {
  const lines = [pi2Parts(r).join(''), ...pi2Defs(r)];
  if (pi2Table(r)) lines.push(...coefficients(r).map((p,i) => 'p_{'+i+'}='+p));
  return lines.map(v=>'$$\n'+v+'\n$$').join('\n\n');
}
function pi2Results(extra=false) {
  const pool = extra ? quinticRows : pi2Rows;
  const {query,status,field,order,sort,a,sign} = extra ? quinticFilter : pi2Filter;
  const words = query.trim().split(/\s+/).map(norm);
  const exactId = pool.find(r=>[r.id,r.name,r.direction && pi2GeneratorID(r)].some(s=>s&&norm(s)===norm(query)));
  const rows = pool.filter(r => {
    if (status && r.proved!==(status==='proved')) return false;
    if (field && field!==(r.q?'rational':'quadratic')) return false;
    if (order && r.order!==Number(order)) return false;
    if (a && r.direction[0]!==Number(a)) return false;
    if (sign && r.direction[2]!==Number(sign)) return false;
    if (exactId) return r===exactId;
    const keys = norm([r.id,r.name,r.order+'F'+(r.order-1),r.A,r.B,r.P,r.P1,r.q,
      r.direction && [pi2GeneratorID(r),pi2Direction(r),'五分 quintic WZ'],
      r.constant,r.qParts,pi2Base(r),(r.negative?'-':'')+r.rho,r.source,
      r.id==='AG5'?'黄金比 golden ratio':r.id==='G80'?'-1/80^3':r.id==='AG'?'(3/5)^6':''].join('|'));
    return words.every(k=>keys.includes(k));
  });
  if (sort) rows.sort((a,b)=>(sort==='fast'?1:-1)*(a.rho-b.rho));
  else if (!extra) rows.sort((a,b)=>Number(b.proved)-Number(a.proved)||a.order-b.order);
  return rows;
}
function pi2List(extra) {
  const rows = pi2Results(extra);
  $('#p2-count').textContent = rows.length+' / '+(extra?quinticRows:pi2Rows).length;
  $('#p2-export').disabled = !rows.length;
  $('#p2-rows').innerHTML = rows.map(r =>
    '<a class="p2-line" href="'+pi2Link(r)+'"><div><b>'+r.id+'</b>'+
    (r.name?'<small>'+r.name+'</small>':'')+'</div><div>'+pi2Badge(r)+'</div>'+
    '<div class="p2-order">'+math('{}_{'+r.order+'}F_{'+(r.order-1)+'}')+
    '<small>'+t(r.degree+' 次权重','Degree '+r.degree)+'</small></div>'+
    '<div class="p2-rate">'+pi2Decimal(r)+'<small>'+
    (r.q?t('有理数','Rational'):math('\\mathbb Q(\\sqrt{'+r.radicand+'})'))+'</small></div>'+
    '<div class="p2-value">'+math(extra?pi2Direction(r):'\\displaystyle '+pi2Value(r))+'</div>'+
    icon('arrow',17)+'</a>').join('') ||
      '<div class="empty">'+icon('search',22)+'<h3>'+t('没有匹配的级数','No matches')+'</h3></div>';
}
function pi2Intro() {
  const n = pi2Rows.filter(r=>r.proved).length;
  return '<section class="collection p2-intro"><div class="wrap"><div>'+
    '<div class="eyebrow"><span></span>PI ATLAS · '+t('附录','SUPPLEMENT')+'</div>'+
    '<h1>'+t('1/π² 超几何级数','Hypergeometric series for 1/π²')+'</h1>'+
    '<p>'+t('收敛比 ','The signed ratio ')+math('q')+t(' 满足 ',' satisfies ')+math('0<|q|<1')+
    t('。收录二次无理数，以及存在奇素数 ',' and is either a quadratic irrational or a rational number for which an odd prime ')+
    math('p')+t(' 使 ',' satisfies ')+math('p\\nmid v_p(q)')+t(' 的有理数。','.')+'</p></div>'+
    '<div class="overview"><strong>'+n+'</strong> '+t('已证','proved')+' <strong>'+(pi2Rows.length-n)+'</strong> '+t('猜想','conjectures')+
    ext(notes+'pi2.md',t('收录说明与核验','Sources and checks'))+'</div></div></section>'+
    '<a class="wrap p2-branch" href="#pi2/quintic">'+icon('book',18)+
    '<b>'+t('五分参数 WZ 补充族','Quintic WZ family')+'</b><span>'+
    t('另收 '+quinticRows.length+' 条已证特例，不计入原表 '+pi2Rows.length+' 条。',
      quinticRows.length+' additional proved series, counted separately from the '+pi2Rows.length+' above.')+
    '</span>'+icon('arrow',18)+'</a>';
}
function quinticIntro() {
  const old = pi2Rows.filter(r=>r.direction).sort((a,b)=>a.id.localeCompare(b.id));
  const links = old.map(r=>'<a href="'+pi2Link(r)+'">'+r.id+'</a>').join(' ');
  const proof = quinticRows[0];
  return '<section class="collection p2-intro"><div class="wrap"><div>'+
    '<a class="back" href="#pi2">'+icon('arrow',16)+t('返回 1/π² 原表','Back to the 1/π² list')+'</a>'+
    '<h1>'+t('五分参数 WZ 补充族','Quintic WZ family')+'</h1>'+
    '<p>'+t('当 ','For ')+math('1\\le a\\le 6')+
    t(' 时，共有 '+(quinticRows.length+old.length)+' 个收敛分支。其中 '+old.length+' 条已在原表列出。其余 '+quinticRows.length+' 条在这里单独收录。',
      ' there are '+(quinticRows.length+old.length)+' convergent branches. The original list includes '+old.length+' of them. The other '+quinticRows.length+' are collected here.')+
    '</p><div class="p2-related">'+t('原表条目','Original entries')+links+'</div></div>'+
    '<div class="overview"><strong>'+quinticRows.length+'</strong> '+t('已证','proved')+
    ext(proof.proofPDF,t('通式与证明 · PDF','Theorem and proof · PDF'))+
    ext(proof.proofCheck.replace('verify.py','generate.py'),t('权重生成脚本','Weight generator'))+'</div></div></section>';
}
function pi2Home(extra=false) {
  const pool = extra ? quinticRows : pi2Rows;
  const filter = extra ? quinticFilter : pi2Filter;
  const orders = [...new Set(pool.map(r=>r.order))].sort((a,b)=>a-b);
  const fields = extra ? {
    a:[['',t('全部 a 值','All values of a')],...[...new Set(pool.map(r=>r.direction[0]))].map(v=>[v,'a = '+v])],
    sign:[['',t('全部分支','Both signs')],['1','ε = +1'],['-1','ε = −1']]
  } : {
    status:[['',t('全部状态','All statuses')],['proved',t('已证','Proved')],['open',t('猜想','Conjectures')]],
    field:[['',t('全部收敛比','All ratios')],['rational',t('有理数','Rational')],['quadratic',t('二次无理数','Quadratic irrational')]]
  };
  fields.order = [['',t('全部阶数','All orders')],...orders.map(v=>[v,v+'F'+(v-1)])];
  fields.sort = [['',extra?t('按参数排列','By parameters'):t('按状态和阶数','Status and order')],
    ['fast',t('从快到慢','Fastest first')],['slow',t('从慢到快','Slowest first')]];
  document.title = (extra?t('五分参数族 · ','Quintic WZ · '):'')+'1/π² · Pi Atlas';
  $('#main').innerHTML = (extra?quinticIntro():pi2Intro())+
    '<section class="wrap p2-index'+(extra?' p2-extra':'')+'"><div class="p2-tools">'+
    search('p2-query',t('编号、参数或收敛比','ID, parameter or ratio'),filter.query)+
    Object.entries(fields).map(([key,items])=>select('p2-'+key,items,filter[key])).join('')+'</div>'+
    '<div class="p2-actions"><span id="p2-count" aria-live="polite"></span><button class="textbtn" id="p2-clear">'+t('重置','Reset')+'</button>'+
    '<button class="textbtn" id="p2-export">'+icon('download',16)+t('导出 JSON','Export JSON')+'</button></div>'+
    '<div class="p2-line labels"><div>'+t('编号','ID')+'</div><div>'+t('证明状态','Status')+'</div>'+
    '<div>'+t('超几何核','Kernel')+'</div><div>'+t('收敛比','Ratio')+' '+math('q')+'</div>'+
    '<div class="p2-value">'+(extra?math('(a,b,\\epsilon)'):t('右端','Right-hand side'))+'</div></div><div id="p2-rows"></div></section>';
  $('#p2-query').oninput=e=>{filter.query=e.target.value;pi2List(extra)};
  for (const k of Object.keys(fields)) $('#p2-'+k).onchange=e=>{filter[k]=e.target.value;pi2List(extra)};
  $('#p2-clear').onclick=()=>{for (const k of Object.keys(filter)) filter[k]='';pi2Home(extra)};
  $('#p2-export').onclick=()=>saveJSON(pi2Results(extra).map(r=>({...r,latex:pi2Tex(r)})),
    extra?'pi-atlas-pi2-quintic':'pi-atlas-pi2');
  pi2List(extra);
}

// Every reduced denominator in these lists contributes a complete set
// of coprime residues, once for each occurrence of 1/d (or 1+1/d).
function quinticDenominators(list,shift) {
  return list.split(',').map(v=>v.split('/').map(Number))
    .filter(([n,d])=>n===1+shift*d).map(([,d])=>d).sort((a,b)=>a-b);
}
function quinticPanels(r) {
  const p=r.P.split(','), v=r.P1.split(',');
  const compact=['R_d^{(s)}=\\left\\{s+k/d:1\\le k<d,\\ \\gcd(k,d)=1\\right\\}'];
  for(const [i,key] of ['A','B'].entries()){
    const ds = quinticDenominators(r[key],i);
    compact.push(key+'=\\bigsqcup_{d\\in D_'+key+'}R_d^{('+i+')}', 'D_'+key+'=('+ds.join(',')+')');
  }
  const full = parameters(r,5).map(line=>block(line)).join('');
  return '<div class="p2-groups">'+compact.map(d=>block(d)).join('')+'</div>'+
    '<details><summary>'+t('展开全部参数','Expand parameter lists')+'</summary>'+full+'</details>'+
    block('P(n)=\\sum_{j=0}^{'+r.degree+'}p_jn^j,\\qquad p_j=u_j+v_j\\sqrt5')+
    '<div class="p2-coeff p2-pairs" tabindex="0"><table><thead><tr><th>'+math('j')+
    '</th><th>'+math('u_j')+'</th><th>'+math('v_j')+'</th></tr></thead><tbody>'+
    p.map((x,j)=>'<tr><td>'+j+'</td><td>'+esc(x)+'</td><td>'+esc(v[j])+'</td></tr>').join('')+
    '</tbody></table></div>';
}
function pi2ProofLinks(r) {
  if(!r.proved) return '';
  if(!r.proofPDF) return ext(r.proof,t('证明稿','Proof'));
  const page=r.proofPDF.split('#page=')[1];
  return ext(r.proofPDF,t('证明 PDF · 第 '+page+' 页','Proof PDF · p. '+page))+
    ext(r.proof,t('证明源码 · TeX','Proof source · TeX'))+
    ext(r.proofCheck,t('精确核验','Exact checks'));
}
function pi2ProofContext(r) {
  if(r.direction) {
    const link = pi2IsExtra(r) ? ext(r.proofCheck.replace('verify.py','generate.py'),t('权重生成脚本','Weight generator')) :
      '<a href="#pi2/quintic">'+t('查看同族补充特例','See additional examples')+icon('arrow',15)+'</a>';
    return '<div class="p2-context">'+t('五分参数 WZ 证明','Quintic WZ proof')+
      ' · '+math('(a,b,\\epsilon)='+pi2Direction(r))+
      (pi2IsExtra(r)?'':' · <code>'+pi2GeneratorID(r)+'</code>')+link+'</div>';
  }
  const degree=({N15:[4,-2],C:[4,2],N18:[5,2],D:[5,-2]})[r.id];
  if(!degree) return '';
  return '<div class="p2-context">'+t('球面映射度证明','Sphere degree proof')+
    ' · '+math('S^'+degree[0]+',\\quad d='+degree[1])+'</div>';
}
function pi2Entry(r) {
  const parts = pi2Parts(r), tex = pi2Tex(r);
  const extra = pi2IsExtra(r);
  const mate = (extra?quinticRows:pi2Rows).find(a=>a.id===r.id.slice(0,-1)+(r.id.endsWith('+')?'-':'+') && /[+-]$/.test(r.id));
  const stats = [
    [t('收敛比','Ratio')+' '+math('q'),math('\\displaystyle '+pi2Base(r))+' <small>≈ '+pi2Decimal(r)+'</small>'],
    [r.q?t('奇素数赋值','Odd prime valuation'):t('二次数域','Quadratic field'),
      r.q?r.vp.map(([p,v])=>math('v_{'+p+'}(q)='+v)).join(', '):math('\\mathbb Q(\\sqrt{'+r.radicand+'})')],
    [t('每项位数','Digits / term'),fixed(speed(r),6)],
    [t('阶数','Order'),r.order],[t('权重次数','Degree'),r.degree]
  ];
  const table = !extra && pi2Table(r)?'<div class="p2-coeff" tabindex="0"><table><thead><tr><th>'+math('j')+'</th><th>'+
    math('p_j')+'</th></tr></thead><tbody>'+coefficients(r).map((p,j)=>'<tr><td>'+j+'</td><td>'+
    math(p)+'</td></tr>').join('')+'</tbody></table></div>':'';
  const panels = extra ? quinticPanels(r) : pi2Defs(r).map(d=>block(d)).join('')+table;
  const source = r.source?ext(r.source,r.id==='G2401'?t('另一证明','Independent proof'):t('文献','Reference')):'';
  document.title = pi2Title(r)+' · 1/π² · Pi Atlas';
  $('#main').innerHTML = '<article class="wrap p2-entry'+(extra?' p2-extra':'')+'"><div class="p2-actions">'+
    '<a href="'+(extra?'#pi2/quintic':'#pi2')+'" class="back">'+icon('arrow',17)+
    (extra?t('返回五分参数族','Back to quintic family'):t('返回 1/π² 附录','Back to 1/π²'))+'</a>'+
    (mate?'<a class="textbtn" href="'+pi2Link(mate)+'">'+t('共轭分支','Conjugate')+' '+mate.id+icon('arrow',16)+'</a>':'')+
    '</div><h1>'+pi2Title(r)+' '+pi2Badge(r)+'</h1><div class="summary">'+
    stats.map(([label,v])=>'<div><small>'+label+'</small><span>'+v+'</span></div>').join('')+
    '</div><div class="formula"><div class="fbar"><strong>'+math('{}_{'+r.order+'}F_{'+(r.order-1)+'}')+'</strong>'+
    '<div><button class="textbtn" id="copy">'+icon('copy',16)+t('复制 LaTeX','Copy LaTeX')+'</button>'+
    '<button id="link" aria-label="'+t('复制链接','Copy link')+'">'+icon('link',17)+'</button></div></div>'+
    '<div class="equation primary" tabindex="0" data-parts="'+esc(JSON.stringify(parts))+'">'+math(parts.join(''),true)+'</div></div>'+
    pi2ProofContext(r)+'<div class="sources">'+icon('book',17)+pi2ProofLinks(r)+source+
    ext(notes+'pi2.md',t('数据来源与记号','Sources and notation'))+
    ext(repo+'/blob/main/tests/check_pi2.py',t('数值核验','Numerical check'))+'</div>'+
    (r.proved?'':'<p class="caption">'+t('等号仍为猜想。已做高精度求和及尾项估计。','Conjecture. The sum has been checked numerically with a tail bound.')+'</p>')+
    (panels?'<section class="params"><h3>'+t('参数与权重','Parameters and weight')+'</h3>'+
      (r.order>6?'<p class="caption">'+t('乘积中的参数按重数计。','Products include repeated parameters.')+'</p>':'')+panels+'</section>':'')+
    '<details><summary>LaTeX</summary><pre>'+esc(tex)+'</pre></details></article>';
  $('#copy').onclick=()=>copy(tex);
  $('#link').onclick=()=>copy(location.href);
  fitRows();
}

function pi2Page(key,id) {
  const extra=key==='quintic';
  const row=extra?quinticRows.find(r=>r.id===id||!!r.name&&r.name===id):pi2Rows.find(r=>r.id===key);
  if (row) {pi2Entry(row);return extra?'pi2-quintic-entry':'pi2-entry'}
  pi2Home(extra);
  return extra?'pi2-quintic':'pi2';
}
