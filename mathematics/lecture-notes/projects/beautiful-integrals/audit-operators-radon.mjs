import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<231||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed environment");
 let maxerr=0;const groups={};function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=32768){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 for(const xi of [0,.1,.25,.5,1,2,3,4])check("I216 Carleman",simp(w=>Math.cos(xi*w)/(2*Math.cosh(w/2)),-100,100),Math.PI/Math.cosh(Math.PI*xi));
 for(const beta of [.125,.25,.375,.5,.625,.75,.875])check("I218 weighted norm",simp(w=>Math.exp(-beta*w)/(1+Math.exp(-w)),-320,320),Math.PI/Math.sin(Math.PI*beta));
 for(const z of [.01,.1,.25,.5,1,2,4,8]){let log=0,N=100000;for(let j=1;j<=N;j++)log+=Math.log1p(z/(Math.PI**2*(j-.5)**2)); // tail via midpoint rule; residual O(N^-3)
 log+=z/(Math.PI**2*N);check("I222 Brownian determinant",Math.exp(log),Math.cosh(Math.sqrt(z)))}
 for(const a of [.25,.5,1,2,4])for(const p of [-2,-1,0,1,2]){
 let g=simp(y=>Math.exp(-a*(p*p+y*y)),-30,30);
 check("I223 Gaussian Radon",g,Math.sqrt(Math.PI/a)*Math.exp(-a*p*p));
 }
 for(const a of [.25,.5,1,2,4])for(const r of [.25,.5,1,2]){
 // p=sqrt(r^2+y^2), removing square-root singularity analytically
 let v=2*a/Math.PI*Math.sqrt(Math.PI/a)*simp(y=>Math.exp(-a*(r*r+y*y)),0,30);
 check("I227 Abel inversion",v,Math.exp(-a*r*r));
 }
 function theta(a,b,c,t){let s=0;for(let m=-50;m<=50;m++)for(let n=-50;n<=50;n++)s+=Math.exp(-Math.PI*t*(a*m*m+2*b*m*n+c*n*n));return s}
 for(const [a,b,c] of [[1,0,1],[2,.25,1],[1,.5,1],[3,1,2],[.5,.1,2]])for(const t of [.125,.25,.5,1,2,4,8]){
 let det=a*c-b*b;check("I228 lattice theta",theta(a,b,c,t),theta(c/det,-b/det,a/det,1/t)/(t*Math.sqrt(det)));
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
