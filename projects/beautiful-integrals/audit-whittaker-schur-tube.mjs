import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<439||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function fact(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v}
 function gcd(a,b){a=a<0n?-a:a;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1n){let d=gcd(a,b);return[a/d,b/d]}
 function add(a,b){return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
 function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
 function P(n){let p=Array(n+1).fill(0n);for(let j=0;j<=n/2;j++)p[n-2*j]=(-1n)**BigInt(j)*fact(2*n-2*j)/(fact(j)*fact(n-j)*fact(n-2*j));return p}
 for(let l=0;l<=10;l++)for(let m=l;m<=10;m++)for(let n=m;n<=10;n++){
  let p=mul(mul(P(l),P(m)),P(n)),v=[0n,1n];for(let j=0;j<p.length;j+=2)v=add(v,rat(2n*p[j],BigInt(j+1)*2n**BigInt(l+m+n)));
  let a=0n,b=1n,g=(l+m+n)/2;if(Number.isInteger(g)&&g>=n){a=2n*fact(g)**2n*fact(2*g-2*l)*fact(2*g-2*m)*fact(2*g-2*n);b=(fact(g-l)*fact(g-m)*fact(g-n))**2n*fact(2*g+1)}
  if(v[0]*b!==a*v[1])throw Error("Gaunt exact");exact++;count("I432 Gaunt exact coefficients")
 }
 function simp(f,a,b,n=8192){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function leg(n,x){let a=1,b=x;if(n===0)return a;for(let j=1;j<n;j++)[a,b]=[b,((2*j+1)*x*b-j*a)/(j+1)];return b}
 for(const theta of [.2,.5,1,1.5,2,2.7,3])for(let n=0;n<=10;n++){
  const a=Math.sin(theta/2);
  const v=2/Math.PI*simp(t=>{const x=a*Math.sin(t);return Math.cos((2*n+1)*Math.asin(x))/Math.sqrt(1-x*x)},0,Math.PI/2);
  check("I431 Mehler Dirichlet",v,leg(n,Math.cos(theta)))
 }
 // I428: choose b=a+1+j,d=c+1+k, so U is an explicit finite inverse power polynomial.
 for(const a of [1,2])for(const c of [1,2])for(const j of [0,1,2])for(const k of [0,1]){
  const b=a+1+j,d=c+1+k,rho=a+c+j+k+8;let lhs=0;
  function bin(n,r){return Number(fact(n)/(fact(r)*fact(n-r)))}
  for(let p=0;p<=j;p++)for(let q=0;q<=k;q++)lhs+=bin(j,p)*bin(k,q)*Number(fact(a+p-1)*fact(c+q-1))/Number(fact(a-1)*fact(c-1))*Number(fact(rho-a-c-p-q-1));
  let v=1,s=1;for(let n=0;n<10000;n++){v*=(rho+n)*(a+n)*(c+n)/((a+rho-b+1+n)*(c+rho-d+1+n)*(n+1));s+=v;if(v<1e-17*s)break}
  const rhs=Number(fact(rho-1)*fact(rho-b)*fact(rho-d))/Number(fact(a+rho-b)*fact(c+rho-d))*s;
  check("I428 Tricomi polynomial special cases",lhs,rhs)
 }
 for(const [a,b,c,d,rho,u,v] of [[1,2,1,2,1,.2,.3],[1,3,2,3,2,.1,.4],[2,4,1,3,3,.25,.25],[1,2,1,2,2,.3,.4]]){
  const norm=Number(fact(b-1)*fact(d-1))/Number(fact(a-1)*fact(b-a-1)*fact(c-1)*fact(d-c-1));
  const lhs=norm*simp(t=>t**(a-1)*(1-t)**(b-a-1)*simp(w=>w**(c-1)*(1-w)**(d-c-1)/(1-u*t-v*w)**rho,0,1,512),0,1,512);
  let rhs=0,jterm=1;for(let j=0;j<100;j++){if(j>0)jterm*=u*(rho+j-1)*(a+j-1)/((b+j-1)*j);let term=jterm;for(let k=0;k<100;k++){if(k>0)term*=v*(rho+j+k-1)*(c+k-1)/((d+k-1)*k);rhs+=term}}
  check("I430 Appell F2 Beta quadrature",lhs,rhs)
 }
 // direct U(2) angle quadrature, conjugate parameters chosen real
 for(const r of [.1,.3,.5])for(const s of [-.4,.2,.45]){
  let sum=0,poly=0,N=128;
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){
   let x=2*Math.PI*i/N,y=2*Math.PI*j/N;
   const w=1-Math.cos(x-y),f=t=>(1+r*r-2*r*Math.cos(t))*(1+s*s-2*s*Math.cos(t));
   sum+=w/(f(x)*f(y));poly+=w*(1+r*r-2*r*Math.cos(x))*(1+r*r-2*r*Math.cos(y))
  }
  check("I434 U2 inverse correlation",sum/(N*N),1/((1-r*r)*(1-s*s)*(1-r*s)**2));
  check("I435 U2 polynomial correlation",poly/(N*N),1+r*r+r**4)
 }
 function determinant(A){A=A.map(r=>r.slice());let p=1;for(let i=0;i<A.length;i++){let d=A[i][i];p*=d;for(let j=i+1;j<A.length;j++){let f=A[j][i]/d;for(let k=i+1;k<A.length;k++)A[j][k]-=f*A[i][k]}}return p}
 function solve(A,b){A=A.map((r,i)=>[...r,b[i]]);let n=b.length;for(let i=0;i<n;i++){let d=A[i][i];for(let j=i;j<=n;j++)A[i][j]/=d;for(let k=0;k<n;k++)if(k!==i){let f=A[k][i];for(let j=i;j<=n;j++)A[k][j]-=f*A[i][j]}}return A.map(r=>r[n])}
 for(const L of [.5,1,2])for(const m of [.2,.5,1,2])for(let n=1;n<=7;n++){
  const a=Array.from({length:n},(_,i)=>L*((i+1)/(n+1))**1.4),p=[0,...a,L],ell=p.slice(1).map((x,i)=>x-p[i]);
  const G=(x,y)=>Math.sinh(m*Math.min(x,y))*Math.sinh(m*(L-Math.max(x,y)))/(m*Math.sinh(m*L));
  const M=a.map(x=>a.map(y=>G(x,y))),rhs=ell.reduce((r,x)=>r*Math.sinh(m*x),1)/(m**n*Math.sinh(m*L));
  check("I436 Green determinant relative",determinant(M)/rhs,1);
  const c=a.map((x,i)=>Math.sin(i+.4)),v=solve(M,c),cs=[0,...c,0];
  let energy=0;for(let i=0;i<ell.length;i++)energy+=m*((cs[i]**2+cs[i+1]**2)*Math.cosh(m*ell[i])-2*cs[i]*cs[i+1])/Math.sinh(m*ell[i]);
  check("I437 minimum energy",v.reduce((p,x,i)=>p+x*c[i],0),energy);
  const alpha=a.map((_,i)=>i%3===0?0:.5+i),x=L*.31,y=L*.63,B=M.map((r,i)=>r.map((v,j)=>Math.sqrt(alpha[i]*alpha[j])*v+(i===j?1:0))),w=solve(B,a.map((z,i)=>Math.sqrt(alpha[i])*G(z,y))),gA=G(x,y)-a.reduce((p,z,i)=>p+G(x,z)*Math.sqrt(alpha[i])*w[i],0);
  const gaAt=a.map(z=>G(z,y)-a.reduce((p,b,i)=>p+G(z,b)*Math.sqrt(alpha[i])*w[i],0));
  check("I438 Green resolvent identity",gA+gaAt.reduce((p,v,i)=>p+G(x,a[i])*alpha[i]*v,0),G(x,y))
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
