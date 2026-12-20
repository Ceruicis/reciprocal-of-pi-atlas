'use strict';
function poly(P){
 return P.split(',').map((v,i)=>[v,i]).reverse().filter(([v])=>v!=='0').map(([v,i],j)=>{
  let c=v.replace(/^-/,'');return (v[0]==='-'?'-':(j?'+':''))+(c==='1'&&i?'':c)+(i?'n'+(i>1?'^{'+i+'}':''):'');
 }).join('');
}
function frac(n){let [a,b]=n.split('/');return b?(a.startsWith('-')?'-':'')+'\\frac{'+a.replace('-','')+'}{'+b+'}':n}
function param(s){let a=s.split(','),parts=[];
 for(let i=0;i<a.length;){let j=i+1;while(j<a.length&&a[i]===a[j])j++;
 if(j-i===1&&parts.length&&parts.at(-1)[1]===1) parts.at(-1)[0]+=','+a[i];
 else parts.push([a[i],j-i]);i=j}
 return parts.map(([v,k])=>'('+v+')_n'+(k===1?'':'^{'+k+'}')).join('');
}
function formula(f,r){
 if(!r.A)return r.eq||f.formula;
 const q='\\left('+frac(r.q)+'\\right)^n';
 const rhs='=\\frac{'+r.C+'}{\\pi}';
 if(r.order>9)return '\\sum_{n=0}^\\infty\\frac{(A)_n}{(1)_n^3(B)_n}q^nP(n)=\\frac C\\pi';
 const p=r.degree>=4?'P(n)':'\\left('+poly(r.P)+'\\right)';
 return '\\sum_{n=0}^{\\infty}\\frac{'+param(r.A)+'}{(1)_n^3'+param(r.B)+'}'+q+p+rhs;
}
function defs(f,r){
 let out=[...f.defs,...(r.defs||[])];
 if(r.A&&r.order>9){
  out.push('q='+frac(r.q),'C='+r.C);
  for(const key of ['A','B']){
   const vals=r[key].split(','), pieces=[];
   while(vals.length)pieces.push(vals.splice(0,9).join(','));
   out.push(key+'=\\big(\\begin{gathered}'+pieces.join(',\\\\')+'\\end{gathered}\\big)');
  }
  out.push('P(n)=\\sum_{j=0}^{'+r.degree+'}p_jn^j');
 }else if(r.A&&r.degree>=4)out.push('P(n)='+poly(r.P));
 return out;
}
function texText(f,r){
 let lines=[formula(f,r),...defs(f,r)];
 if(r.A&&r.order>9)lines.push(...r.P.split(',').map((a,j)=>'p_{'+j+'}='+a));
 return lines.map(a=>'$$\n'+a+'\n$$').join('\n\n');
}

if(typeof module!=='undefined')module.exports={formula,defs,texText};
