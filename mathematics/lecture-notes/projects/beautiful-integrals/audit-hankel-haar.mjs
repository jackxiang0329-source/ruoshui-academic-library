import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<297||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("env "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function fact(n){let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p}
 function bin(n,k){return k<0||k>n?0n:fact(n)/fact(k)/fact(n-k)}
 function det(M){let A=M.map(x=>x.slice()),p=1n;for(let k=0;k<A.length-1;k++){let v=A[k][k];if(!v)throw Error("pivot");for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(A[i][j]*v-A[i][k]*A[k][j])/p;p=v}return A[A.length-1][A.length-1]}
 for(let n=1;n<=7;n++)for(let m=0;m<=6;m++)for(let r=-m;r<=m;r++){const D=det(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>bin(2*m,m+r+i-j))));let a=1n,b=1n;for(let j=0;j<n;j++){a*=fact(j)*fact(2*m+j);b*=fact(m+r+j)*fact(m-r+j)}if(D*b!==a)throw Error("Toeplitz");exact++;count("I287 Toeplitz exact")}
 function simp(f,a,b,n=8192){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function J(m,x){return simp(t=>Math.cos(m*t-x*Math.sin(t)),0,Math.PI,128)/Math.PI}
 function I(m,x){return simp(t=>Math.exp(x*Math.cos(t))*Math.cos(m*t),0,Math.PI,256)/Math.PI}
 for(const a of [.5,1,2])for(const [r,s] of [[.5,.75],[1,2],[2,1.5]])for(let m=0;m<=3;m++){const lhs=simp(t=>Math.exp(-a*t*t)*J(m,r*t)*J(m,s*t)*t,0,12,4096);check("I282 Weber",lhs,Math.exp(-(r*r+s*s)/(4*a))*I(m,r*s/(2*a))/(2*a))}
 for(const s of [1,2,3,4])for(const alpha of [0,1,2,3]){
 const k=s+alpha;let v=k%2?Math.PI/2:1;for(let j=k%2?3:4;j<=k;j+=2)v*=(j-2)/(j-1);
 check("I284 Bickley reduced moment",simp(t=>1/Math.cosh(t)**k,0,40),v)}
 for(const t of [-2,-.5,.2,1,2])for(const h of [-2,-1,0,1,3]){
 const c=.25;check("I289 HCIZ U2",simp(u=>Math.exp(t*(c+h*u)),0,1),Math.exp(t*c)*(t*h===0?1:Math.expm1(t*h)/(t*h)))}
 let cl=0,G=0;for(let n=1;n<=200000;n++)cl+=Math.sin(n*Math.PI/3)/n**2;for(let n=0;n<200000;n++)G+=(-1)**n/(2*n+1)**2;
 check("I291 Mahler three terms",2/Math.PI*simp(v=>Math.log(2*Math.cos(v)),0,Math.PI/3),cl/Math.PI);
 check("I292 Mahler four terms",4/Math.PI*simp(v=>Math.log(2*Math.cos(v)),0,Math.PI/4),2*G/Math.PI);
 for(const a of [1,2,3])for(const lambda of [.5,1,2,4,8]){
 const v=simp(t=>Math.exp(-lambda*t)*t**(a-1)*(1+2*t+3*t*t),0,100,65536);
 const rhs=Number(fact(a-1))/lambda**a+2*Number(fact(a))/lambda**(a+1)+3*Number(fact(a+1))/lambda**(a+2);check("I295 Watson polynomial",v,rhs)}
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
