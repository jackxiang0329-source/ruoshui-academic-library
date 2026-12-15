import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<400||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment")}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function fact(n){let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p}
 function qp(n,Q){let a=1n,b=1n;for(let j=1;j<=n;j++){const v=Q**BigInt(j);a*=v-1n;b*=v}return[a,b]}
 function ct(a,Q,sym){let P=new Map([[a.map(()=>0).join(","),1n]]),den=1n;const n=a.length;
  function fac(i,j,k){const v=Q**BigInt(k),M=new Map();function add(key,x){M.set(key,(M.get(key)||0n)+x)}for(const [key,x] of P){add(key,x*v);let e=key.split(",").map(Number);e[i]++;e[j]--;add(e.join(","),-x)}P=new Map([...M].filter(x=>x[1]!==0n));den*=v}
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){for(let k=0;k<a[i];k++)fac(i,j,k);for(let k=0;k<a[j];k++)fac(j,i,k+(sym?0:1))}
  return[P.get(a.map(()=>0).join(","))||0n,den]}
 function eq(g,a,b){if(a[0]*b[1]!==a[1]*b[0])throw Error(g+" exact mismatch");exact++;count(g)}
 for(const Q of [2n,3n])for(let a=0;a<=3;a++)for(let b=0;b<=3;b++)for(let c=0;c<=3;c++){
  const arr=[a,b,c],r=qp(a+b+c,Q);for(const k of arr){const v=qp(k,Q);r[0]*=v[1];r[1]*=v[0]}eq("I382 exact q-Dyson",ct(arr,Q,false),r)
 }
 for(const Q of [2n,3n])for(let n=1;n<=4;n++)for(let k=1;k<=3;k++){
  const arr=Array(n).fill(k),r=qp(n*k,Q),v=qp(k,Q);r[0]*=v[1]**BigInt(n)*fact(n);r[1]*=v[0]**BigInt(n);
  const t=Q**BigInt(k);for(let j=1;j<=n;j++){r[0]*=(t-1n)*t**BigInt(j-1);r[1]*=t**BigInt(j)-1n}
  eq("I383 exact symmetric CT",ct(arr,Q,true),r)
 }
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function I0(x){let s=1,v=1;for(let n=1;n<400;n++){v*=x*x/(4*n*n);s+=v;if(v<1e-16*s)break}return s}
 function K0(x){return simp(u=>Math.exp(-x*Math.cosh(u)),0,Math.max(8,Math.log(80/x)),512)}
 for(const a of [.2,.5,1,1.5,1.8]){
  const v=simp(u=>{const x=Math.exp(u);return x*x*I0(a*x)*K0(x)**2},-32,5,8192);
  check("I386 direct triple Bessel",v,2*Math.asin(a/2)/(a*Math.sqrt(4-a*a)))
 }
 for(const R of [1.1,1.25,Math.SQRT2,1.5,2,3,5])for(const r of [.5,1,2]){
  const A=R*r;check("I393 Willmore",Math.PI/(2*r)*simp(u=>(A+2*r*Math.cos(u))**2/(A+r*Math.cos(u)),0,2*Math.PI),Math.PI**2*A*A/(r*Math.sqrt(A*A-r*r)))
 }
 for(const d of [3,4,5,8,12]){
  const b=d-1,R=2*Math.sqrt(b),w=t=>d*R*R*Math.sin(t)**2/(2*Math.PI*(d*d-R*R*Math.cos(t)**2));
  check("I397 Kesten-McKay mass",simp(w,0,Math.PI),1);
  for(const z of [R+.1,R+1,d,d+1,2*d]){
   check("I397 Kesten-McKay resolvent",simp(t=>w(t)/(z-R*Math.cos(t)),0,Math.PI),2*b/((d-2)*z+d*Math.sqrt(z*z-4*b)))
  }
 }
 for(const A of [.25,.5,1,2,5])for(const z of [A+.1,A+.5,A+1,2*A]){
  check("I396 arcsine transform",simp(t=>1/(z-A*Math.cos(t)),0,Math.PI)/Math.PI,1/Math.sqrt(z*z-A*A))
 }
 for(const R of [.5,1,2,4])for(const a of [0,.1,.4,.8,1,1.2,2].map(v=>v*R)){
  const f=r=>r===0?0:r*Math.log(Math.max(a,r)),lhs=2/(R*R)*(a>0&&a<R?simp(f,0,a)+simp(f,a,R):simp(f,0,R));
  const rhs=a<=R?Math.log(R)-.5+a*a/(2*R*R):Math.log(a);check("I400 disk log potential",lhs,rhs)
 }
 // Asymptotic estimate check, kept separate from equality error.
 let maxHeatRatio=0,heatCases=0;
 for(const t of [.1,.05,.02,.01,.005,.002,.001]){
  let h=0;for(let l=0;l<=Math.ceil(10/Math.sqrt(t));l++)h+=(2*l+1)*Math.exp(-t*l*(l+1));
  const e=Math.abs(h-1/t-1/3)/t;if(e>.1)throw Error("I391 asymptotic check "+e);maxHeatRatio=Math.max(maxHeatRatio,e);heatCases++;count("I391 heat asymptotic bound")
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr,heatCases,maxHeatRatio}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
