import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<381||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function simp(f,a,b,n=32768){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1n){if(b<0n){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]}
 function mul(x,y){return rat(x[0]*y[0],x[1]*y[1])}
 function add(x,y){return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
 function div(x,y){return rat(x[0]*y[1],x[1]*y[0])}
 function fact(n){let p=1n;for(let j=2;j<=n;j++)p*=BigInt(j);return p}
 function bin(n,k){return k<0||k>n?0n:fact(n)/fact(k)/fact(n-k)}
 function beta(a,b){return rat(fact(a-1)*fact(b-1),fact(a+b-1))}
 function eq(g,x,y){if(x[0]*y[1]!==y[0]*x[1])throw Error(g+" rational mismatch");exact++;count(g)}
 // n=2 integer Selberg coupling: expand the exact polynomial (x-y)^(2g).
 for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let g=1;g<=4;g++){
  function mom(r,s){let v=[0n,1n];for(let j=0;j<=2*g;j++)v=add(v,mul(rat((-1n)**BigInt(j)*bin(2*g,j)),mul(beta(a+r+j,b),beta(a+s+2*g-j,b))));return v}
  const Z=mom(0,0),p1=mul(rat(2n),div(mom(1,0),Z)),p2=mul(rat(2n),div(mom(2,0),Z)),e2=div(mom(1,1),Z);
  eq("I373 exact quadratic Selberg moment",p2,div(add(mul(rat(BigInt(a+1+2*g)),p1),mul(rat(BigInt(-2*g)),e2)),rat(BigInt(a+b+1+2*g))));
  // I371 for lambda=mu=(1), b=g only.
  if(b===g){
   const lhs=div(add(p2,mul(rat(2n),e2)),rat(4n));
   let rhs=[1n,1n];for(let i=1;i<=2;i++)for(let j=1;j<=2;j++)for(let l=0;l<(i===1?1:0)+(j===1?1:0);l++)rhs=mul(rhs,rat(BigInt(a+(4-i-j)*g+l),BigInt(a+(5-i-j)*g+l)));
   eq("I371 exact two degree-one Jack moments",lhs,rhs)
  }
 }
 function I0(x){let s=1,v=1;for(let n=1;n<400;n++){v*=x*x/(4*n*n);s+=v;if(Math.abs(v)<1e-16*s)break}return s}
 for(const a of [.25,.5,1])for(const b of [.25,.75,1.5])for(const extra of [1,2]){
  const s=a+b+extra, D=s*s-(a-b)**2,k2=4*a*b/D;
  const lhs=simp(t=>Math.exp(-s*t)*I0(a*t)*I0(b*t),0,40,8192);
  check("I374 I0 elliptic Laplace",lhs,2/(Math.PI*Math.sqrt(D))*simp(t=>1/Math.sqrt(1-k2*Math.sin(t)**2),0,Math.PI/2,4096))
 }
 for(const k of [0,.1,.25,.5,1,2,4,8,16])check("I375 Bessel Fourier parameter",Math.PI*simp(u=>1/(1+k*k*u*(1-u)),0,1),k===0?Math.PI:4*Math.PI*Math.asinh(k/2)/(k*Math.sqrt(k*k+4)));
 // Independent direct Bessel quadrature, K0(x)=integral exp(-x cosh u) du.
 function K0(x){return simp(u=>Math.exp(-x*Math.cosh(u)),0,Math.max(8,Math.log(80/x)),512)}
 const lhs=simp(v=>{const x=Math.exp(v);return x*x*K0(x)**4},-32,4,8192);
 let z3=0;for(let n=1;n<=100000;n++)z3+=1/n**3;z3+=1/(2*100000**2);
 check("I376 direct fourth Bessel moment",lhs,7*z3/8);
 // Finite Dirichlet polynomial Cauchy mean: two different exact rational summations at integer sigma.
 for(let N=1;N<=20;N++)for(let s=2;s<=5;s++){
  let full=[0n,1n],tri=[0n,1n];for(let n=1;n<=N;n++){
   tri=add(tri,rat(BigInt(2*n-1),BigInt(n)**BigInt(2*s)));
   for(let m=1;m<=N;m++)full=add(full,rat(1n,BigInt(Math.max(m,n))**BigInt(2*s)))
  }eq("I380 exact finite Cauchy mean",full,tri)
 }
 for(const T of [.25,.5,1,2,4]){
  const a=[1,-.5,.25,1.5],f=t=>{let r=0,i=0;for(let n=1;n<=4;n++){r+=a[n-1]/n**2*Math.cos(t*Math.log(n));i-=a[n-1]/n**2*Math.sin(t*Math.log(n))}return r*r+i*i};
  const lhs=simp(u=>Math.exp(-u*u/2)*f(T*u)/Math.sqrt(2*Math.PI),-12,12,8192);
  let rhs=0;for(let m=1;m<=4;m++)for(let n=1;n<=4;n++)rhs+=a[n-1]*a[m-1]/(m*n)**2*Math.exp(-T*T*Math.log(n/m)**2/2);
  check("I381 Gaussian finite Dirichlet",lhs,rhs)
 }
 for(const x of [-2,-1.5,-1,-.25,0,.5,1.25,2]){
  let v=0;for(const [dir,len] of [[-1,x+2],[1,2-x]])if(len>0)v+=simp(t=>{if(t===0||t===Math.PI/2)return 0;let delta=len*Math.sin(t)**2,y=x+dir*delta;return Math.sqrt(Math.max(0,4-y*y))*Math.log(delta)*len*Math.sin(2*t)/(2*Math.PI)},0,Math.PI/2,131072);
  check("I359 refined semicircle potential",v,x*x/4-.5)
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
