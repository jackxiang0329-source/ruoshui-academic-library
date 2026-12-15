import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<315||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let maxerr=0,exact=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function fact(n){let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p}
 // normalized Hermite polynomials H_n/sqrt(2^n n!)
 function hs(x,N){const a=[1,Math.SQRT2*x];for(let n=1;n<N;n++)a.push(Math.sqrt(2/(n+1))*x*a[n]-Math.sqrt(n/(n+1))*a[n-1]);return a}
 for(const r of [-.6,-.3,.1,.4,.7])for(const x of [-2,-1,0,.5,1.5])for(const y of [-1.5,0,1]){
  const H=hs(x,200),G=hs(y,200);let s=0,p=1;for(let n=0;n<=200;n++){s+=p*H[n]*G[n];p*=r}
  check("I298 Mehler Hermite series",s,Math.exp((2*r*x*y-r*r*(x*x+y*y))/(1-r*r))/Math.sqrt(1-r*r))
 }
 for(const t of [.1,.25,.5,1,2]){const sh=Math.sinh(2*t),ch=Math.cosh(2*t);check("I300 oscillator trace",simp(x=>Math.exp(-x*x*(ch-1)/sh)/Math.sqrt(2*Math.PI*sh),-50,50),1/(2*Math.sinh(t)))}
 for(const z of [.05,.1,.2,.35,.5,.65,.8,.9,.95]){
  function P(z){return 2*simp(t=>1/Math.sqrt(1-z*Math.sin(t)**2),0,Math.PI/2)}
  function D(z){return simp(t=>Math.sin(t)**2/(1-z*Math.sin(t)**2)**1.5,0,Math.PI/2)}
  check("I310 period Wronskian",-P(z)*D(1-z)-D(z)*P(1-z),-Math.PI/(z*(1-z)))
 }
 for(let n=0;n<100;n++){
  // c_n=binom(2n,n)^2/16^n; check recurrence with exact integers
  const B=fact(2*n)/(fact(n)*fact(n)),C=fact(2*n+2)/(fact(n+1)*fact(n+1));
  if(4n*BigInt(n+1)**2n*C*C!==16n*BigInt(2*n+1)**2n*B*B)throw Error("Picard-Fuchs recurrence");
  exact++;count("I309 exact coefficient recurrence")
 }
 // real primitive chars modulo 3 (odd), 4 (odd), 5 (even), 7 (odd).
 const chars=[{q:3,a:1,v:[0,1,-1]},{q:4,a:1,v:[0,1,0,-1]},{q:5,a:0,v:[0,1,-1,-1,1]},{q:7,a:1,v:[0,1,1,-1,1,-1,-1]}];
 function theta(c,t){let s=0;for(let n=1;n<=200;n++)s+=2*c.v[n%c.q]*n**c.a*Math.exp(-Math.PI*n*n*t/c.q);return s}
 for(const c of chars)for(const t of [.125,.25,.5,.8,1,1.4,2,4,8])check("I311 character theta",theta(c,t),t**(-c.a-.5)*theta(c,1/t));
 // Appell F1 with b1=b2=1 and a=1,c=2; independent truncated two-variable series.
 for(const x of [-.4,-.1,.2,.5])for(const y of [-.3,.1,.4,.6]){
  let s=0;for(let m=0;m<=100;m++)for(let n=0;n<=100;n++)s+=x**m*y**n/(1+m+n);
  check("I307 Appell series",simp(t=>1/((1-x*t)*(1-y*t)),0,1),s)
 }
 // Gaussian Poincare equality for linear polynomials and variance for pure Hermite.
 for(let n=1;n<=8;n++){const H=x=>hs(x/Math.SQRT2,n)[n];const D=x=>Math.sqrt(n)*hs(x/Math.SQRT2,n-1)[n-1];const phi=x=>Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);check("I302 Hermite energy",simp(x=>D(x)**2*phi(x),-16,16),n*simp(x=>H(x)**2*phi(x),-16,16))}
 function supplemental(check,simp){
 for(const q of [.25,.5,.8])for(const lam of [.5,2])for(const A of [.7,2])for(let s=1;s<=6;s++){
  let v=0;for(let k=-200;k<=400;k++){const lx=Math.log(A)+k*Math.log(q);let logP=0;for(let j=0;j<650;j++)logP+=Math.log1p(Math.exp(Math.log(lam)+lx+j*Math.log(q)));v+=Math.exp(s*lx-logP)}
  let prod=1;for(let j=1;j<s;j++)prod*=1-q**j;
  check("I314 Jackson integer moments",(1-q)*v,(1-q)*q**(-s*(s-1)/2)*prod/lam**s)
 }
 function agm(b){let a=1;for(let j=0;j<100;j++){const aa=(a+b)/2,bb=Math.sqrt(a*b);a=aa;b=bb;if(Math.abs(a-b)<=1e-15*a)break}return a}
 const g=4*simp(t=>Math.exp(-(t**4)),0,5,32768);
 const lhs=simp(u=>Math.exp(-u)*(Math.PI/(2*agm(Math.exp(-u))))**3,0,80,32768);
 check("I315 elliptic cubic moment",lhs,g**8/(128*Math.PI**2))
}
 supplemental(check,simp);
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr};
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
