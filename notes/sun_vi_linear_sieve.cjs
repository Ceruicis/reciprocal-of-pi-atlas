'use strict'
// Heuristic filter for the linear-weight problem, not a necessity test.
// Examples: node sun_vi_linear_sieve.cjs 0 890  or  node sun_vi_linear_sieve.cjs 1 700
// 0: b=(1-u)/2, c=(1+u)^2/16, z=(1-v)/(u*(u+v)).
// 1: b=u, c=(u^2-1)/4, z=v.
// ms: trial imaginary quadratic fields Q(sqrt(-m)), indexed by a signed 32-bit mask.
// At good primes test H=sum T_n^3 z^n (n=0..p-1) against the trial traces.
// Exclude H=0 with theta H nonzero at unramified primes. Skip singular reductions.
// These choices can miss identities. No conclusion of nonexistence is intended.
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a)
const ms=[1,2,3,5,6,7,10,11,13,15,19,22,30,35,37,42,43,51,58,67,70,78,91,102,115,123,130,163,177,187,210,235]
const ps=[179,181,191,193,197,199,211,167,173,157,163,139,149,151,131,137,113,127,101,103,107,109,89,97,79,83,71,73,67,61,53,59]
const mod=(v,p)=>(v%p+p)%p
const sqfr=(n)=>{for(let k=2;k*k<=n;k++)while(n%(k*k)===0)n/=k*k;return n}
const neg=Number(process.argv[2]||0),N=Number(process.argv[3]||100),V=Number(process.argv[4]||N);
function setup(p,neg){
 let inv=Array(p).fill(0),leg=Array(p).fill(-1);leg[0]=0;inv[1]=1
 for(let k=1;k<p;k++){if(k>1)inv[k]=(p-Math.floor(p/k)*inv[p%k])%p;leg[k*k%p]=1}
 let allowed=new Int32Array(p),ram=0
 for(let j=0;j<ms.length;j++){
  const l=leg[mod(-ms[j],p)]
  if(l===0)ram|=1<<j;
  else if(l===-1)allowed[0]|=1<<j
 }
 for(let T=1;T<2*p;T++) {
  let idx=ms.indexOf(sqfr(4*p*p-T*T))
  if(idx>=0){allowed[T%p]|=1<<idx;allowed[mod(-T,p)]|=1<<idx}
 }
 const tab=new Int32Array((p+1)*(p+1)).fill(-1)
 let arr=[],der=[];
 for(let u=1;u<p;u++){
  if(u===1||u===p-1)continue
  let b=neg?u:mod((1-u)*inv[2],p),delta=neg?1:p-u
  let v0=0,v1=1
  for(let n=0;n<p;n++){
   arr[n]=(v1**3)%p;der[n]=(arr[n]*n)%p
   let v2=mod(((2*n+1)*b*v1-n*delta*v0)*inv[n+1],p)
   v0=v1;v1=v2
  }
  for(let t=1;t<p;t++){
   let w=t
   if(!neg){
    if(t===1||(u+t)%p===0)continue
    w=mod((1-t)*inv[(u*(u+t))%p],p)
    if(w===1||(1+u*w)%p===0||(1-u*u*w)%p===0||(1+u*u*u*w)%p===0)continue
   }else if((1-2*u*w+w*w)%p===0||(1-2*(4*u**3-3*u)*w+w*w)%p===0)continue
   let x=0,y=0
   for(let j=p-1;j>=0;j--){x=(x*w+arr[j])%p;y=(y*w+der[j])%p}
   tab[u*(p+1)+t]=ram|((!x&&y)?0:allowed[x])
  }
 }
 return {p,inv,tab}
}
function key(T,a,b){return b%T.p===0?T.p:mod(a*T.inv[b%T.p],T.p)}
function trymask(m,u,v){let {p,tab}=m;return tab[(p+1)*key(m,...u)+key(m,...v)]}
// A signature is the set of fields surviving at every tested prime.
const tables=ps.map(p=>setup(p,neg));
if(!neg)for(const [u,v,cm] of [[[3,8],[3,4],3],[[16,5],[4,5],15],[[63,32],[9,16],7]]){
 let bad=tables.filter(t=>!(trymask(t,u,v)&(1<<ms.indexOf(cm))))
 console.log('control',u,v,bad.map(x=>x.p))
}
let U=[],VV=[]
for(let b=1;b<=N;b++)for(let a=neg?1-b:-N;a<=(neg?b-1:N);a++)if(a&&a!==b&&a!==-b&&gcd(a,b)===1)U.push([a,b])
for(let d=2;d<=V;d++)for(let c=1;c<d;c++)if(gcd(c,d)===1)VV.push([c,d])
console.log('sizes',U.length,VV.length,'total',U.length*VV.length)

const T=Date.now(),R=Math.ceil(VV.length/32),r0=Uint32Array.from(VV.map(e=>e[0])),r1=Uint32Array.from(VV.map(e=>e[1]));
let vv=tables.map(t=>Uint8Array.from(r0.map((e,i)=>key(t,e,r1[i]))));
// Use bitsets for a quick first screen at seven primes.
let big=[]
for(let i=0;i<7;i++){
 let t=tables[i], w=vv[i],kd=new Int32Array(R*(t.p+1))
 for(let a=0;a<=t.p;a++){
  let j0=(t.p+1)*a
  for(let j=0;j<R;j++){
   let bits=0
   for(let k=j*32;k<j*32+32;k++)if(t.tab[j0+w[k]])bits|=1<<(k&31)
   kd[a*R+j]=bits
  }
 }
 big.push(kd)
}
console.log('ready',(Date.now()-T)*.001)
let pass=0,hits=[]
function core(){
const [t0,t1,t2,t3,t4,t5,t6]=big;
let tab=tables.map(e=>e.tab),ofs=new Uint32Array(tables.length)
for(const [a,b] of U){
 for(let j=0;j<tables.length;j++)ofs[j]=key(tables[j],a,b)
 const a0=R*ofs[0],a1=R*ofs[1],a2=R*ofs[2],a3=R*ofs[3],a4=R*ofs[4],a5=R*ofs[5],a6=R*ofs[6]
 for(let j=0;j<tables.length;j++)ofs[j]*=tables[j].p+1
 for(let j=0;j<R;j++){
  let w=t0[a0+j]&t1[a1+j]&t2[a2+j]&t3[a3+j]&t4[a4+j]&t5[a5+j]&t6[a6+j]
  for(;w;w&=w-1){
    let i=(j<<5)+31-Math.clz32(w&-w),m=-1
    for(let t=0;m&&t<tables.length;t++)m&=tab[t][ofs[t]+vv[t][i]]
    if(!m)continue
    pass++
    let c=r0[i],d=r1[i],u=a/b,v=c/d
    let x=neg?v:(1-v)/(u*(u+v))
    let rho=neg?v:Math.max(1,Math.abs(u)**3)*Math.abs(x)
    if(!(rho<1-1e-10&&rho>0))continue
    let out=[a,b,c,d,ms.filter((s,i)=>m&(1<<i)),rho]
    if(hits.length<20)console.log(JSON.stringify(out))
    hits.push(out)
  }
 }
}
}
core()
console.log('pass',pass,'results',hits.length,'sec',(Date.now()-T)*.001)
console.log(JSON.stringify(hits))
