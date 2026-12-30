'use strict';

// Here q describes the full summand, including its finite-sum coefficient.
const finiteD = 'D_n(X)=\\sum_{k=0}^n 2^{10(n-k)}\\binom{2k}{k}^5[t^n]X(t)^k';
const finiteB = [finiteD,'B_n=D_n(X),\\qquad X(t)=1-(1-t-210t^2)^2'];
const finiteRows = [
  {
    id:'FS1', title:['二项式变换','Binomial transform'],
    parts:['\\sum_{n=2}^{\\infty}\\frac{A_n}{768^n}', 'n(n-1)^2', '=-\\frac{9}{2\\pi^2}'],
    defs:['A_n=\\sum_{k=0}^n(-256)^{n-k}\\binom nk\\binom{3k}n\\binom{2k}{k}^4'],
    ratio:'\\frac13'
  },
  {
    id:'FS2', title:['切比雪夫变换','Chebyshev transform'],
    parts:['\\sum_{n=2}^{\\infty}D_n(X)\\left(\\frac{\\sin^2\\lambda}{2^{10}}\\right)^n',
      'n(n-1)\\left(n-\\frac{1+3\\tan^2\\lambda}{2}\\right)', '=-\\frac{m^3\\tan^3\\lambda}{\\pi^2}'],
    defs:[finiteD,'m\\in\\mathbb Z,\\quad m\\ge2,\\quad\\lambda=\\frac{\\pi}{2m}',
      'X(t)=\\frac{1-T_m(1-2t)}2,\\quad T_m(\\cos x)=\\cos(mx)'],
    ratio:'\\frac{1}{2+2\\cos(\\pi/m)}'
  },
  {
    id:'FS3', title:['同一整数列的正比值','Shared coefficients, positive ratio'],
    parts:['\\sum_{n=2}^{\\infty}\\frac{B_n}{(2^{10}\\cdot 3\\cdot 5)^n}', 'n(n-1)(29n-142)',
      '=-\\frac{8\\cdot29^4}{15^3\\pi^2}'],
    defs:finiteB, ratio:'\\frac7{10}'
  },
  {
    id:'FS4', title:['同一整数列的负比值','Shared coefficients, negative ratio'],
    parts:['\\sum_{n=2}^{\\infty}\\frac{B_n}{(-2^{11}\\cdot 7)^n}', 'n(n-1)(29n-148)',
      '=-\\frac{8\\cdot29^4}{14^3\\pi^2}'],
    defs:finiteB, ratio:'-\\frac34'
  }
];

function finiteTex(r) {
  return [r.parts.join(''),...r.defs,'q='+r.ratio].map(x=>'$$\n'+x+'\n$$').join('\n\n');
}

function pi2FinitePage(id) {
  const selected=finiteRows.find(r=>r.id===id);
  const items=selected?[selected]:finiteRows;
  const proof=pi2Manuscripts+'finite_pullbacks_zh.md';
  const proofCheck=pi2Manuscripts+'verify_finite_pullbacks.py';
  const title=t('有限和系数的 1/π² 级数','Series for 1/π² with finite-sum coefficients');
  const back=selected?'<a class="back" href="#pi2/finite">'+icon('arrow',16)+t('返回有限和公式','Back to finite sums')+'</a>':pi2Back();
  document.title=(selected?selected.id+' · ':'')+title+' · Pi Atlas';
  $('#main').innerHTML='<section class="collection p2-intro"><div class="wrap"><div>'+back+
    '<h1>'+title+'</h1><p>'+t('这里的 ','Here ')+math('q')+
    t(' 是完整通项的相邻项比值极限，包含有限和系数的增长。FS2 按一个参数族计。FS3 和 FS4 的系数相同，求值点不同。',
      ' is the limiting ratio of consecutive terms, including the growth of the coefficients. FS2 counts as one family. FS3 and FS4 evaluate the same coefficient sequence at two arguments.')+
    '</p></div><div class="overview"><strong>'+items.length+'</strong> '+t('已证','proved')+
    ext(proof,t('四式的证明','Proofs'))+ext(proofCheck,t('核验程序','Checks'))+'</div></div></section>'+
    '<section class="wrap p2-index p2-finite"><div class="p2-actions"><span>'+t('本组单独计数','Counted separately')+
    '</span><button class="textbtn" id="p2-export">'+icon('download',16)+t('导出 JSON','Export JSON')+'</button></div>'+
    items.map(r=>'<article><div class="formula"><div class="fbar">'+
      '<a href="'+pi2Link({...r,supplement:'finite'})+'"><strong>'+r.id+' · '+t(...r.title)+'</strong></a>'+
      '<div><button class="textbtn" data-copy="'+r.id+'">'+icon('copy',16)+t('复制 LaTeX','Copy LaTeX')+'</button>'+
      '<button data-link="'+r.id+'" aria-label="'+t('复制链接','Copy link')+'">'+icon('link',17)+'</button></div></div>'+
      '<div class="equation primary" tabindex="0" data-parts="'+esc(JSON.stringify(r.parts))+'">'+math(r.parts.join(''),true)+'</div></div>'+
      '<div class="params">'+r.defs.map(d=>block(d)).join('')+block('q='+r.ratio)+'</div></article>').join('')+'</section>';
  for(const r of items) {
    $('[data-copy="'+r.id+'"]').onclick=()=>copy(finiteTex(r));
    $('[data-link="'+r.id+'"]').onclick=()=>copy(new URL('#pi2/finite/'+r.id,location.href).href);
  }
  $('#p2-export').onclick=()=>saveJSON(items.map(r=>({...r,proved:true,proof,proofCheck,
    supplement:'finite',latex:finiteTex(r)})), 'pi-atlas-pi2-finite');
  fitRows();
  return selected?'pi2-finite-entry':'pi2-finite';
}
