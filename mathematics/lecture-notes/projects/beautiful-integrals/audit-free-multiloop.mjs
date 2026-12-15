import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<369||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function bin(n,k){if(k<0||k>n)return 0n;let p=1n;for(let j=1;j<=k;j++)p=p*BigInt(n-j+1)/BigInt(j);return p}
 function cat(n){return bin(2*n,n)/BigInt(n+1)}
 for(let n=1;n<=30;n++)for(let k=0;k<n;k++){
  let s=0n;for(let j=0;j<=(n-1)/2;j++)s+=bin(n-1,2*j)*cat(j)*bin(n-1-2*j,k-j);
  if(s*BigInt(n)!==bin(n,k)*bin(n,k+1))throw Error("Narayana coefficient");exact++;count("I361 exact Narayana coefficients")
 }
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 for(const c of [.1,.25,.5,.8,1,1.25,2,4,10]){
  const x=t=>(1-Math.sqrt(c))**2+4*Math.sqrt(c)*Math.cos(t/2)**2;
  const w=t=>c===1?2/Math.PI*Math.sin(t/2)**2:2/Math.PI*Math.sin(t)**2/x(t);
  const atom=Math.max(0,1-1/c);
  check("I360 MP mass",atom+simp(w,0,Math.PI),1);
  for(let n=1;n<=8;n++){let v=0;for(let j=0;j<n;j++)v+=Number(bin(n,j)*bin(n,j+1))/n*c**j;check("I360 MP moments",simp(t=>w(t)*x(t)**n,0,Math.PI),v)}
  for(const s of [.1,.25,.5,1,2,4,10]){
   check("I362 MP resolvent",atom/s+simp(t=>w(t)/(s+x(t)),0,Math.PI),(Math.sqrt((s+1+c)**2-4*c)-(s+1-c))/(2*c*s))
  }
 }
 for(const x of [-2,-1.5,-1,-.25,0,.5,1.25,2]){
  let v=0;
  for(const [dir,len] of [[-1,x+2],[1,2-x]])if(len>0)v+=simp(t=>{if(t===0||t===Math.PI/2)return 0;let delta=len*Math.sin(t)**2,y=x+dir*delta;return Math.sqrt(Math.max(0,4-y*y))*Math.log(delta)*len*Math.sin(2*t)/(2*Math.PI)},0,Math.PI/2,32768);
  check("I359 semicircle log potential",v,x*x/4-.5)
 }
 for(const a of [.5,1,2])for(const b of [.75,1.5,3])for(const p of [0,.5,2,4]){
  const f=t=>{if(Math.abs(t)===Math.PI/2)return 0;const x=Math.tan(t);return (1+x*x)/((x*x+a*a)*((p-x)**2+b*b))};
  check("I369 two-factor convolution",simp(f,-Math.PI/2,Math.PI/2),Math.PI*(a+b)/(a*b*(p*p+(a+b)**2)));
  // independent 1D quadrature after the first two factors have been integrated.
  const m=1.25,ab=a+b;
  const g=t=>{if(Math.abs(t)===Math.PI/2)return 0;const x=Math.tan(t);return Math.PI*ab*(1+x*x)/(a*b*(x*x+ab*ab)*((p-x)**2+m*m))};
  check("I369 three-factor reduced convolution",simp(g,-Math.PI/2,Math.PI/2),Math.PI**2*(ab+m)/(a*b*m*(p*p+(ab+m)**2)));
 }
 // I368: elementary symmetric polynomial compared with exact determinant of diag(t_1,...,t_L)+t_(L+1) 11^T.
 function det(A){let p=1n;for(let k=0;k<A.length-1;k++){let v=A[k][k];for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(A[i][j]*v-A[i][k]*A[k][j])/p;p=v}return A[A.length-1][A.length-1]}
 for(let L=1;L<=8;L++)for(let shift=0;shift<10;shift++){
  const t=Array.from({length:L+1},(_,j)=>BigInt(1+(j*3+shift)%11));let u=0n;for(let j=0;j<t.length;j++)u+=t.reduce((p,v,i)=>i===j?p:p*v,1n);
  const D=det(Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>t[L]+(i===j?t[i]:0n))));if(u!==D)throw Error("banana U");exact++;count("I368 exact graph determinant")
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
