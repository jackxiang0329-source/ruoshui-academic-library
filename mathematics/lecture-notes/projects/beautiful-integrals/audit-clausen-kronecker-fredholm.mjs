import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]);if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<452||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||(main.match(/\\Source\{/g)||[]).length!==ids.length)throw Error("structure");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1n){const g=gcd(a,b);return[a/g,b/g]}
 function add(a,b){return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
 function mul(a,b){return rat(a[0]*b[0],a[1]*b[1])}
 function div(a,b){return rat(a[0]*b[1],a[1]*b[0])}
 function poch(a,n){let p=[1n,1n];for(let j=0;j<n;j++)p=mul(p,add(a,[BigInt(j),1n]));return p}
 function fact(n){let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return[p,1n]}
 function eq(g,a,b){if(a[0]*b[1]!==b[0]*a[1])throw Error(g+" exact mismatch");exact++;count(g)}
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(let n=0;n<=12;n++){
  const A=rat(BigInt(a)),B=rat(BigInt(b)),C=rat(BigInt(2*a+2*b+1),2n);
  function coef(j){return div(mul(poch(A,j),poch(B,j)),mul(poch(C,j),fact(j)))}
  let lhs=[0n,1n];for(let j=0;j<=n;j++)lhs=add(lhs,mul(coef(j),coef(n-j)));
  const rhs=div(mul(mul(poch(rat(BigInt(2*a)),n),poch(rat(BigInt(2*b)),n)),poch(rat(BigInt(a+b)),n)),mul(mul(poch(C,n),poch(rat(BigInt(2*a+2*b)),n)),fact(n)));
  eq("I440 exact Clausen coefficients",lhs,rhs);
  let u=[0n,1n];for(let j=0;j<=n;j++)u=add(u,div([1n,1n],mul(mul(fact(j),fact(n-j)),mul(poch(A,j),poch(B,n-j)))));
  eq("I442 exact product coefficients",u,div(poch(rat(BigInt(a+b+n-1)),n),mul(mul(fact(n),poch(A,n)),poch(B,n))))
 }
 for(const p of [2,3,5,7,13,17,19])for(let n=0;n<=15;n++){
  const P=BigInt(p);let r=0n,chi=p===2?0n:p%4===1?1n:-1n;
  for(let j=0;j<=n;j++)r+=chi**BigInt(j);
  const v=p===2?1n:p%4===1?BigInt(n+1)**2n:n%2===0?1n:0n;eq("I445 exact local coefficients",rat(r*r),rat(v));
  let s=0n;for(let j=0;j<=n;j++)if(p!==2||j<2)s+=P**BigInt(j);
  let w=0n;if(p===2)w=n===0?1n:9n;else{for(let j=0;j<=n;j++)for(let k=0;k<=n-j;k++)w+=P**BigInt(j+2*k);for(let j=0;j<n;j++)for(let k=0;k<n-j;k++)w+=P**BigInt(1+j+2*k)}
  eq("I446 exact local coefficients",rat(s*s),rat(w))
 }
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function hyper(A,B,z){let s=1,t=1;for(let n=0;n<10000;n++){t*=z/(n+1);for(const a of A)t*=a+n;for(const b of B)t/=b+n;s+=t;if(Math.abs(t)<1e-16*Math.abs(s))break}return s}
 for(const a of [.5,1,2])for(const b of [.5,1.5,2])for(const z of [.2,.6,.9]){
  const c=a+b+.5,p=2,q=3;
  check("I440 Beta quadrature",12*simp(t=>t*(1-t)**2*hyper([a,b],[c],z*t)**2,0,1,8192),hyper([2*a,2*b,a+b,p],[c,2*a+2*b,p+q],z))
 }
 for(const a of [1,1.5,2])for(const b of [1,2])for(const u of [.1,.5,1.5]){
  check("I443 Gamma quadrature",simp(t=>t*Math.exp(-t)*hyper([],[a],u*t)*hyper([],[b],u*t),0,100,32768),hyper([2,(a+b)/2,(a+b-1)/2],[a,b,a+b-1],4*u))
 }
 function logeta(x,y){let l=-Math.PI*y/12;for(let n=1;n<=80;n++){let q=Math.exp(-2*Math.PI*n*y);l+=.5*Math.log1p(-2*q*Math.cos(2*Math.PI*n*x)+q*q)}return l}
 for(const x of [0,.1,.3,.5,-.4])for(const y of [.5,.8,1,2]){
  let v=0;for(let n=1;n<=80;n++)for(let k=1;k<=80;k++)v+=Math.exp(-2*Math.PI*n*k*y)*Math.cos(2*Math.PI*n*k*x)/n;
  check("I444 Laurent Fourier constant",Math.PI**2*y/3+4*Math.PI*v,-4*Math.PI*logeta(x,y));
  let d=x*x+y*y;check("I447 eta absolute modular inversion",Math.log(y)+4*logeta(x,y),Math.log(y/d)+4*logeta(-x/d,y/d))
 }
 // Midpoint Nystrom determinant via bidiagonal elimination, extrapolation at h^2,h^4.
 function nystrom(a,L,z,n){const h=L/n,r=Math.exp(-a*h),diag=1+r*r+z*h*(1-r*r);let d=1+z*h,log=Math.log(d);for(let i=1;i<n;i++){d=diag-r*r/d;log+=Math.log(d)}return Math.exp(log)}
 for(const a of [.3,1,2])for(const L of [.5,1,2])for(const z of [.2,.5,1]){
  let v=[128,256,512].map(n=>nystrom(a,L,z,n)),r1=(4*v[1]-v[0])/3,r2=(4*v[2]-v[1])/3;
  const b=Math.sqrt(a*a+2*a*z);check("I448 Nystrom determinant extrapolation",(16*r2-r1)/15,Math.exp(-a*L)*(Math.cosh(b*L)+(a+z)/b*Math.sinh(b*L)))
 }
 for(const L of [.5,1,2])for(const a of [.2,.5,1,2])check("I450 exponential square trace",2*simp(r=>(L-r)*Math.exp(-2*a*r),0,L),L/a+Math.expm1(-2*a*L)/(2*a*a));
 for(const L of [.5,1,2])for(const O of [.2,.5,1,3,5]){
  const v=2*O*L,S=simp(t=>t===0?1:Math.sin(t)/t,0,v),C=simp(t=>t===0?0:2*Math.sin(t/2)**2/t,0,v);
  const direct=O*L/Math.PI-2/Math.PI**2*simp(r=>(L-r)*(r===0?O:Math.sin(O*r)/r)**2,0,L);
  check("I449 sine trace variance",direct,O*L/Math.PI-2*O*L*S/Math.PI**2+(1-Math.cos(v)+C)/Math.PI**2)
 }
 // S^4(R) in R^5: shell volume divided by omega_5=8*pi^2/15.
 for(const R of [1,2,3])for(const r of [.1,.2,.4]){
  const omega5=8*Math.PI**2/15,area=5*omega5*R**4,scal=12/R**2,chi=2;
  check("I452 four sphere shell normalization",(R+r)**5-(R-r)**5,2*r*(area+r*r*scal*area/6+4*Math.PI**2*r**4*chi/15)/omega5)
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
