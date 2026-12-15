import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<357||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1n){if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 function mul(x,y){return rat(x[0]*y[0],x[1]*y[1])}
 function add(x,y){return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
 function div(x,y){return rat(x[0]*y[1],x[1]*y[0])}
 function fact(n){let p=1n;for(let j=2;j<=n;j++)p*=BigInt(j);return p}
 function poch(a,n){let p=1n;for(let j=0;j<n;j++)p*=BigInt(a+j);return p}
 function det(M){if(M.length===1)return M[0][0];let v=[0n,1n];for(let j=0;j<M.length;j++)v=add(v,mul(mul([(-1n)**BigInt(j),1n],M[0][j]),det(M.slice(1).map(r=>r.filter((_,k)=>k!==j)))));return v}
 function eq(g,a,b){if(a[0]*b[1]!==a[1]*b[0])throw Error(g+" rational mismatch");exact++;count(g)}
 function partitions(n,max){if(n===0)return [[]];let r=[];for(let k=0;k<=max;k++)for(const tail of partitions(n-1,k))r.push([k,...tail]);return r}
 for(let n=1;n<=4;n++)for(const l of partitions(n,3))for(let a=1;a<=3;a++){
  const ell=l.map((v,i)=>v+n-1-i),base=l.map((_,i)=>n-1-i);
  let dim=[1n,1n],lag=[1n,1n];
  for(let i=0;i<n;i++){for(let j=i+1;j<n;j++)dim=mul(dim,rat(BigInt(ell[i]-ell[j]),BigInt(j-i)));lag=mul(lag,rat(poch(a+n-1-i,l[i])))}
  const LD=e=>det(e.map(v=>base.map(w=>rat(fact(a+v+w-1)))));
  eq("I346 Laguerre exact Schur",div(LD(ell),LD(base)),mul(dim,lag));
  for(let b=1;b<=3;b++){
   const JD=e=>det(e.map(v=>base.map(w=>rat(fact(a+v+w-1)*fact(b-1),fact(a+v+w+b-1)))));
   let den=1n;for(let i=0;i<n;i++)den*=poch(a+b+2*n-i-2,l[i]);
   eq("I347 Jacobi exact Schur",div(JD(ell),JD(base)),div(mul(dim,lag),rat(den)))
  }
 }
 function simp(f,a,b,n=8192){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 // remove the endpoint singularity using x=1/sqrt(1-kc^2 sin^2 theta).
 // Independently use x=1+(1/k-1)sin²(theta) to cancel both factors.
 for(const k of [.1,.2,.35,.5,.7,.85,.95]){
  let w=1/k-1;
  const a=simp(t=>{let x=1+w*Math.sin(t)**2;return 2/(k*Math.sqrt((x+1)*(1/k+x)))},0,Math.PI/2);
  const b=simp(t=>1/Math.sqrt(1-(1-k*k)*Math.sin(t)**2),0,Math.PI/2);
  check("I351 rectangle complementary side",a,b)
 }
 for(const a of [0,.15,.4,.7,.9])for(const N of [1,2,3,4]){
  // B(z)=((z-a)/(1-az))^N; angular quadrature uses analytic derivative.
  let v=simp(r=>r*simp(t=>{let c=Math.cos(t),q=(r*r-2*a*r*c+a*a)/(1-2*a*r*c+a*a*r*r);return N*N*q**(N-1)*(1-a*a)**2/(1-2*a*r*c+a*a*r*r)**2},0,2*Math.PI,512),0,1,8192);
  check("I353 Blaschke area",v,Math.PI*N,1e-9)
 }
 // Gaussian radial Poisson test: F(t)=e^-at, Schwartz rather than compact support;
 // same proof and both sums converge exponentially.
 for(const a of [.15,.25,.5,1,2,4,8]){
  let l=0,r=0;for(let m=-40;m<=40;m++)for(let n=-40;n<=40;n++){l+=Math.exp(-a*(m*m+n*n));r+=Math.exp(-Math.PI*Math.PI/a*(m*m+n*n))}
  check("I354 Gaussian Poisson extension",l,Math.PI/a*r)
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
const index=JSON.parse(readFileSync(new URL('dedup-index.json',import.meta.url),'utf8'));
const entries=[...main.matchAll(/\\IntEntry\{(I\d+)\}\{([^\n]+)\}/g)].map(x=>({id:x[1],title:x[2]}));
if(index.entries.length!==entries.length||entries.some((e,i)=>e.id!==index.entries[i].id||e.title!==index.entries[i].title))throw Error("dedup index out of sync");
const ids=new Set(entries.map(x=>x.id)),pairs=new Set();
for(const r of index.relations){if(!ids.has(r.id)||!ids.has(r.related)||r.id===r.related)throw Error("bad relation");const key=[r.id,r.related].sort().join(":");if(pairs.has(key))throw Error("duplicate relation");pairs.add(key)}
console.log(JSON.stringify({...audit(main,ledger),indexEntries:entries.length,indexRelations:pairs.size},null,2));
