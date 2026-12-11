import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<279||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("env "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function fact(n){let p=1n;for(let i=1;i<=n;i++)p*=BigInt(i);return p}
 function ct(a){const n=a.length;let P=new Map([[Array(n).fill(0).join(","),1n]]);for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)for(let k=0;k<a[i];k++){const Q=new Map(P);for(const [key,v] of P){let e=key.split(",").map(Number);e[i]++;e[j]--;let s=e.join(",");Q.set(s,(Q.get(s)||0n)-v)}P=new Map([...Q].filter(x=>x[1]!==0n))}return P.get(Array(n).fill(0).join(","))||0n}
 for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++){let v=ct([a,b,c]),r=fact(a+b+c)/(fact(a)*fact(b)*fact(c));if(v!==r)throw Error("Dyson");exact++;count("I260 Dyson exact CT")}
 function simp(f,a,b,n=4096){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function qp(a,q,n=200){let x=1;for(let j=0;j<n;j++)x*=1-a*q**j;return x}
 function norm(a,t,q,n=80){let p=1,c=Math.cos(t);for(let j=0;j<n;j++){let x=a*q**j;p*=1-2*x*c+x*x}return p}
 for(const q of [.2,.4,.6])for(const [a,b,c,d] of [[0,0,0,0],[.1,.2,.3,.4],[-.3,.2,.4,.1],[.5,.3,-.4,-.2]]){
   const w=t=>norm(1,2*t,q)/(norm(a,t,q)*norm(b,t,q)*norm(c,t,q)*norm(d,t,q));
   const Z=simp(w,0,Math.PI)/(2*Math.PI);
   const R=qp(a*b*c*d,q)/(qp(q,q)*qp(a*b,q)*qp(a*c,q)*qp(a*d,q)*qp(b*c,q)*qp(b*d,q)*qp(c*d,q));
   check("I263 Askey-Wilson",Z,R);
   for(const m of [1,2,3]){let M=simp(t=>{let p=1;for(let j=0;j<m;j++){let v=a*q**j;p*=1-2*v*Math.cos(t)+v*v}return w(t)*p},0,Math.PI)/(2*Math.PI*Z);check("I264 AW moments",M,qp(a*b,q,m)*qp(a*c,q,m)*qp(a*d,q,m)/qp(a*b*c*d,q,m))}
 }
 for(const q of [.2,.4,.6])for(const [a,b,z] of [[-1,-.1,.5],[-.5,-.1,.6],[-2,-.4,.7]]){
   let s=1,term=1;for(let k=0;k<300;k++){term*=z*(1-a*q**k)/(1-b*q**k);s+=term}
   term=1;for(let k=1;k<=300;k++){term*= (q**k-b)/(z*(q**k-a));s+=term}
   const r=s*qp(b,q)/qp(a,q);
   check("I262 bilateral Jackson",r,qp(q,q)*qp(b/a,q)*qp(a*z,q)*qp(q/(a*z),q)/(qp(a,q)*qp(q/a,q)*qp(z,q)*qp(b/(a*z),q)))
 }
 for(const lambda of [.01,.1,.5,1,2,5,10]){let log=0,N=100000;for(let n=1;n<=N;n++)log+=Math.log1p(2*lambda/(Math.PI*n)**2);log+=2*lambda/Math.PI**2*(1/N-1/(2*N*N));let w=Math.sqrt(2*lambda);check("I269 bridge Laplace",Math.exp(-log/2),Math.sqrt(w/Math.sinh(w)))}
 for(const sigma of [.25,.5,1,1.5])for(const T of [.25,.5,1,2])check("I272 exponential Brownian",simp(s=>2*(T-s)*Math.exp(sigma*sigma*s),0,T),2*(Math.expm1(sigma*sigma*T)-sigma*sigma*T)/sigma**4)
 for(let n=1;n<=16;n++)check("I277 Dirichlet boundary",simp(v=>{if(v===0||v===2*Math.PI)return n*n;return (Math.sin(n*v/2)/Math.sin(v/2))**2},0,2*Math.PI)/(2*Math.PI),n)
 for(const a of [-.6,-.3,.2,.5,.8])for(let m=1;m<=5;m++)check("I274 log potential",simp(t=>.5*Math.log(1-2*a*Math.cos(t)+a*a)*Math.cos(m*t),0,2*Math.PI)/(2*Math.PI),-(a**m)/(2*m))
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
