'use strict';

// The supplement has separate IDs, filters and totals. Repeated parameters count.
const pi2Rows = window.PI_SQUARED;
const pi2Filter = {query:'', status:'', field:'', order:'', sort:''};
const pi2Link = r => '#pi2/' + r.id;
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
  const top = (num==='1' && d!==1 ? '' : num) + (d===1 ? '' : '\\sqrt{'+d+'}');
  return (a.startsWith('-')?'-':'')+'\\frac{'+top+'}{'+(den||'')+'\\pi^2}';
}
function pi2Parts(r) {
  const kernel = '\\frac{'+side(r.A,'A')+'}{(1)_n^5'+side(r.B,'B')+'}';
  return ['\\sum_{n=0}^{\\infty}'+kernel, '\\left('+pi2Base(r)+'\\right)^n',
    pi2Table(r) ? 'P(n)' : '\\left('+poly(r.P)+'\\right)',
    (r.proved?'=':'\\overset{?}{=}')+pi2Value(r)];
}
function pi2Defs(r) {
  const lines = parameters(r,5);
  if (pi2Table(r)) lines.push('P(n)=\\sum_{j=0}^{'+r.degree+'}p_j n^j');
  return lines;
}
function pi2Tex(r) {
  const lines = [pi2Parts(r).join(''), ...pi2Defs(r)];
  if (pi2Table(r)) lines.push(...coefficients(r).map((p,i) => 'p_{'+i+'}='+p));
  return lines.map(v=>'$$\n'+v+'\n$$').join('\n\n');
}
function pi2Results() {
  const {query,status,field,order,sort} = pi2Filter;
  const words = query.trim().split(/\s+/).map(norm);
  const exactId = pi2Rows.find(r=>norm(r.id)===norm(query));
  const rows = pi2Rows.filter(r => {
    if (status && r.proved!==(status==='proved')) return false;
    if (field && field!==(r.q?'rational':'quadratic')) return false;
    if (order && r.order!==Number(order)) return false;
    if (exactId) return r===exactId;
    const keys = norm([r.id,r.name,r.order+'F'+(r.order-1),r.A,r.B,r.P,r.P1,r.q,
      r.constant,r.qParts,pi2Base(r),(r.negative?'-':'')+r.rho,r.source,
      r.id==='AG5'?'黄金比 golden ratio':r.id==='G80'?'-1/80^3':r.id==='AG'?'(3/5)^6':''].join('|'));
    return words.every(k=>keys.includes(k));
  });
  if (sort) rows.sort((a,b)=>(sort==='fast'?1:-1)*(a.rho-b.rho));
  return rows;
}
function pi2List() {
  const rows = pi2Results();
  $('#p2-count').textContent = rows.length+' / '+pi2Rows.length;
  $('#p2-export').disabled = !rows.length;
  $('#p2-rows').innerHTML = rows.map(r =>
    '<a class="p2-line" href="'+pi2Link(r)+'"><div><b>'+r.id+'</b>'+
    (r.name?'<small>'+r.name+'</small>':'')+'</div><div>'+pi2Badge(r)+'</div>'+
    '<div class="p2-order">'+math('{}_{'+r.order+'}F_{'+(r.order-1)+'}')+
    '<small>'+t(r.degree+' 次权重','Degree '+r.degree)+'</small></div>'+
    '<div class="p2-rate">'+pi2Decimal(r)+'<small>'+
    (r.q?t('有理数','Rational'):math('\\mathbb Q(\\sqrt{'+r.radicand+'})'))+'</small></div>'+
    '<div class="p2-value">'+math('\\displaystyle '+pi2Value(r))+'</div>'+
    icon('arrow',17)+'</a>').join('') ||
      '<div class="empty">'+icon('search',22)+'<h3>'+t('没有匹配的级数','No matches')+'</h3></div>';
}
function pi2Home() {
  const n = pi2Rows.filter(r=>r.proved).length;
  const orders = [...new Set(pi2Rows.map(r=>r.order))].sort((a,b)=>a-b);
  const fields = {
    status:[['',t('全部状态','All statuses')],['proved',t('已证','Proved')],['open',t('猜想','Conjectures')]],
    field:[['',t('全部收敛比','All ratios')],['rational',t('有理数','Rational')],['quadratic',t('二次无理数','Quadratic irrational')]],
    order:[['',t('全部阶数','All orders')],...orders.map(v=>[v,v+'F'+(v-1)])],
    sort:[['',t('按状态和阶数','Status and order')],['fast',t('从快到慢','Fastest first')],['slow',t('从慢到快','Slowest first')]]
  };
  document.title = '1/π² · Pi Atlas';
  $('#main').innerHTML = '<section class="collection p2-intro"><div class="wrap"><div>'+
    '<div class="eyebrow"><span></span>PI ATLAS · '+t('附录','SUPPLEMENT')+'</div>'+
    '<h1>'+t('1/π² 超几何级数','Hypergeometric series for 1/π²')+'</h1>'+
    '<p>'+t('收敛比 ','The signed ratio ')+math('q')+t(' 满足 ',' satisfies ')+math('0<|q|<1')+
    t('。收录二次无理数，以及存在奇素数 ',' and is either a quadratic irrational or a rational number for which an odd prime ')+
    math('p')+t(' 使 ',' satisfies ')+math('p\\nmid v_p(q)')+t(' 的有理数。','.')+'</p></div>'+
    '<div class="overview"><strong>'+n+'</strong> '+t('已证','proved')+' <strong>'+(pi2Rows.length-n)+'</strong> '+t('猜想','conjectures')+
    '<a href="'+notes+'pi2.md" target="_blank" rel="noopener">'+t('收录说明与核验','Sources and checks')+icon('north',15)+'</a></div></div></section>'+
    '<section class="wrap p2-index"><div class="p2-tools">'+
    search('p2-query',t('编号、参数或收敛比','ID, parameter or ratio'),pi2Filter.query)+
    Object.entries(fields).map(([key,items])=>select('p2-'+key,items,pi2Filter[key])).join('')+'</div>'+
    '<div class="p2-actions"><span id="p2-count" aria-live="polite"></span><button class="textbtn" id="p2-clear">'+t('重置','Reset')+'</button>'+
    '<button class="textbtn" id="p2-export">'+icon('download',16)+t('导出 JSON','Export JSON')+'</button></div>'+
    '<div class="p2-line labels"><div>'+t('编号','ID')+'</div><div>'+t('证明状态','Status')+'</div>'+
    '<div>'+t('超几何核','Kernel')+'</div><div>'+t('收敛比','Ratio')+' '+math('q')+'</div>'+
    '<div class="p2-value">'+t('右端','Right-hand side')+'</div></div><div id="p2-rows"></div></section>';
  $('#p2-query').oninput=e=>{pi2Filter.query=e.target.value;pi2List()};
  for (const k of Object.keys(fields)) $('#p2-'+k).onchange=e=>{pi2Filter[k]=e.target.value;pi2List()};
  $('#p2-clear').onclick=()=>{for (const k of Object.keys(pi2Filter)) pi2Filter[k]='';pi2Home()};
  $('#p2-export').onclick=()=>saveJSON(pi2Results().map(r=>({...r,latex:pi2Tex(r)})), 'pi-atlas-pi2');
  pi2List();
}

function pi2Entry(r) {
  const parts = pi2Parts(r), tex = pi2Tex(r);
  const mate = pi2Rows.find(a=>a.id===r.id.slice(0,-1)+(r.id.endsWith('+')?'-':'+') && /[+-]$/.test(r.id));
  const stats = [
    [t('收敛比','Ratio')+' '+math('q'),math('\\displaystyle '+pi2Base(r))+' <small>≈ '+pi2Decimal(r)+'</small>'],
    [r.q?t('奇素数赋值','Odd prime valuation'):t('二次数域','Quadratic field'),
      r.q?r.vp.map(([p,v])=>math('v_{'+p+'}(q)='+v)).join(', '):math('\\mathbb Q(\\sqrt{'+r.radicand+'})')],
    [t('每项位数','Digits / term'),fixed(speed(r),6)],
    [t('阶数','Order'),r.order],[t('权重次数','Degree'),r.degree]
  ];
  const table = pi2Table(r)?'<div class="p2-coeff" tabindex="0"><table><thead><tr><th>'+math('j')+'</th><th>'+
    math('p_j')+'</th></tr></thead><tbody>'+coefficients(r).map((p,j)=>'<tr><td>'+j+'</td><td>'+
    math(p)+'</td></tr>').join('')+'</tbody></table></div>':'';
  const panels = pi2Defs(r).map(d=>block(d)).join('')+table;
  const source = r.source?ext(r.source,r.id==='G2401'?t('另一证明','Independent proof'):t('文献','Reference')):'';
  document.title = pi2Title(r)+' · 1/π² · Pi Atlas';
  $('#main').innerHTML = '<article class="wrap p2-entry"><div class="p2-actions">'+
    '<a href="#pi2" class="back">'+icon('arrow',17)+t('返回 1/π² 附录','Back to 1/π²')+'</a>'+
    (mate?'<a class="textbtn" href="'+pi2Link(mate)+'">'+t('共轭分支','Conjugate')+' '+mate.id+icon('arrow',16)+'</a>':'')+
    '</div><h1>'+pi2Title(r)+' '+pi2Badge(r)+'</h1><div class="summary">'+
    stats.map(([label,v])=>'<div><small>'+label+'</small><span>'+v+'</span></div>').join('')+
    '</div><div class="formula"><div class="fbar"><strong>'+math('{}_{'+r.order+'}F_{'+(r.order-1)+'}')+'</strong>'+
    '<div><button class="textbtn" id="copy">'+icon('copy',16)+t('复制 LaTeX','Copy LaTeX')+'</button>'+
    '<button id="link" aria-label="'+t('复制链接','Copy link')+'">'+icon('link',17)+'</button></div></div>'+
    '<div class="equation primary" tabindex="0" data-parts="'+esc(JSON.stringify(parts))+'">'+math(parts.join(''),true)+'</div></div>'+
    '<div class="sources">'+icon('book',17)+(r.proved?ext(r.proof,t('证明稿','Proof')):'')+source+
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

function pi2Page(key) {
  const row = pi2Rows.find(r=>r.id===key);
  if (row) {pi2Entry(row);return 'pi2-entry'}
  pi2Home();
  return 'pi2';
}
