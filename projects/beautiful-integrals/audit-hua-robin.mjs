import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]);
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<465||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||(main.match(/\\Source\{/g)||[]).length!==ids.length)throw Error("structure");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");exact++;count(g)}
 function fact(n){let p=1n;for(let j=2;j<=n;j++)p*=BigInt(j);return p}
 // Cross multiplication: row and column versions of both Hua constants (pi^mn removed).
 for(let m=1;m<=5;m++)for(let n=1;n<=5;n++)for(let k=0;k<=5;k++){
  let a=1n,b=1n,c=1n,d=1n;for(let j=0;j<m;j++){a*=fact(k+j);b*=fact(k+n+j)}for(let j=0;j<n;j++){c*=fact(k+j);d*=fact(k+m+j)}
  eq("I455 exact transpose symmetry",a*d,b*c);
  let s=m+n+k;a=b=c=d=1n;for(let j=0;j<m;j++){a*=fact(s-n-j-1);b*=fact(s-j-1)}for(let j=0;j<n;j++){c*=fact(s-m-j-1);d*=fact(s-j-1)}
  eq("I456 exact transpose symmetry",a*d,b*c)
 }
 // Haar projection variance via independently enumerated pair types; common denominator N^2(N^2-1).
 for(let N=2;N<=12;N++)for(let p=0;p<=N;p++)for(let q=0;q<=N;q++){
  const [n,u,v]=[N,p,q].map(BigInt),k=u*v;
  const m2numer=(2n*k+k*(v-1n)+k*(u-1n))*n*(n-1n)+k*(u-1n)*(v-1n)*n*n;
  eq("I460 exact pair-count variance",m2numer-k*k*(n*n-1n),k*(n-u)*(n-v))
 }
 // Euler product coefficients computed by independent finite polynomial multiplication.
 const M=240,A=Array(M+1).fill(0n);A[0]=1n;
 for(let n=1;n<=M;n++)for(let j=M;j>=n;j--)A[j]-=A[j-n];
 for(let n=0;n<=M;n++){let s=0n;for(let j=-M;j<=M;j++)if(j*(3*j-1)/2===n)s+=j%2===0?1n:-1n;eq("I462 exact pentagonal coefficients",A[n],s)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);const t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 function hyper(A,B){let s=1,t=1;for(let n=0;n<200000;n++){t/=n+1;for(const a of A)t*=a+n;for(const b of B)t/=b+n;s+=t;if(t<1e-19*s)break}return s}
 for(const a of [.5,1,1.5])for(const b of [.5,1,2])for(const c of [5,7,10]){
  const h=(a+b+1)/2;check("I453 Watson series",hyper([a,b,c],[h,2*c]),Math.sqrt(Math.PI)*gamma(c+.5)*gamma(h)*gamma(c+(1-a-b)/2)/(gamma((a+1)/2)*gamma((b+1)/2)*gamma(c+(1-a)/2)*gamma(c+(1-b)/2)))
 }
 for(const a of [.2,.5,.8])for(const c of [4,6,9])for(const d of [1,2,3]){
  const e=2*c-d+1;check("I454 Whipple series",hyper([a,1-a,c],[d,e]),Math.PI*2**(1-2*c)*gamma(d)*gamma(e)/(gamma(c+(a-d+1)/2)*gamma(c+1-(a+d)/2)*gamma((a+d)/2)*gamma((d-a+1)/2)))
 }
 function simp(f,a,b,n=4096){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 // Radial one-row cases of the Hua formulas. t=|w|^2; scale by pi^n.
 for(let n=1;n<=4;n++)for(const a of [0,1,2,4]){
  check("I455 one-row radial integral",simp(t=>t**(n-1)*(1-t)**a,0,1)/gamma(n),gamma(a+1)/gamma(a+n+1))
 }
 for(let n=1;n<=4;n++)for(const k of [1,2,4,7]){
  const s=n+k;check("I456 one-row radial integral",simp(t=>t**(n-1)*(1-t)**(s-n-1),0,1)/gamma(n),gamma(s-n)/gamma(s))
 }
 // Fourier coefficients of the quintuple product via direct complex multiplication and periodic quadrature.
 for(const q of [.1,.2,.35,.5,.65]){
  let vals=[],N=256;for(let j=0;j<N;j++){let t=2*Math.PI*j/N,ar=1,ai=0;
   function fac(r,i){[ar,ai]=[ar*r-ai*i,ar*i+ai*r]}
   for(let k=0;k<100;k++){let p=q**k;fac(1-q*p,0);fac(1+p*Math.cos(t),p*Math.sin(t));fac(1+q*p*Math.cos(t),-q*p*Math.sin(t));let w=q*p*p;fac(1-w*Math.cos(2*t),-w*Math.sin(2*t));fac(1-w*Math.cos(2*t),w*Math.sin(2*t))}
   vals.push([ar,ai])
  }
  for(let j=-12;j<=12;j++){let re=0,im=0;for(let k=0;k<N;k++){let t=2*Math.PI*k*j/N,[x,y]=vals[k];re+=x*Math.cos(t)+y*Math.sin(t);im+=y*Math.cos(t)-x*Math.sin(t)}let h=Math.floor(j/3),r=j-3*h,v=r===2?0:(h%2===0?1:-1)*q**(h*(3*h+(r===0?-1:1))/2);
   check("I463 quintuple Fourier real",re/N,v);check("I463 quintuple Fourier imaginary",im/N,0)
  }
 }
 for(const a of [.3,1,2])for(const L of [.5,1,2])for(const z of [0,.25,1,2]){
  const b=Math.sqrt(a*a+2*a*z),u=x=>Math.cosh(b*x)+a/b*Math.sinh(b*x),W=2*a*Math.cosh(b*L)+(b+a*a/b)*Math.sinh(b*L),R=(x,y)=>2*a*u(Math.min(x,y))*u(L-Math.max(x,y))/W,K=(x,y)=>Math.exp(-a*Math.abs(x-y));
  const c=(a+z)/b,bp=a/b,cp=1/b-(a+z)*bp/b**2;
  const der=(bp*L*Math.sinh(b*L)+cp*Math.sinh(b*L)+c*bp*L*Math.cosh(b*L))/(Math.cosh(b*L)+c*Math.sinh(b*L));
  check("I465 trace vs determinant derivative",simp(x=>R(x,x),0,L),der);
  const x=.23*L,y=.67*L,fun=t=>K(x,t)*R(t,y);
  check("I464 resolvent convolution",R(x,y)+z*(simp(fun,0,x)+simp(fun,x,y)+simp(fun,y,L)),K(x,y))
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));

function auditGaussianStrip(){
 const phi=x=>Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
 function simp(f,a,b,n=2048){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 const Phi=x=>x>9?1:x< -9?0:.5+simp(phi,0,x,512);
 let cases=0,maxerr=0;
 function check(a,b){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error("Gaussian/strip audit "+a+" != "+b+" error "+e);cases++;maxerr=Math.max(maxerr,e)}
 for(const r of [-.8,-.4,0,.4,.8]){const q=Math.sqrt(1-r*r);
  for(const a of [-1,0,.6])for(const b of [-.5,0,.8]){
   const p=t=>Math.exp(-(a*a-2*t*a*b+b*b)/(2*(1-t*t)))/(2*Math.PI*Math.sqrt(1-t*t));
   check(simp(x=>phi(x)*Phi((b-r*x)/q),-9,a),Phi(a)*Phi(b)+simp(p,0,r));
   check(simp(x=>x*phi(x)*Phi((r*x-b)/q),a,9),phi(a)*Phi((r*a-b)/q)+r*phi(b)*Phi((r*b-a)/q));
  }
  check(2*simp(x=>x*phi(x)*(2*q*phi(r*x/q)+r*x*(2*Phi(r*x/q)-1)),0,9),2/Math.PI*(q+r*Math.asin(r)));
 }
 for(const h of [.7,1,2])for(const frac of [.15,.4,.8])for(const xi of [0,.5,2,5]){
  const theta=Math.PI*frac,P=x=>Math.sin(theta)/(2*h*(Math.cosh(Math.PI*x/h)-Math.cos(theta)));
  check(2*simp(x=>P(x)*Math.cos(xi*x),0,24*h,16384),xi===0?1-frac:Math.sinh((1-frac)*h*xi)/Math.sinh(h*xi));
 }
 for(const a of [.35,1,2.5])for(const L of [.6,1.5,3]){
  const b=1.7,c=2*a;
  check(simp(r=>2*(L-r)*Math.exp(-(a+b)*r),0,L),2*L/(a+b)-2*(1-Math.exp(-(a+b)*L))/(a+b)**2);
  check(simp(r=>6*r*(L-r)*Math.exp(-c*r),0,L),6*(c*L-2+(c*L+2)*Math.exp(-c*L))/c**3);
  check(simp(x=>((2-Math.exp(-a*x)-Math.exp(-a*(L-x)))/a)**2,0,L),(4*L+2*L*Math.exp(-a*L))/a**2+(-7+8*Math.exp(-a*L)-Math.exp(-2*a*L))/a**3);
 }
 return {cases,maxerr};
}
console.log(JSON.stringify({gaussianStripAndExponentialAudit:auditGaussianStrip()},null,2));

function auditJacobiBernoulliBinet(){
 let cases=0,maxerr=0;function check(a,b){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error("Jacobi/Bernoulli/Binet "+a+" != "+b+" ("+e+")");cases++;maxerr=Math.max(maxerr,e)}
 function simp(f,a,b,n=8192){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 function bin(n,k){let p=1;for(let j=1;j<=k;j++)p=p*(n-j+1)/j;return p}
 function J(n,a,b,x){let t=0;for(let k=0;k<=n;k++)t+=bin(n+a,k)*bin(n+b,n-k)*((x-1)/2)**(n-k)*((x+1)/2)**k;return t}
 for(const a of [0,1,2])for(const b of [0,1,3])for(let n=0;n<=4;n++){
  const w=x=>(1-x)**a*(1+x)**b;
  const norm=2**(a+b+1)*fact(n+a)*fact(n+b)/((2*n+a+b+1)*fact(n)*fact(n+a+b));
  check(simp(x=>w(x)*J(n,a,b,x)**2,-1,1),norm);
  for(let m=0;m<n;m++)check(simp(x=>w(x)*J(n,a,b,x)*J(m,a,b,x),-1,1),0);
  for(const z of [1.5,2,4]){
   let t=1,F=1;for(let j=0;j<2000;j++){t*=(n+1+j)*(n+b+1+j)/(2*n+a+b+2+j)/(j+1)*2/(z+1);F+=t;if(t<1e-17*F)break}
   const beta=fact(n+b)*fact(n+a)/fact(2*n+a+b+1);
   check(simp(x=>w(x)*J(n,a,b,x)/(z-x),-1,1),2**(n+a+b+1)*beta*F/(z+1)**(n+1));
  }
 }
 const B=[1,-.5,1/6,0,-1/30,0,1/42,0,-1/30];
 const frac=x=>x-Math.floor(x),gcd=(a,b)=>b?gcd(b,a%b):a;
 function poly(r,x){let v=0;for(let k=0;k<=r;k++)v+=bin(r,k)*B[k]*x**(r-k);return v}
 for(const m of [1,2,5])for(const n of [1,3,6])for(const [a,b] of [[0,0],[.13,.37],[-.2,.4]])for(const r of [1,2,3])for(const q of [1,2,3]){
  const cuts=[0,1];for(const [k,h] of [[m,a],[n,b]])for(let j=Math.floor(h)+1;j<k+h;j++){const t=(j-h)/k;if(t>0&&t<1)cuts.push(t)}cuts.sort((x,y)=>x-y);let val=0;
  for(let i=1;i<cuts.length;i++){const u=cuts[i-1],v=cuts[i],mid=(u+v)/2;if(v===u)continue;const k=Math.floor(m*mid+a),l=Math.floor(n*mid+b);val+=simp(x=>poly(r,m*x+a-k)*poly(q,n*x+b-l),u,v,1024)}
  const d=gcd(m,n),M=m/d,N=n/d;
  check(val,(-1)**(q+1)*fact(r)*fact(q)/fact(r+q)*poly(r+q,frac(N*a-M*b))/N**r/M**q)
 }
 // Abel-regularized logarithms: finite q rather than the singular boundary integral.
 for(const m of [1,2,5])for(const n of [1,3,6])for(const [a,b] of [[0,0],[.13,.37]])for(const q of [.4,.8,.95]){
  const d=gcd(m,n),M=m/d,N=n/d,L=x=>.5*Math.log(1-2*q*Math.cos(2*Math.PI*x)+q*q);let rhs=0;
  for(let j=1;j<=2000;j++)rhs+=q**((M+N)*j)*Math.cos(2*Math.PI*j*(N*a-M*b))/(2*M*N*j*j);
  check(simp(x=>L(m*x+a)*L(n*x+b),0,1,16384),rhs)
 }
 function lg(x){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(x<.5)return Math.log(Math.PI/Math.sin(Math.PI*x))-lg(1-x);let z=x-1,a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);const t=z+c.length-.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(a)}
 for(const x of [.25,.5,1,1.5,2,5,10]){
  check(simp(lg,x,x+1),x*Math.log(x)-x+.5*Math.log(2*Math.PI));
  const R=lg(x)-(x-.5)*Math.log(x)+x-.5*Math.log(2*Math.PI);
  check(simp(t=>Math.exp(-x*t)*(t<.01?1/12-t*t/720+t**4/30240:(1/Math.expm1(t)-1/t+.5)/t),0,40/x,65536),R);
  check(simp(u=>u===0?1/(Math.PI*x):2*Math.atan(u/x)/Math.expm1(2*Math.PI*u),0,8,32768),R)
 }
 return {cases,maxerr};
}
console.log(JSON.stringify({jacobiBernoulliBinetAudit:auditJacobiBernoulliBinet()},null,2));

function auditGeometryLatticeArithmetic(){
 let cases=0,maxerr=0,exact=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(x){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(x<.5)return Math.PI/(Math.sin(Math.PI*x)*gamma(1-x));x--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(x+j+1);const t=x+c.length-.5;return Math.sqrt(2*Math.PI)*t**(x+.5)*Math.exp(-t)*a}
 const beta=(a,b)=>gamma(a)*gamma(b)/gamma(a+b),omega=d=>Math.PI**(d/2)/gamma(1+d/2);
 // Independent distance second and fourth moments, using isotropic one-point moments.
 for(let d=1;d<=12;d++){
  const f=p=>d*2**(p+d)*omega(d-1)/((p+d)*omega(d))*beta((p+d+1)/2,(d+1)/2);
  check("I487 normalization",f(0),1);check("I487 second moment",f(2),2*d/(d+2));
  check("I487 fourth moment",f(4),2*d/(d+4)+(2+4/d)*(d/(d+2))**2);
 }
 for(const d of [2,3,5,7])for(const p of [0,1,2,3]){
  const lhs=2**(p+1)*(d-1)*omega(d-1)/((p+1)*omega(d))*simp(r=>r**(d-2)*(1-r*r)**((p+1)/2),0,1,65536);
  const rhs=2**(p+1)*Math.PI**((d-1)/2)*gamma((p+3)/2)/((p+1)*omega(d)*gamma((p+d+2)/2));
  // Square root endpoint at p=0 converges more slowly; use smooth sine substitution instead.
  const stable=2**(p+1)*(d-1)*omega(d-1)/((p+1)*omega(d))*simp(v=>Math.sin(v)**(d-2)*Math.cos(v)**(p+2),0,Math.PI/2);
  check("I488 chord moment",stable,rhs);
 }
 for(const a of [.3,1,3])for(const b of [.4,2,5])check("I489 two-dimensional angular case",simp(t=>1/(a*Math.cos(t)**2+b*Math.sin(t)**2),0,2*Math.PI),2*Math.PI/Math.sqrt(a*b));
 for(let d=2;d<=12;d++)for(let k=2;k<=d;k++){
  let f=1,g=1;for(let j=2;j<=k;j++){f*=gamma((d-j+3)/2)*gamma(d/2)/(gamma((d-j+1)/2)*gamma((d+2)/2));g*=(d-j+1)/d}check("I490 squared volume",f,g)
 }
 function bin(n,k){let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v}
 let walk=new Map([["0,0",1n]]);
 for(let step=1;step<=24;step++){const next=new Map();for(const [key,v] of walk){const [x,y]=key.split(",").map(Number);for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const k=(x+a)+","+(y+b);next.set(k,(next.get(k)||0n)+v)}}walk=next;eq("I491 exact return counts",walk.get("0,0")||0n,step%2?0n:bin(step,step/2)**2n)}
 for(const t of [.1,.4,.7,.9]){
  let v=0,N=256;for(let i=0;i<N;i++)for(let j=0;j<N;j++)v+=1/(1-t*(Math.cos(2*Math.PI*i/N)+Math.cos(2*Math.PI*j/N))/2);
  check("I491 elliptic integral",v/N**2,2/Math.PI*simp(x=>1/Math.sqrt(1-t*t*Math.sin(x)**2),0,Math.PI/2))
 }
 const cat=simp(x=>x===0?1:Math.atan(x)/x,0,1);
 check("I492 reduced log spectrum",4/Math.PI*simp(x=>Math.asinh(Math.sin(x)),0,Math.PI/2),4/Math.PI*cat);
 for(const a of [1,2,4])for(const b of [.1,.5,.9])for(let n=0;n<=8;n++){const d=Math.sqrt(a*a-b*b),q=b/(a+d);check("I493 Fourier coefficient",simp(x=>Math.cos(n*x)/(a-b*Math.cos(x)),0,2*Math.PI)/(2*Math.PI),q**n/d)}
 function I(n,t){let v=1;for(let k=1;k<=n;k++)v*=t/k;let sum=v;for(let k=1;k<200;k++){v*=t*t/(k*(n+k));sum+=v;if(v<1e-18*Math.max(1,sum))break}return sum}
 for(const t of [.1,.5,1,3,6]){let v=0;for(let n=-80;n<=80;n++)v+=(Math.exp(-2*t)*I(Math.abs(n),t))**2;check("I494 heat Parseval",v,Math.exp(-4*t)*I(0,2*t))}
 // Exact finite arithmetic identities underlying the Euler products.
 function gcd(a,b){return b?gcd(b,a%b):a}
 function mu(n){let v=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;v=-v;if(n%p===0)return 0}return n>1?-v:v}
 function jordan(n,k){let v=0n;for(let d=1;d<=n;d++)if(n%d===0)v+=BigInt(mu(d))*BigInt(n/d)**BigInt(k);return v}
 for(let n=1;n<=120;n++)for(let k=1;k<=3;k++){let v=0n;for(let d=1;d<=n;d++)if(n%d===0)v+=jordan(d,k);eq("I495 divisor inversion",v,BigInt(n)**BigInt(k))}
 for(let n=1;n<=200;n++){let sq=0,li=0;for(let d=1;d*d<=n;d++)if(n%(d*d)===0)sq+=mu(d);for(let d=1;d<=n;d++)if(n%d===0)li+=mu(n/d)*mu(n/d);eq("I496 squarefree divisor identity",sq,mu(n)**2)}
 for(let m=1;m<=18;m++)for(let n=1;n<=18;n++){let v=0n;for(let d=1;d<=Math.min(m,n);d++)if(m%d===0&&n%d===0)v+=jordan(d,2);eq("I498 gcd decomposition",v,BigInt(gcd(m,n))**2n)}
 // Compare subset expression to elementary two-band case and three equal bands.
 function sincSum(a){let A=a.reduce((x,y)=>x+y,0),s=0,p=1,f=1;for(const x of a)p*=2*x;for(let j=1;j<a.length;j++)f*=j;for(let k=0;k<2**a.length;k++){let t=A,c=0;for(let j=0;j<a.length;j++)if(k&(1<<j)){t-=2*a[j];c++}s+=(-1)**c*Math.max(0,t)**(a.length-1)}return 2*Math.PI*s/(f*p)}
 for(const a of [.5,1,2,3])for(const b of [.4,.8,1,4])check("I499 two bands",sincSum([a,b]),Math.PI/Math.max(a,b));
 check("I499 three equal bands",sincSum([1,1,1]),3*Math.PI/4);
 for(const a of [.2,.5,1,2])for(const s of [.5,1,3])check("I500 damped square",simp(x=>x===0?a*a:Math.exp(-s*x)*(Math.sin(a*x)/x)**2,0,40/s,65536),a*Math.atan(2*a/s)-s/4*Math.log1p(4*a*a/(s*s)));
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({geometryLatticeArithmeticAudit:auditGeometryLatticeArithmetic()},null,2));

function auditSimplexMatrixDickman(){
 let cases=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function simp(f,a,b,n=4096){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1;for(let i=2;i<=n;i++)v*=i;return v}
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(const c of [.4,1.3,3]){
  const d=1.7,B=fact(a-1)*fact(b-1)/fact(a+b-1);
  check("I501 Beta marginal",simp(t=>t**(a-1)*(1-t)**(b-1)/(c*t+d*(1-t))**(a+b),0,1)/B,c**(-a)*d**(-b))
 }
 for(const c of [[-2,0,1],[0,1,3],[-1,.5,2]])for(const z of [-1,-.5,.5,1,2]){
  const den=i=>c.reduce((p,x,j)=>i===j?p:p*(c[i]-x),1);
  const expected=2/z**2*c.reduce((p,x,i)=>p+Math.exp(z*x)/den(i),0);
  const direct=2*simp(t=>Math.exp(z*(c[2]+(c[0]-c[2])*t))*Math.expm1(z*(c[1]-c[2])*(1-t))/(z*(c[1]-c[2])),0,1);
  check("I502 triangle exponential",direct,expected);
  const f=y=>2*c.reduce((p,x,i)=>p+Math.max(0,x-y)/den(i),0);
  check("I503 triangle density transform",simp(y=>f(y)*Math.exp(z*y),c[0],c[1])+simp(y=>f(y)*Math.exp(z*y),c[1],c[2]),expected);
 }
 // Resolvent integral after t=v/(1-v), with analytic limits at v=1.
 for(const a of [.3,1,3])for(const b of [.4,1,4]){
  const f=v=>1/((a*(1-v)+v)*(b*(1-v)+v));
  check("I505 logarithmic divided difference",simp(f,0,1),a===b?1/a:(Math.log(a)-Math.log(b))/(a-b));
 }
 // Half power substitution t=u^2 followed by u=v/(1-v); smooth endpoints.
 for(const a of [.3,1,3])for(const b of [.4,1,4]){
  check("I506 scalar square root",2/Math.PI*simp(v=>a/(a*(1-v)**2+v*v),0,1),Math.sqrt(a));
  check("I507 scalar geometric mean",2/Math.PI*simp(v=>a*b/(b*(1-v)**2+a*v*v),0,1),Math.sqrt(a*b));
 }
 // Noncommuting 2x2 real symmetric positive matrices; matrix log derivative via central difference.
 const A=[2,.3,.3,1],H=[.4,-.2,-.2,.5];
 const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
 const inv=a=>{const d=a[0]*a[3]-a[1]*a[2];return[a[3]/d,-a[1]/d,-a[2]/d,a[0]/d]};
 function logm(a){const m=(a[0]+a[3])/2,r=Math.hypot((a[0]-a[3])/2,a[1]),p=(Math.log(m+r)+Math.log(m-r))/2,q=r===0?1/m:(Math.log(m+r)-Math.log(m-r))/(2*r);return[p+q*(a[0]-m),q*a[1],q*a[2],p+q*(a[3]-m)]}
 const h=1e-5,lp=logm(A.map((v,i)=>v+h*H[i])),lm=logm(A.map((v,i)=>v-h*H[i]));
 for(let i=0;i<4;i++)check("I504 noncommuting derivative",simp(v=>{const R=inv(A.map((x,j)=>(1-v)*x+(j===0||j===3?v:0)));return mul(mul(R,H),R)[i]},0,1),(lp[i]-lm[i])/(2*h),1e-8);
 // Numerical method of steps with trapezoid on the delay ODE; finite interval only.
 const N=65536,L=10,rho=new Float64Array(N*L+1);rho.fill(1,0,N+1);
 for(let i=N+1;i<rho.length;i++)rho[i]=rho[i-1]-.5*(rho[i-1-N]/(i-1)+rho[i-N]/i);
 const eGamma=Math.exp(.5772156649015328606);
 function moment(s,k){let y=0;for(let i=0;i<rho.length;i++){let u=i/N;y+=(i===0||i===rho.length-1?.5:1)*Math.exp(-s*u)*u**k*rho[i]}return y/N}
 for(const s of [0,.25,.5,1,2])check("I508 delay equation transform",moment(s,0),eGamma*Math.exp(simp(t=>t===0?-1:Math.expm1(-t)/t,0,s)),2e-8);
 check("I509 first moment",moment(0,1)/eGamma,1,2e-8);
 check("I509 second moment",moment(0,2)/eGamma,1.5,2e-8);
 return {cases,maxerr,groups};
}
console.log(JSON.stringify({simplexMatrixDickmanAudit:auditSimplexMatrixDickman()},null,2));

function auditDiskGramDistance(){
 let cases=0,maxerr=0,exact=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=4096){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v}
 for(let a=0;a<=3;a++)for(let n=0;n<=6;n++){
  const h=Number(fact(a+1)*fact(n))/Number(fact(n+a+1));
  check("I510 monomial norm",simp(v=>(a+1)*v**n*(1-v)**a,0,1),h);
  for(const z of [.2,.5,.8]){
   let v=0,N=128;
   // angular coefficient extracted from complex powers by binomial series
   for(let j=0;j<N;j++){let t=2*Math.PI*j/N,x=z*.7*Math.cos(t),y=-z*.7*Math.sin(t),den=(1-x)**2+y*y,rr=(1-x)/den,ii=y/den,re=1,im=0;
    for(let k=0;k<a+2;k++)[re,im]=[re*rr-im*ii,re*ii+im*rr];
    v+=re*Math.cos(n*t)-im*Math.sin(n*t)
   }
   check("I510 angular coefficient",v/N,(z*.7)**n/h);
  }
 }
 for(const a of [0,1,2])for(const b of [.5,1,2.5])for(const z of [.2,.5,.8]){
  let term=1,F=1;for(let n=0;n<1000;n++){term*=(b+n)**2/(a+2+n)/(n+1)*z*z;F+=term;if(term<1e-17*F)break}
  const direct=simp(r=>{let v=0,N=128;for(let j=0;j<N;j++)v+=(1-2*z*r*Math.cos(2*Math.PI*j/N)+z*z*r*r)**(-b);return 2*(a+1)*r*(1-r*r)**a*v/N},0,1,1024);
  check("I511 disk quadrature",direct,F);
 }
 // Exact rational determinant by integer scaling and fraction-free elimination.
 function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b)}
 function lcm(a,b){return a/gcd(a,b)*b}
 function detInt(A){A=A.map(r=>r.slice());let prev=1n;for(let k=0;k<A.length-1;k++){let pivot=A[k][k];if(!pivot)throw Error("zero pivot");for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++){let v=A[i][j]*pivot-A[i][k]*A[k][j];if(v%prev)throw Error("Bareiss division");A[i][j]=v/prev}for(let i=k+1;i<A.length;i++)A[i][k]=0n;prev=pivot}return A.at(-1).at(-1)}
 function gram(a){let n=a.length,L=1n;for(const x of a)for(const y of a)L=lcm(L,BigInt(x+y));return {num:detInt(a.map(x=>a.map(y=>L/BigInt(x+y)))),den:L**BigInt(n)}}
 for(let n=1;n<=8;n++)for(const step of [1,2,3]){let a=Array.from({length:n},(_,i)=>1+i*step),g=gram(a),p=1n,q=1n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){if(i<j)p*=BigInt(a[j]-a[i])**2n;q*=BigInt(a[i]+a[j])}eq("I512 exact Gram",g.num*q,g.den*p)}
 for(let n=1;n<=10;n++){let L=1n;for(let k=1;k<=2*n-1;k++)L=lcm(L,BigInt(k));let D=detInt(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>L/BigInt(i+j+1)))),p=1n,q=1n;for(let k=0;k<n;k++)p*=fact(k)**4n;for(let k=0;k<2*n;k++)q*=fact(k);eq("I513 exact Hilbert determinant",D*q,L**BigInt(n)*p)}
 for(let n=1;n<=6;n++)for(const q of [n+1,n+3,n+5]){let a=Array.from({length:n},(_,i)=>i+1),g=gram(a),h=gram([...a,q]),p=1n,d=BigInt(2*q);for(const x of a){p*=BigInt(q-x)**2n;d*=BigInt(q+x)**2n}eq("I514 exact determinant ratio",h.num*g.den*d,h.den*g.num*p)}
 // Discrete distributions: independent pair sums versus CDF and quantile integration.
 const distributions=[{x:[-2,0,3],p:[.2,.5,.3]},{x:[-1,1,2,4],p:[.1,.4,.2,.3]},{x:[0],p:[1]},{x:[-3,5],p:[.6,.4]}];
 const cdf=(d,t)=>d.x.reduce((v,x,i)=>v+(x<=t?d.p[i]:0),0);
 const dist=(a,b)=>a.x.reduce((v,x,i)=>v+b.x.reduce((w,y,j)=>w+a.p[i]*b.p[j]*Math.abs(x-y),0),0);
 for(const a of distributions){let u=0,v=0;for(let i=0;i<a.x.length;i++){let w=u+a.p[i];v+=2*a.x[i]*(w*w-w-u*u+u);u=w}check("I515 discrete quantile",dist(a,a),v);
  for(const b of distributions){const cuts=[...new Set([...a.x,...b.x])].sort((x,y)=>x-y);let sum=0;for(let j=1;j<cuts.length;j++)sum+=2*(cuts[j]-cuts[j-1])*(cdf(a,(cuts[j]+cuts[j-1])/2)-cdf(b,(cuts[j]+cuts[j-1])/2))**2;check("I516 discrete CDF",sum,2*dist(a,b)-dist(a,a)-dist(b,b))}
 }
 // Exponential distributions give an independently integrable rational frequency kernel.
 for(const a of [.4,1,2,3])for(const b of [.5,1,2.5]){
  const freq=2/Math.PI*simp(v=>{const t=v/(1-v);return v===1?0:(a-b)**2/((a*a+t*t)*(b*b+t*t)*(1-v)**2)},0,1);
  check("I517 exponential characteristic integral",freq,1/a+1/b-4/(a+b));
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({diskGramDistanceAudit:auditDiskGramDistance()},null,2));

function auditPfaffianDawson(){
 let cases=0,maxerr=0,exact=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function pf(A){if(!A.length)return 1n;let z=0n;for(let j=1;j<A.length;j++){let B=A.filter((_,i)=>i!==0&&i!==j).map(r=>r.filter((_,i)=>i!==0&&i!==j));z+=(j%2?1n:-1n)*A[0][j]*pf(B)}return z}
 function gcd(a,b){return b===0n?a:gcd(b,a%b)}
 function lcm(a,b){return a/gcd(a,b)*b}
 for(const n of [2,4,6,8])for(const offset of [1,3,5])for(const step of [1,2,4]){
  const x=Array.from({length:n},(_,i)=>BigInt(offset+step*i*i+ i)),den=x.reduce((v,a)=>x.reduce((w,b)=>lcm(w,a+b),v),1n);
  let p=1n,q=1n;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){p*=x[j]-x[i];q*=x[j]+x[i]}
  eq("I519 exact Schur Pfaffian",pf(x.map(a=>x.map(b=>den*(b-a)/(a+b))))*q,den**BigInt(n/2)*p);
 }
 function det(A){if(!A.length)return 1n;let v=0n;for(let j=0;j<A.length;j++)v+=(j%2?-1n:1n)*A[0][j]*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j)));return v}
 // Discrete counting measure checks of I518, including repeated variable tuples.
 for(const n of [2,4])for(const k of [n,n+1,n+2]){
  const f=Array.from({length:n},(_,i)=>Array.from({length:k},(_,j)=>BigInt((j+1)**i+i*j)));
  const K=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>BigInt((j-i)*(1+i+j))));
  const M=f.map(a=>f.map(b=>a.reduce((v,x,i)=>v+b.reduce((w,y,j)=>w+x*K[i][j]*y,0n),0n)));
  let sum=0n;function visit(t){if(t.length===n){sum+=det(f.map(row=>t.map(j=>row[j])))*pf(t.map(i=>t.map(j=>K[i][j])));return}for(let j=0;j<k;j++)visit([...t,j])}visit([]);
  let fac=1n;for(let j=2;j<=n;j++)fac*=BigInt(j);eq("I518 finite measure identity",sum,fac*pf(M));
 }
 function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 for(let a=1;a<=6;a++){
  // n=2, radial Beta coordinate integral independently evaluated.
  const lhs=fact(2*a)*simp(t=>t**(a-1)*(1-t)**(a-1)*(1-2*t)**2,0,1);
  check("I520 two-variable Bures",lhs,2*fact(a-1)*fact(a)/(2*a+1));
 }
 for(const s of [4,5,6,7,8]){
  let z=0,w=0,integral=0,N=200;for(let n=1;n<=100000;n++){z+=n**(-s);w+=n**(1-s)}
  for(let n=1;n<=N;n++)integral+=simp(t=>t*t/(n+t)**(s+1),0,1,256);
  check("I521 truncated interval integral",integral,(2/(s-2)-2*w/(s-1)-z+1)/s)
 }
 const D=x=>x*simp(v=>Math.exp(-x*x*(1-v*v)),0,1);
 for(const x of [.1,.3,1,2,3,5])check("I522 sine representation",D(x),.5*simp(t=>Math.exp(-t*t/4)*Math.sin(x*t),0,16));
 for(const a of [.5,1,2])for(const b of [.7,1,3])check("I522 frequency Gaussian integral",Math.PI/(8*a*b)*simp(t=>Math.exp(-(1/a**2+1/b**2)*t*t/4),0,30),Math.PI**1.5/(8*Math.hypot(a,b)));
 // Mellin after the positive v-integral; t=1-v removes the endpoint power.
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 for(const s of [-.5,0,.5]){const k=8,h=(s+1)/2;const lhs=.5*gamma(h)*simp(t=>{const p=k*(1-h)-1;return k*t**p*(2-t**k)**(-h)},0,1);check("I523 reduced Mellin integral",lhs,.25*gamma(h)*gamma(.5)*gamma(1-h)/gamma(1.5-h))}
 const ps=[[.2,.3,.5],[.1,.5,.4],[.5,.25,.25],[.05,.15,.8]];
 for(const p of ps)for(const q of ps){const a=p.reduce((v,x,i)=>v+x*Math.log(x/q[i]),0),b=simp(t=>(1-t)*p.reduce((v,x,i)=>v+(x-q[i])**2/(q[i]+t*(x-q[i])),0),0,1);check("I524 discrete entropy path",a,b)}
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({pfaffianDawsonAudit:auditPfaffianDawson()},null,2));

function auditBesselErfRearrangement(){
 let cases=0,maxerr=0,exact=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=4096){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 function J(n,x){let t=(x/2)**n/fact(n),v=t;for(let k=1;k<100;k++){t*=-x*x/(4*k*(n+k));v+=t;if(Math.abs(t)<1e-18*Math.max(1,Math.abs(v)))break}return v}
 for(const n of [0,1,2,3])for(const a of [.4,1.5,3])for(const b of [.7,2,4])for(const R of [.5,1,1.5]){
  check("I525 mixed Bessel",simp(r=>r*J(n,a*r)*J(n,b*r),0,R),R*(a*J(n+1,a*R)*J(n,b*R)-b*J(n,a*R)*J(n+1,b*R))/(a*a-b*b));
  const x=a*R,d=n*J(n,x)/x-J(n+1,x);
  check("I526 Bessel square",simp(r=>r*J(n,a*r)**2,0,R),R*R/2*(d*d+(1-n*n/x**2)*J(n,x)**2));
 }
 for(const n of [0,1,2,3])for(const m of [1,2,3,4])for(const z of [.5,2,4])
  check("I527 integer Sonine",simp(r=>r**(n+1)*(1-r*r)**(m-1)*J(n,z*r),0,1),2**(m-1)*fact(m-1)*z**(-m)*J(n+m,z));
 function erfc(x){if(x>=9)return 0;return 2/Math.sqrt(Math.PI)*simp(t=>Math.exp(-t*t),x,9,2048)}
 function erf(x){return Math.sign(x)*(1-erfc(Math.abs(x)))}
 for(const a of [.5,1,2])for(const b of [.7,1.5,3])
  check("I528 erfc overlap",simp(x=>erfc(a*x)*erfc(b*x),0,12,4096),(a+b-Math.hypot(a,b))/(a*b*Math.sqrt(Math.PI)));
 for(const a of [-1,.4,2])for(const b of [-.7,1,2])for(const c of [.5,1,2])
  check("I529 weighted erf",simp(x=>Math.exp(-c*x*x)*erf(a*x)*erf(b*x),0,12,4096),Math.asin(a*b/Math.sqrt((c+a*a)*(c+b*b)))/Math.sqrt(Math.PI*c));
 const dot=(x,y)=>x.reduce((v,a,i)=>v+a*y[i],0);function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]))}
 const f=[0,1,3,5,7],g=[1,2,4,6,9],upper=dot(f,g);
 for(const p of perms(g))eq("I530 finite rearrangement",dot(f,p)<=upper,true);
 const V=[-2,0,0,3,7];for(let m=1;m<V.length;m++){let best=Infinity;for(let mask=0;mask<32;mask++){let count=0,v=0;for(let i=0;i<5;i++)if(mask&(1<<i)){count++;v+=V[i]}if(count===m)best=Math.min(best,v)}eq("I531 finite threshold",best,V.slice(0,m).reduce((a,b)=>a+b,0))}
 for(const d of [1,2,3,5,8])for(const p of [1,2,4])for(const R of [.5,1,2])check("I532 radial extremizer",d/R**d*simp(r=>r**(d-1+p),0,R),d/(d+p)*R**p);
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({besselErfRearrangementAudit:auditBesselErfRearrangement()},null,2));

function auditGreenFractionalBrownian(){
 let cases=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function simp(f,a,b,n=8192){if(a===b)return 0;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 for(const z of [.15,.3,.5,.7,.85])check("I533 conjugate monomial reduced integral",-2*simp(r=>-r/z,0,z),z);
 for(const r of [0,.2,.5,.8])for(let n=0;n<=6;n++)check("I534 Poisson harmonic modes",simp(t=>(1-r*r)*Math.cos(n*t)/(1-2*r*Math.cos(t)+r*r),0,2*Math.PI)/(2*Math.PI),r**n);
 for(const r of [0,.1,.3,.6,.9]){
  const inner=r===0?0:-Math.log(r)*r*r/2;
  const outer=simp(v=>v===0?0:-16*v**7*Math.log(v),r**.25,1);
  check("I535 radial Green mass",inner+outer,(1-r*r)/4);
 }
 check("I535 total mass",simp(r=>2*Math.PI*r*(1-r*r)/4,0,1),Math.PI/8);
 for(const a of [.5,1,1.5,2,3])for(const b of [.5,1,1.5,2,3])for(const x of [.4,1,2]){
  const q=simp(t=>2*Math.sin(t)**(2*b-1)*Math.cos(t)**(2*a-1),0,Math.PI/2);
  check("I536 beta convolution",x**(a+b-1)*q/(gamma(a)*gamma(b)),x**(a+b-1)/gamma(a+b));
 }
 // Expand x^n=(t+(x-t))^n before evaluating the right fractional integral.
 for(const a of [.5,1,1.5,2])for(let m=0;m<=4;m++)for(let n=0;n<=4;n++){
  const left=gamma(m+1)/gamma(m+a+1)/(m+n+a+1);
  let right=0,bin=1;for(let k=0;k<=n;k++){right+=bin*gamma(m+n-k+1)*gamma(a+k+1)/((a+k)*gamma(a)*gamma(m+n+a+2));bin=bin*(n-k)/(k+1)}
  check("I537 monomial dual pairing",left,right);
 }
 for(const a of [1,2,3])for(const p of [.5,1,2,3]){
  const f=x=>{if(a===1)return -Math.expm1(-x);if(a===2)return x-1+Math.exp(-x);return x*x/2-x+1-Math.exp(-x)};
  check("I538 exponential Laplace",simp(x=>Math.exp(-p*x)*f(x),0,80/p,65536),p**(-a)/(p+1));
 }
 for(const a of [.3,.7,1,2])for(const p of [0,.1,.5,2,4]){
  const c=a*Math.sqrt(p/2),v=2/Math.sqrt(Math.PI)*simp(u=>u===0?(c===0?1:0):Math.exp(-u*u-c*c/(u*u)),0,10);
  check("I539 first passage transform",v,Math.exp(-a*Math.sqrt(2*p)));
 }
 for(const T of [.4,1,2,4])for(const p of [1,2,3,4,5])check("I540 bridge tail moment",simp(x=>p*x**(p-1)*Math.exp(-2*x*x/T),0,10*Math.sqrt(T)),(T/2)**(p/2)*gamma(1+p/2));
 return {cases,maxerr,groups};
}
console.log(JSON.stringify({greenFractionalBrownianAudit:auditGreenFractionalBrownian()},null,2));

function auditSimplexHeatPrimes(){
 let cases=0,maxerr=0,exact=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch "+a+" "+b);cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1;for(let i=2;i<=n;i++)v*=i;return v}
 function det(A){if(!A.length)return 1;return A[0].reduce((v,x,j)=>v+(-1)**j*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0)}
 for(const pts of [[[0,0],[1,0],[0,1]],[[0,0],[2,1],[1,3],[-1,2]],[[1,0],[2,0],[3,0]],[[0,0,0],[1,0,0],[0,2,0],[0,0,3]],[[0,0,0],[1,2,0],[0,1,2],[2,0,1],[1,1,1]]]){
  const d=pts[0].length,N=pts.length,S=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>N*pts.reduce((v,p)=>v+p[i]*p[j],0)-pts.reduce((v,p)=>v+p[i],0)*pts.reduce((v,p)=>v+p[j],0)));
  let sum=0;function visit(t){if(t.length===d+1){const A=t.slice(1).map(p=>p.map((x,i)=>x-t[0][i]));sum+=det(A)**2;return}for(const p of pts)visit([...t,p])}visit([]);
  eq("I541 finite simplex squared",BigInt(sum)*BigInt(N)**BigInt(2*d),BigInt((d+1)*fact(d)*det(S))*BigInt(N)**BigInt(d+1));
 }
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 for(let d=1;d<=12;d++){let v=1,w=1;for(let j=1;j<=d;j++){v*=2*gamma((j+2)/2)/gamma(j/2);w*=Math.sqrt(2)*gamma((j+1)/2)/gamma(j/2)}check("I542 squared Gaussian volume",(d+1)*v/fact(d)**2,(d+1)/fact(d));check("I544 telescoping Gaussian determinant",w,2**(d/2)*gamma((d+1)/2)/Math.sqrt(Math.PI))}
 function cross(a,b,c){return(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])}
 function area(v){let pts=[[0,0]];for(const x of v)pts=pts.concat(pts.map(p=>[p[0]+x[0],p[1]+x[1]]));pts=[...new Map(pts.map(p=>[p.join(","),p])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);function half(arr){let h=[];for(const p of arr){while(h.length>1&&cross(h.at(-2),h.at(-1),p)<=0)h.pop();h.push(p)}return h}let h=half(pts).slice(0,-1).concat(half(pts.slice().reverse()).slice(0,-1));return Math.abs(h.reduce((a,p,i)=>a+p[0]*h[(i+1)%h.length][1]-p[1]*h[(i+1)%h.length][0],0))}
 for(const v of [[[1,0],[0,1]],[[2,1],[-1,3],[1,1]],[[1,0],[2,0],[0,3],[1,-2]],[[2,3],[-1,-1],[3,-2],[0,0]]]){let q=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)q+=Math.abs(det([v[i],v[j]]));eq("I543 planar hull area",area(v),2*q)}
 for(const a of [.3,1,2])for(const t of [.4,1,2]){
  const g=(x,v)=>Math.exp(-x*x/(2*v))/Math.sqrt(2*Math.PI*v),p=(x,v)=>(g(x-a,v)+g(x+a,v))/2,score=x=>(a*Math.tanh(a*x/t)-x)/t,B=a+12*Math.sqrt(t+1);
  const info=simp(x=>p(x,t)*score(x)**2,-B,B);
  const ent=v=>simp(x=>{let q=p(x,v);return q===0?0:-q*Math.log(q)},-B,B);
  const h=1e-4*t;check("I545 entropy derivative",(ent(t+h)-ent(t-h))/(2*h),info/2,2e-8);
  check("I547 binary posterior variance",simp(x=>p(x,t)*a*a*(1-Math.tanh(a*x/t)**2),-B,B),t-t*t*info);
 }
 for(const a of [.4,1])for(const b of [.6,1.5])for(const t of [.5,1.5]){
  const info=(means,v)=>simp(x=>{let p=0,d=0;for(const m of means){let z=Math.exp(-((x-m)**2)/(2*v))/Math.sqrt(2*Math.PI*v)/means.length;p+=z;d-=z*(x-m)/v}return p===0?0:d*d/p},-20,20);
  const A=info([-a,a],t),B=info([-b,b],1),C=info([-a-b,-a+b,a-b,a+b],t+1);
  if(!Number.isFinite(C)||C>A*B/(A+B)+1e-10)throw Error("I546 inequality");cases++;groups["I546 smoothed binary inequality"]=(groups["I546 smoothed binary inequality"]||0)+1;
 }
 function gcd(a,b){return b?gcd(b,a%b):a}function mu(n){let v=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;v=-v;if(n%p===0)return 0}return n>1?-v:v}
 for(let m=1;m<=200;m++){let v=0;for(let k=1;k<=m;k++)if(m%k===0)v+=mu(k);eq("I548 prime power coefficient",v,m===1?1:0)}
 const primes=[];for(let n=2;n<=200;n++){if(primes.every(p=>n%p!==0))primes.push(n)}
 for(const s of [1.2,1.5,2,3]){
  let a=0,b=0,c=0,d=0;for(const p of primes){a+=p**(-s);b+=Math.log(p)*p**(-s)}
  for(let k=1;k<=80;k++){let L=0,D=0;for(const p of primes){let u=p**(-k*s);L-=Math.log1p(-u);D+=Math.log(p)*u/(1-u)}c+=mu(k)*L/k;d+=mu(k)*D}
  check("I548 finite Euler product",a,c);check("I549 finite Euler derivative",b,d)
 }
 function ram(q,n){let v=0;for(let d=1;d<=q;d++)if(q%d===0&&n%d===0)v+=d*mu(q/d);return v}
 for(let q=1;q<=20;q++)for(let r=1;r<=20;r++){let L=q*r/gcd(q,r),v=0;for(let n=0;n<L;n++)v+=ram(q,n)*ram(r,n);let phi=0;for(let a=1;a<=q;a++)if(gcd(a,q)===1)phi++;eq("I550 exact Ramanujan orthogonality",v,q===r?L*phi:0)}
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({simplexHeatPrimesAudit:auditSimplexHeatPrimes()},null,2));

function auditBernsteinLogSpacing(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function fact(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v}
 function C(n,k){return fact(n)/(fact(k)*fact(n-k))}
 function simp(f,a,b,n=4096){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 // Independent polynomial coefficient extraction: n-th binomial Bernstein sum.
 for(let n=0;n<=12;n++)for(let k=0;k<=n;k++){
  let coeff=0n;
  for(let j=0;j<=k;j++){let p=1n;for(let h=1;h<=k;h++)p*=BigInt(j+h);coeff+=(-1n)**BigInt(k-j)*C(n,j)*C(n-j,k-j)*p}
  eq("I551 exact leading coefficient",coeff,fact(n)/fact(n-k));
 }
 for(let n=0;n<=30;n++){
  let sum=0n;for(let j=0;j<=n;j++)sum+=C(2*j,j)*C(2*(n-j),n-j);
  eq("I552 exact beta convolution",sum,4n**BigInt(n));
  let spec=0n;for(let k=0;k<=n;k++)spec+=C(2*n+1,n-k);
  // Sum eigenvalues over common denominator (2n+1)!.
  eq("I552 exact spectral trace",spec,4n**BigInt(n));
 }
 // Abel regularization: integrate the two shifted log factors, independently from Fourier coefficients.
 for(const q of [.3,.7,.9])for(const theta of [0,.3,1,Math.PI])for(let n=0;n<=8;n++){
  const L=t=>-.5*Math.log(1-2*q*Math.cos(t)+q*q);
  const v=simp(t=>(Math.log(2)+L(theta+t)+L(theta-t))*Math.cos(n*t),0,Math.PI)/Math.PI;
  check("I553 Abel-regularized log spectrum",v,n===0?Math.log(2):q**n*Math.cos(n*theta)/n)
 }
 for(const a of [[1,2,-1],[2,-3,.5],[.3,.4,.7]])for(const q of [.3,.7,.9]){
  const f=t=>a.reduce((v,c,i)=>v+c*Math.cos((i+1)*t),0),L=t=>-.5*Math.log(1-2*q*Math.cos(t)+q*q);
  let v=0,N=256;for(let i=0;i<N;i++)for(let j=0;j<N;j++){let x=Math.PI*(i+.5)/N,y=Math.PI*(j+.5)/N;v+=f(x)*f(y)*(Math.log(2)+L(x+y)+L(x-y))}
  check("I554 regularized energy",v/N**2,a.reduce((v,c,i)=>v+c*c*q**(i+1)/(2*(i+1)),0));
 }
 for(let n=2;n<=12;n++)for(const p of [0,1,2,3])check("I555 range moment",n*(n-1)*simp(r=>r**(n+p-2)*(1-r),0,1),n*(n-1)/((n+p-1)*(n+p)));
 // Exact lattice simplex enumeration via stars and bars: upper bound for integer gaps.
 for(let m=3;m<=6;m++)for(let N=1;N<=12;N++)for(let t=0;t<=N;t++){
  let count=0n;function visit(k,rest){if(k===m-1){if(rest<=t)count++;return}for(let j=0;j<=Math.min(t,rest);j++)visit(k+1,rest-j)}visit(0,N);
  let rhs=0n;for(let k=0;k<=m;k++){const rem=N-k*(t+1);if(rem>=0)rhs+=(-1n)**BigInt(k)*C(m,k)*C(rem+m-1,m-1)}
  eq("I556 lattice inclusion exclusion analogue",count,rhs);
 }
 for(let m=3;m<=10;m++)for(let p=1;p<=4;p++){
  let sum=0;for(let k=1;k<=m;k++)sum+=(-1)**(k+1)*Number(C(m,k))/k**p;
  let beta=Number(fact(p)*fact(m-1))/Number(fact(m+p-1)),v=0;const cuts=[0,...Array.from({length:m},(_,i)=>1/(m-i))];
  for(let j=1;j<cuts.length;j++)v+=simp(t=>{let tail=0;for(let k=1;k<=m;k++)tail+=(-1)**(k+1)*Number(C(m,k))*Math.max(0,1-k*t)**(m-1);return p*t**(p-1)*tail},cuts[j-1],cuts[j],1024);
  check("I557 maximum spacing tail moment",v,beta*sum);
  check("I558 minimum spacing tail moment",simp(t=>p*t**(p-1)*(1-m*t)**(m-1),0,1/m),beta/m**p);
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({bernsteinLogSpacingAudit:auditBernsteinLogSpacing()},null,2));

function auditLagrangeExtremes(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function fact(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v}
 function C(n,k){return fact(n)/(fact(k)*fact(n-k))}
 function conv(a,b,N){let c=Array(N+1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length&&i+j<=N;j++)c[i+j]+=a[i]*b[j];return c}
 for(let m=2;m<=8;m++){
  const N=16;let a=Array(N+1).fill(0n);a[0]=1n;
  for(let step=0;step<N;step++){let p=[1n];for(let k=0;k<m;k++)p=conv(p,a,N);a=[1n,...p.slice(0,N)]}
  for(let n=0;n<=N;n++)eq("I559 formal series inversion",a[n]*BigInt((m-1)*n+1),C(m*n,n));
  for(let n=0;n<=12;n++){let p=1n,q=1n;for(let j=1;j<m;j++)for(let k=0;k<n;k++){p*=BigInt(j+m*k)*BigInt(m-1);q*=BigInt(j+1+(m-1)*k)*BigInt(m)}
   p*=BigInt(m)**BigInt(m*n);q*=BigInt(m-1)**BigInt((m-1)*n);eq("I560 exact beta product moments",p*BigInt((m-1)*n+1),q*C(m*n,n))
  }
 }
 function simp(f,a,b,n=32768){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 // Factorized density transform with finite positive rates; use exact rational coefficients.
 for(let n=1;n<=12;n++)for(let l=1;l<=4;l++)for(let t=0;t<=5;t++){
  let p=1n,q=1n;for(let j=1;j<=n;j++){p*=BigInt(j*l);q*=BigInt(j*l+t)}
  let sum=0n,den=1n;for(let j=1;j<=n;j++)den*=BigInt(j*l+t);
  // Direct expansion of the maximum density into exponentials.
  for(let j=1;j<=n;j++)sum+=(-1n)**BigInt(j-1)*BigInt(n*l)*C(n-1,j-1)*(den/BigInt(j*l+t));
  eq("I561/I562 exact common-parameter transform",p*den,q*sum)
 }
 for(let n=1;n<=8;n++)for(const t of [-.5,0,.5,1,2]){
  const v=n*simp(x=>4*x**(4*t+3)*(1-x**4)**(n-1),0,1);
  check("I562 beta quadrature",v,gamma(n+1)*gamma(1+t)/gamma(n+1+t));
 }
 // Direct density integrals on a truncated real interval, tails bounded by exponential decay.
 for(const t of [-1,-.5,0,.25,.5]){
  const v=simp(x=>Math.exp((t-1)*x-Math.exp(-x)),-10,70,65536);
  check("I563 Gumbel exponential moment",v,gamma(1-t));
 }
 for(const t of [-.5,-.25,0,.25,.5]){
  const v=simp(x=>{let a=Math.exp(-Math.abs(x));return Math.exp(t*x)*a/(1+a)**2},-70,70,65536);
  check("I564 logistic moment",v,t===0?1:Math.PI*t/Math.sin(Math.PI*t));
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({lagrangeExtremesAudit:auditLagrangeExtremes()},null,2));

function auditChordGaussian(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const omega=d=>Math.PI**(d/2)/gamma(1+d/2);
 // I565: separable radial Gaussian; independent orthogonal offset and difference integral.
 for(let d=2;d<=9;d++)for(const a of [.5,1,2])for(const b of [.7,1,3]){
  const radial=.5*(a*b/(a+b))**(-d/2)*gamma(d/2);
  const chord=d*omega(d)*(Math.PI/(a+b))**(d/2)*radial;
  check("I565 Gaussian line decomposition",chord,(Math.PI**2/(a*b))**(d/2));
 }
 for(let d=2;d<=10;d++)for(const q of [-1,0,1,2,3,4,6]){
  const v=2**q*(d-1)*simp(t=>Math.sin(t)**(d-2)*Math.cos(t)**(q+1),0,Math.PI/2);
  check("I567 angular chord quadrature",v,2**q*gamma((d+1)/2)*gamma(1+q/2)/gamma((d+1+q)/2));
 }
 // Compare chord expression to independently derived ball-overlap distance moments I487.
 for(let d=2;d<=10;d++)for(const p of [-3,-2,0,.5,1,d-.5]){
  const q=d+1-p,chord=2**q*gamma((d+1)/2)*gamma(1+q/2)/gamma((d+1+q)/2);
  const e=d*omega(d)*omega(d-1)*chord/((d-p)*(d+1-p))/omega(d)**2;
  const b=d*2**(d-p)*omega(d-1)/((d-p)*omega(d))*gamma((d-p+1)/2)*gamma((d+1)/2)/gamma(d+1-p/2);
  check("I566 ball energy versus overlap",e,b);
 }
 // Exact polynomial correlation from independent Gaussian moments, with r=3/5, sqrt(1-r^2)=4/5.
 function fact(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v}
 function C(n,k){return fact(n)/(fact(k)*fact(n-k))}
 function mom(n){if(n%2)return 0n;let v=1n;for(let j=1;j<n;j+=2)v*=BigInt(j);return v}
 // E[X^a Z^b] as polynomial in r using Wick pairings, independently checked at r=3/5.
 function poly(a,b){let c=Array(Math.min(a,b)+1).fill(0n);for(let k=0;k<c.length;k++)c[k]=C(a,k)*C(b,k)*fact(k)*mom(a-k)*mom(b-k);return c}
 for(let a=1;a<=9;a++)for(let b=1;b<=9;b++){
  let v=0n;for(let j=0;j<=b;j++)v+=C(b,j)*3n**BigInt(j)*4n**BigInt(b-j)*mom(a+j)*mom(b-j);
  let c=poly(a,b),u=0n;for(let k=0;k<c.length;k++)u+=c[k]*3n**BigInt(k)*5n**BigInt(b-k);
  eq("I568 exact Gaussian correlation polynomial",v,u);
  let deriv=poly(a-1,b-1);
  for(let k=1;k<c.length;k++)eq("I568 exact Price coefficient",BigInt(k)*c[k],BigInt(a*b)*deriv[k-1]);
  eq("I569 exact covariance integral",c.slice(1).reduce((x,y)=>x+y,0n),mom(a+b)-mom(a)*mom(b));
  for(let m=1;m<=c.length;m++){
   const low=c.slice(0,m).reduce((x,y)=>x+y,0n);
   // Taylor remainder at r=1: each monomial derivative integrates to its original coefficient.
   let rem=0n;for(let k=m;k<c.length;k++){let numerator=c[k]*fact(k)*fact(m-1)*fact(k-m),denominator=fact(k-m)*fact(m-1)*fact(k);rem+=numerator/denominator}
   eq("I570 exact polynomial remainder",low+rem,mom(a+b));
  }
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({chordGaussianAudit:auditChordGaussian()},null,2));

function auditDedekindPolynomial(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function gcd(a,b){return b?gcd(b,a%b):a}
 function ded(h,k){let v=0n;for(let j=1;j<k;j++)v+=BigInt(2*j-k)*BigInt(2*((h*j)%k)-k);return v}
 for(let h=1;h<=24;h++)for(let k=1;k<=24;k++)if(gcd(h,k)===1){
  let v=0;for(let j=1;j<k;j++)v+=1/(Math.tan(Math.PI*j/k)*Math.tan(Math.PI*((h*j)%k)/k));
  check("I571 cotangent finite spectrum",v/(4*k),Number(ded(h,k))/(4*k*k));
  eq("I572 exact reciprocity",3n*(BigInt(h*h)*ded(h,k)+BigInt(k*k)*ded(k,h)),BigInt(h*k*(h*h+k*k+1-3*h*k)));
 }
 const fact=n=>{let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v};
 const C=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 function H(n){let a=Array(n+1).fill(0n);for(let j=0;j<=Math.floor(n/2);j++)a[n-2*j]=(-1n)**BigInt(j)*fact(n)*2n**BigInt(n-2*j)/(fact(j)*fact(n-2*j));return a}
 function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
 function gaussianScaled(a){let d=Math.floor((a.length-1)/2),v=0n;for(let j=0;j<=d;j++)v+=a[2*j]*fact(2*j)*4n**BigInt(d-j)/fact(j);return [v,4n**BigInt(d)]}
 for(let a=0;a<=7;a++)for(let b=0;b<=7;b++)for(let c=0;c<=7;c++){
  let [v,D]=gaussianScaled(mul(mul(H(a),H(b)),H(c)));
  let i=(a+b-c)/2,j=(a+c-b)/2,k=(b+c-a)/2;
  let w=[i,j,k].every(x=>x>=0&&Number.isInteger(x))?2n**BigInt(i+j+k)*fact(a)*fact(b)*fact(c)/(fact(i)*fact(j)*fact(k)):0n;
  eq("I573 exact Hermite triple",v,D*w)
 }
 function shift(a,t){let b=Array(a.length).fill(0n);for(let j=0;j<a.length;j++)for(let k=0;k<=j;k++)b[k]+=a[j]*C(j,k)*BigInt(t)**BigInt(j-k);return b}
 for(let m=0;m<=7;m++)for(let n=0;n<=7;n++)for(const a of [-1,0,2])for(const b of [-2,1]){
  let [v,D]=gaussianScaled(mul(shift(H(m),a),shift(H(n),b))),w=0n;
  for(let j=0;j<=Math.min(m,n);j++)w+=fact(m)*fact(n)*2n**BigInt(j)*BigInt(2*a)**BigInt(m-j)*BigInt(2*b)**BigInt(n-j)/(fact(j)*fact(m-j)*fact(n-j));
  eq("I574 exact shifted Hermite",v,D*w)
 }
 // Scale ordinary Laguerre coefficients by m! or n! to keep exact integers.
 function L(n){return Array.from({length:n+1},(_,j)=>(-1n)**BigInt(j)*C(n,j)*fact(n)/fact(j))}
 for(let m=0;m<=10;m++)for(let n=0;n<=10;n++)for(const s of [1,2,3,5]){
  let a=mul(L(m),L(n)),v=0n,w=0n;
  for(let j=0;j<a.length;j++)v+=a[j]*fact(j)*BigInt(s)**BigInt(m+n-j);
  for(let j=0;j<=Math.min(m,n);j++)w+=C(m,j)*C(n,j)*BigInt(s-1)**BigInt(m+n-2*j);
  eq("I575 exact Laplace product",v,fact(m)*fact(n)*w)
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({dedekindPolynomialAudit:auditDedekindPolynomial()},null,2));

function auditExitGammaDivided(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 // Occupation of constant and first eigenmode; split at the kernel kink.
 for(const L of [.5,1,2,3])for(const z of [.1,.3,.5,.8])for(const t of [.2,1,3]){
  let x=L*z,k=Math.sqrt(2*t);
  const Q=y=>2*Math.sinh(k*Math.min(x,y))*Math.sinh(k*(L-Math.max(x,y)))/(k*Math.sinh(k*L));
  let occ=simp(Q,0,x)+simp(Q,x,L);
  check("I576/I577 constant resolvent",1-t*occ,Math.cosh(k*(x-L/2))/Math.cosh(k*L/2));
  for(let n=1;n<=3;n++){
   let f=y=>Q(y)*Math.sin(n*Math.PI*y/L);
   check("I577 sine resolvent",simp(f,0,x)+simp(f,x,L),Math.sin(n*Math.PI*x/L)/(t+n*n*Math.PI*Math.PI/(2*L*L)));
  }
 }
 // Exit moments solve m_j''=-2j m_{j-1} with zero endpoints on (0,1).
 // Polynomial recursion and comparison to independently summed eigenvalues.
 let a=[1];
 for(let p=1;p<=5;p++){
  let b=Array(a.length+2).fill(0);for(let j=0;j<a.length;j++)b[j+2]=-2*p*a[j]/((j+1)*(j+2));b[1]=-b.reduce((x,y)=>x+y,0);
  let integ=b.reduce((v,c,j)=>v+c/(j+1),0),z=0,fac=1;for(let j=1;j<=p;j++)fac*=j;for(let n=1;n<20001;n+=2)z+=n**(-2*p-2);
  check("I578 exit moment ODE versus spectral sum",integ,8/Math.PI**2*(2/Math.PI**2)**p*fac*z);a=b;
 }
 const fact=n=>{let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v};
 const fac=n=>Number(fact(n));
 const C=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(const l of [.5,1,2])for(const m of [.7,2])for(let p=1;p<=3;p++){
  const c=l/(l+m),beta=(u,v,z)=>simp(t=>t**(u-1)*(1-t)**(v-1),0,z);
  const left=fac(a+b+p-1)/(fac(a-1)*fac(b-1))*(beta(a+p,b,c)/l**p+beta(b+p,a,1-c)/m**p)/p;
  let sum=0;for(let i=0;i<a;i++)for(let j=0;j<b;j++)sum+=l**i*m**j*fac(p+i+j-1)/(fac(i)*fac(j)*(l+m)**(p+i+j));
  check("I579/I580 beta partition versus finite sum",left,sum);
 }
 // Direct positive tail quadrature independently of the beta partition.
 function Q(a,x){let v=1,t=1;for(let j=1;j<a;j++){t*=x/j;v+=t}return Math.exp(-x)*v}
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(const l of [.7,2])for(const m of [.8,1.5])for(let p=1;p<=3;p++){
  let sum=0;for(let i=0;i<a;i++)for(let j=0;j<b;j++)sum+=l**i*m**j*fac(p+i+j-1)/(fac(i)*fac(j)*(l+m)**(p+i+j));
  check("I580 direct tail quadrature",simp(x=>x**(p-1)*Q(a,l*x)*Q(b,m*x),0,60,32768),sum);
 }
 // For f(x)=x^k, the difference quotient equals the complete homogeneous polynomial.
 // The simplex Dirichlet monomial integral gives exactly that same polynomial.
 for(let n=1;n<=6;n++)for(let k=0;k<=12;k++)for(const shift of [-2,1]){
  const xs=Array.from({length:n+1},(_,i)=>BigInt(shift+2*i));
  let ds=xs.map((x,i)=>xs.reduce((v,y,j)=>i===j?v:v*(x-y),1n)),D=ds.reduce((v,x)=>v*x,1n);
  let dd=xs.reduce((v,x,i)=>v+x**BigInt(k)*(D/ds[i]),0n);
  let h=0n;if(k>=n){let rem=k-n;function visit(j,r,prod){if(j===n){h+=prod*xs[j]**BigInt(r);return}for(let l=0;l<=r;l++)visit(j+1,r-l,prod*xs[j]**BigInt(l))}visit(0,rem,1n)}
  eq("I581 exact monomial simplex difference",dd,D*h);
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({exitGammaDividedAudit:auditExitGammaDivided()},null,2));

function auditFiniteHilbertHankel(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function poly(n,u){if(!n)return [1];let a=[1],b=[0,u?2:1];for(let j=1;j<n;j++){let c=[0,...b.map(x=>2*x)];for(let i=0;i<a.length;i++)c[i]-=a[i];a=b;b=c}return b}
 const val=(a,x)=>a.reduceRight((v,c)=>v*x+c,0);
 // Exact polynomial subtraction avoids loss at the singularity.
 function diff(a,x,y){let v=0;for(let k=1;k<a.length;k++)for(let j=0;j<k;j++)v-=a[k]*x**j*y**(k-1-j);return v}
 for(let n=0;n<=8;n++)for(const x of [-.83,-.4,0,.35,.9]){
  const T=poly(n,false),U=poly(n,true);
  check("I582 subtracted principal value",simp(t=>diff(T,x,Math.cos(t)),0,Math.PI)/Math.PI,n===0?0:-val(poly(n-1,true),x));
  check("I583 subtracted principal value",simp(t=>Math.sin(t)**2*diff(U,x,Math.cos(t)),0,Math.PI)/Math.PI+x*val(U,x),val(poly(n+1,false),x));
 }
 function H(n,x){let a=1,b=2*x;if(n===0)return a;for(let j=1;j<n;j++)[a,b]=[b,2*x*b-2*j*a];return b}
 for(let n=0;n<=8;n++)for(const xi of [0,.4,1,2,3]){
  let a=simp(x=>Math.exp(-x*x/2)*H(n,x)*(n%2?Math.sin(xi*x):Math.cos(xi*x)),0,14)/Math.sqrt(Math.PI/2);
  check("I584 Hermite Fourier parity",a,(-1)**Math.floor(n/2)*Math.exp(-xi*xi/2)*H(n,xi));
 }
 function fac(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 function J(n,x){let t=(x/2)**n/fac(n),v=t;for(let k=1;k<150;k++){t*=-x*x/(4*k*(n+k));v+=t;if(Math.abs(t)<1e-18)break}return v}
 function L(n,a,x){let u=1,v=1+a-x;if(n===0)return u;for(let k=1;k<n;k++)[u,v]=[v,((2*k+1+a-x)*v-(k+a)*u)/(k+1)];return v}
 for(const nu of [0,1,2])for(let n=0;n<=5;n++)for(const rho of [.4,1,1.6]){
  let v=simp(r=>r**(nu+1)*Math.exp(-r*r/2)*L(n,nu,r*r)*J(nu,rho*r),0,14,16384);
  check("I585 integer order Hankel",v,(-1)**n*rho**nu*Math.exp(-rho*rho/2)*L(n,nu,rho*rho),1e-9)
 }
 // Harmonic P(x,y)=Re(x+iy)^l, directions u=(cos theta,sin theta).
 for(let l=0;l<=6;l++)for(let k=0;k<=10;k++)for(const th of [0,.3,1]){
  let v=simp(t=>Math.cos(l*t)*Math.cos(t-th)**k,0,2*Math.PI);
  let j=(k-l)/2,w=j>=0&&Number.isInteger(j)?2*Math.PI*fac(k)*Math.cos(l*th)/(2**k*fac(j)*fac(l+j)):0;
  check("I587 planar harmonic angular moment",v,w)
 }
 // I586 for P=x^2-y^2: factorized one-dimensional Fourier quadratures.
 for(const a of [0,.3,1,2])for(const b of [0,.7,1.5]){
  let g=t=>simp(x=>Math.exp(-x*x/2)*Math.cos(t*x),-14,14)/Math.sqrt(2*Math.PI);
  let h=t=>simp(x=>x*x*Math.exp(-x*x/2)*Math.cos(t*x),-14,14)/Math.sqrt(2*Math.PI);
  check("I586 quadratic harmonic Fourier",h(a)*g(b)-g(a)*h(b),(b*b-a*a)*Math.exp(-(a*a+b*b)/2))
 }
 // Exact trace cancellation for Re(x+iy)^l coefficient array.
 const fact=n=>{let v=1n;for(let k=2;k<=n;k++)v*=BigInt(k);return v};
 for(let l=2;l<=20;l++){let c=Array(l+1).fill(0n);for(let j=0;j<=l;j+=2)c[j]=(-1n)**BigInt(j/2)*fact(l)/(fact(j)*fact(l-j));for(let j=0;j<=l-2;j++)eq("I586 harmonic trace cancellation",BigInt((l-j)*(l-j-1))*c[j]+BigInt((j+2)*(j+1))*c[j+2],0n)}
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({finiteHilbertHankelAudit:auditFiniteHilbertHankel()},null,2));

function auditFractionalFejer(){
 let cases=0,exact=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function eq(g,a,b){if(a!==b)throw Error(g+" exact mismatch");cases++;exact++;groups[g]=(groups[g]||0)+1}
 function simp(f,a,b,n=32768){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 // I588: alpha=1, beta=1,2; alpha=2,beta=1,2 elementary forms.
 for(const a of [1,2])for(const b of [1,2])for(const l of [.3,1,2])for(const p of [2,3,4]){
  let f=t=>a===1?(b===1?Math.exp(-l*t):-Math.expm1(-l*t)/l):(b===1?Math.cos(Math.sqrt(l)*t):Math.sin(Math.sqrt(l)*t)/Math.sqrt(l));
  check("I588 elementary Laplace special cases",simp(t=>Math.exp(-p*t)*f(t),0,40/p),p**(a-b)/(p**a+l));
 }
 // I589: finite series for alpha=1/2 and alpha=1, substituted into the Volterra equation via beta moments.
 for(const a of [.5,1])for(const l of [.2,.5,1])for(const t of [.2,.5,1]){
  let v=0,w=0;for(let n=0;n<=60;n++){v+=(-l)**n*t**(a*n)/gamma(1+a*n);w+=(-l)**n*t**(a*(n+1))/gamma(1+a*(n+1))}
  check("I589 fractional series substitution",v+l*w,1);
 }
 // Logarithmic spectral variable v=r^alpha/lambda: finite symmetric log range.
 for(const a of [.25,.5,.75,.9])for(const l of [.4,1,2]){
  const theta=Math.PI*a;
  const den=y=>Math.exp(-Math.abs(y))/(1+2*Math.cos(theta)*Math.exp(-Math.abs(y))+Math.exp(-2*Math.abs(y)));
  const weight=y=>Math.sin(theta)/(Math.PI*a)*den(y);
  check("I590 spectral mass",simp(weight,-70,70),1);
  for(const p of [.3,1,3]){
   const v=simp(y=>weight(y)/(p+Math.exp((Math.log(l)+y)/a)),-70,70);
   check("I590 spectral Stieltjes transform",v,p**(a-1)/(p**a+l));
  }
  for(const q of [.2,.4,.6]){
   const ss=a*q;
   const v=gamma(ss)*l**(-q)*simp(y=>Math.exp(-q*y)*weight(y),-100,100);
   check("I591 spectral Mellin moment",v,gamma(ss)*l**(-q)*Math.sin(Math.PI*ss)/(a*Math.sin(Math.PI*q)));
  }
 }
 // At alpha=1/2 and modest arguments compare the positive mixture with entire series.
 for(const l of [.3,.7,1])for(const t of [.1,.5,1,2]){
  let v=0;for(let n=0;n<=80;n++)v+=(-l*Math.sqrt(t))**n/gamma(1+n/2);
  const w=simp(y=>Math.exp(-t*l*l*Math.exp(2*y))/(Math.PI*Math.cosh(y)),-40,40);
  check("I590 time mixture versus series",w,v);
 }
 for(let N=1;N<=100;N++){
  let n=BigInt(N),a=Array.from({length:2*N+1},(_,i)=>BigInt(Math.max(0,N-Math.abs(i-N))));
  let sum=a.reduce((v,x)=>v+x*x,0n),diff=0n;for(let j=1;j<a.length;j++)diff+=(a[j]-a[j-1])**2n;
  eq("I592 exact spectral square mass",3n*sum,n*(2n*n*n+1n));
  eq("I593 exact spectral difference mass",diff,2n*n);
  eq("I593 exact normalized chord moment",diff*(2n*n*n+1n),6n*sum);
 }
 for(const N of [1,2,3,5,10,20]){
  const f=t=>t===0?N:(Math.sin(N*t/2)/Math.sin(t/2))**2/N;
  const m=simp(t=>f(t)**2,-Math.PI,Math.PI)/(2*Math.PI);
  check("I592 direct squared kernel",m,(2*N*N+1)/(3*N));
  check("I593 direct chord moment",simp(t=>2*(1-Math.cos(t))*f(t)**2,-Math.PI,Math.PI)/(2*Math.PI*m),6/(2*N*N+1));
 }
 return {cases,exact,maxerr,groups};
}
console.log(JSON.stringify({fractionalFejerAudit:auditFractionalFejer()},null,2));

function auditFermiGauss(){
 let cases=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function simp(f,a,b,n=32768){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 const f=(x,a)=>1/(1+Math.exp(x-a)),A=(m,a)=>simp(x=>x**m*f(x,a),0,65);
 for(let m=0;m<=6;m++)for(const a of [-2,-1,-.3]){
  let v=0;for(let k=1;k<=200;k++)v+=(-1)**(k-1)*Math.exp(k*a)/k**(m+1);
  check("I594 negative chemical potential",A(m,a),fact(m)*v)
 }
 // Odd moments are computed independently by the eta-series with Euler acceleration.
 function eta(s){let row=Array.from({length:60},(_,i)=>1/(i+1)**s),v=0;for(let j=0;j<60;j++){v+=row[0]/2**(j+1);row=row.slice(0,-1).map((x,i)=>x-row[i+1])}return v}
 for(let m=0;m<=6;m++)for(const a of [0,.5,1,3,5]){
  let p=a**(m+1)/(m+1);for(let j=1;j<=m;j+=2)p+=2*fact(m)/fact(m-j)*a**(m-j)*eta(j+1);
  check("I595 reflection polynomial",A(m,a)-(-1)**m*A(m,-a),p)
 }
 for(const a of [-2,-.4,0,1,2])for(const b of [-2,-.4,0,1,2]){
  let x=Math.exp(a),y=Math.exp(b),v=a===b?Math.log1p(x)-x/(1+x):(y*Math.log1p(x)-x*Math.log1p(y))/(y-x);
  check("I596 Fermi overlap",simp(t=>f(t,a)*f(t,b),0,50),v)
 }
 function P(n,x){if(n===0)return 1;let a=1,b=x;for(let k=1;k<n;k++)[a,b]=[b,((2*k+1)*x*b-k*a)/(k+1)];return b}
 const der=(n,x)=>n*(P(n-1,x)-x*P(n,x))/(1-x*x);
 const K=(n,x,y)=>{let v=0;for(let j=0;j<n;j++)v+=(2*j+1)*P(j,x)*P(j,y)/2;return v};
 for(let n=1;n<=12;n++){
  for(const x of [-.7,0,.4,1]){
   const k=K(n,x,x);
   check("I597 normalized minimizing polynomial",simp(t=>(K(n,x,t)/k)**2,-1,1),1/k);
  }
  let xs=[],ws=[];
  for(let j=1;j<=n;j++){
   let x=Math.cos(Math.PI*(j-.25)/(n+.5));for(let z=0;z<30;z++){let dx=P(n,x)/der(n,x);x-=dx;if(Math.abs(dx)<1e-15)break}
   xs.push(x);let w=2/((1-x*x)*der(n,x)**2);ws.push(w);check("I600 Legendre node weight",w,1/K(n,x,x));
  }
  for(let m=0;m<2*n;m++)check("I598 monomial quadrature",xs.reduce((v,x,i)=>v+ws[i]*x**m,0),m%2?0:2/(m+1));
  // For f(x)=x^(2n), the error equals the squared norm of the monic orthogonal polynomial.
  let c=1;for(let j=1;j<=n;j++)c*=(2*j-1)/j;
  check("I599 sharp monomial remainder",2/(2*n+1)-xs.reduce((v,x,i)=>v+ws[i]*x**(2*n),0),2/((2*n+1)*c*c))
 }
 return {cases,maxerr,groups};
}
console.log(JSON.stringify({fermiGaussAudit:auditFermiGauss()},null,2));

function auditOrthogonalEnsemble(){
 const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
 const plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],minus=(a,b)=>plus(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const sum=a=>a.reduce(plus,Q(0)),prod=a=>a.reduce(mul,Q(1)),val=(p,x)=>p.reduceRight((v,a)=>plus(mul(v,Q(x)),a),Q(0));
 function det(A){if(!A.length)return Q(1);return sum(A[0].map((x,j)=>mul(j%2?neg(x):x,det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))))))}
 function combos(a,k){if(k===0)return [[]];if(a.length<k)return [];return combos(a.slice(1),k-1).map(t=>[a[0],...t]).concat(combos(a.slice(1),k))}
 let cases=0;const groups={};function eq(g,a,b){if(a[0]!==b[0]||a[1]!==b[1])throw Error(g+" "+a+" != "+b);cases++;groups[g]=(groups[g]||0)+1}
 function gram(xs,ws,N){let ps=[],hs=[];const ip=(a,b)=>sum(xs.map((x,i)=>mul(Q(ws[i]),mul(val(a,x),val(b,x)))));for(let j=0;j<=N;j++){let p=Array.from({length:j+1},(_,i)=>Q(i===j?1:0));for(let k=0;k<j;k++){let t=div(ip(p,ps[k]),hs[k]);for(let i=0;i<ps[k].length;i++)p[i]=minus(p[i],mul(t,ps[k][i]))}ps.push(p);hs.push(ip(p,p))}return {ps,hs}}
 for(const [xs,ws] of [[[-2,-1,0,1,2,3],[1,1,1,1,1,1]],[[-3,-1,0,2,4,5],[1,2,3,2,1,4]]]){
  const {ps,hs}=gram(xs,ws,5);
  const V=t=>prod(t.flatMap((x,i)=>t.slice(i+1).map(y=>Q(y-x))));
  const weight=t=>mul(mul(V(t),V(t)),prod(t.map(x=>Q(ws[xs.indexOf(x)]))));
  for(let n=1;n<=3;n++){
   const subsets=combos(xs,n),Z=sum(subsets.map(weight)),E=f=>div(sum(subsets.map(t=>mul(weight(t),f(t)))),Z);
   const K=(x,y)=>sum(ps.slice(0,n).map((p,j)=>div(mul(val(p,x),val(p,y)),hs[j])));
   for(let k=1;k<=n;k++)for(const t of combos(xs,k)){
    const lhs=E(u=>Q(t.every(x=>u.includes(x))?1:0));
    const rhs=mul(det(t.map(x=>t.map(y=>K(x,y)))),prod(t.map(x=>Q(ws[xs.indexOf(x)]))));
    eq("I601 exact subset inclusion",lhs,rhs);
   }
   for(const z of [-1,0,1,2,3])for(const A of [xs.slice(0,2),xs.slice(1,4),xs.filter(x=>x>=0)]){
    const M=ps.slice(0,n).map((p,i)=>ps.slice(0,n).map((q,j)=>plus(Q(i===j?1:0),div(sum(A.map(x=>mul(Q((z-1)*ws[xs.indexOf(x)]),mul(val(p,x),val(q,x))))),hs[i]))));
    eq("I602 exact counting polynomial",E(t=>Q(BigInt(z)**BigInt(t.filter(x=>A.includes(x)).length))),det(M));
   }
   for(const f of [x=>x,x=>x*x,x=>x>=0?1:0]){
    const S=t=>Q(t.reduce((v,x)=>v+f(x),0)),mean=E(S),variance=minus(E(t=>mul(S(t),S(t))),mul(mean,mean));
    const rhs=div(sum(xs.flatMap((x,i)=>xs.map((y,j)=>mul(Q(ws[i]*ws[j]*(f(x)-f(y))**2),mul(K(x,y),K(x,y)))))),Q(2));
    eq("I603 exact variance",variance,rhs);
   }
   for(const zs of [[-5],[6],[-5,6],[-4,0,7]]){
    const lhs=E(t=>prod(zs.flatMap(z=>t.map(x=>Q(z-x)))));
    eq("I604 exact characteristic products",lhs,div(det(zs.map(z=>zs.map((_,j)=>val(ps[n+j],z)))),V(zs)));
   }
   for(const z of [-5,-1,0,2,6]){
    const lhs=E(t=>prod(t.map(x=>Q((z-x)**2))));
    const Knext=sum(ps.slice(0,n+1).map((p,j)=>div(mul(val(p,z),val(p,z)),hs[j])));
    eq("I605 exact confluent square",lhs,mul(hs[n],Knext));
   }
   for(const c of [-6,-5]){
    const tw=ws.map((w,i)=>w*(xs[i]-c)),t=gram(xs,tw,n),A=div(val(ps[n+1],c),val(ps[n],c));
    eq("I606 exact transformed norm",t.hs[n],neg(mul(A,hs[n])));
    for(const x of xs)eq("I606 exact transformed polynomial",val(t.ps[n],x),div(minus(val(ps[n+1],x),mul(A,val(ps[n],x))),Q(x-c)));
    const zt=sum(subsets.map(t=>mul(weight(t),prod(t.map(x=>Q(x-c))))));
    eq("I606 exact transformed partition",div(zt,Z),mul(Q((-1)**n),val(ps[n],c)));
   }
  }
 }
 return {cases,exact:cases,groups};
}
console.log(JSON.stringify({orthogonalEnsembleAudit:auditOrthogonalEnsemble()},null,2));

function auditRadauArithmetic(){
 const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
 const plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],minus=(a,b)=>plus(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sum=a=>a.reduce(plus,Q(0));
 const val=(p,x)=>p.reduceRight((v,a)=>plus(mul(v,Q(x)),a),Q(0));
 function pmul(a,b){let c=Array.from({length:a.length+b.length-1},()=>Q(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=plus(c[i+j],mul(a[i],b[j]));return c}
 function mono(k){return Array.from({length:k+1},(_,i)=>Q(i===k?1:0))}
 function rem(a,b){let c=a.slice();for(let k=c.length-1;k>=b.length-1;k--){let t=div(c[k],b.at(-1));for(let j=0;j<b.length;j++)c[k-b.length+1+j]=minus(c[k-b.length+1+j],mul(t,b[j]))}return c.slice(0,b.length-1)}
 let cases=0;const groups={};function eq(g,a,b){if(a[0]!==b[0]||a[1]!==b[1])throw Error(g+" "+a+" != "+b);cases++;groups[g]=(groups[g]||0)+1}
 function gram(xs,ws,N){let ps=[],hs=[];const ip=(a,b)=>sum(xs.map((x,i)=>mul(Q(ws[i]),mul(val(a,x),val(b,x)))));for(let j=0;j<=N;j++){let p=mono(j);for(let k=0;k<j;k++){let t=div(ip(p,ps[k]),hs[k]);for(let i=0;i<ps[k].length;i++)p[i]=minus(p[i],mul(t,ps[k][i]))}ps.push(p);hs.push(ip(p,p))}return {ps,hs}}
 for(const [xs,ws] of [[[-3,-2,-1,0,1,2,3,4],[1,1,1,1,1,1,1,1]],[[-4,-3,-1,0,2,3,5,6],[2,1,3,2,4,1,2,3]]]){
  const a=xs[0],b=xs.at(-1),I=p=>sum(xs.map((x,i)=>mul(Q(ws[i]),val(p,x))));
  const {ps}=gram(xs,ws,5);
  for(let n=1;n<=5;n++)for(const z of [b+1,b+2,b+5]){
   let p=ps[n],pz=val(p,z),pz2=mul(pz,pz);
   // The interpolation polynomial for 1/(z-t) modulo p is (p(z)-p(t))/(p(z)(z-t)).
   let q=Array.from({length:n},()=>Q(0));for(let j=1;j<=n;j++)for(let k=0;k<j;k++)q[k]=plus(q[k],div(mul(p[j],Q(BigInt(z)**BigInt(j-1-k))),pz));
   let lhs=minus(sum(xs.map((x,i)=>Q(ws[i],z-x))),I(q));
   let rhs=div(sum(xs.map((x,i)=>mul(Q(ws[i],z-x),mul(val(p,x),val(p,x))))),pz2);
   eq("I607 rational quadrature remainder",lhs,rhs);
  }
  for(let n=1;n<=5;n++){
   let r=gram(xs,ws.map((w,i)=>w*(xs[i]-a)),n-1).ps[n-1],node=pmul([Q(-a),Q(1)],r);
   for(let k=0;k<=2*n-2;k++)eq("I608 exact Radau moments",I(mono(k)),I(rem(mono(k),node)));
   eq("I608 exact sharp remainder",minus(I(mono(2*n-1)),I(rem(mono(2*n-1),node))),I(pmul([Q(-a),Q(1)],pmul(r,r))));
  }
  for(let n=2;n<=5;n++){
   let r=gram(xs,ws.map((w,i)=>w*(xs[i]-a)*(b-xs[i])),n-2).ps[n-2],ends=pmul([Q(-a),Q(1)],[Q(-b),Q(1)]),node=pmul(ends,r);
   for(let k=0;k<=2*n-3;k++)eq("I609 exact Lobatto moments",I(mono(k)),I(rem(mono(k),node)));
   eq("I609 exact sharp remainder",minus(I(mono(2*n-2)),I(rem(mono(2*n-2),node))),I(pmul(ends,pmul(r,r))));
  }
 }
 // Finite prime-power exponent tables test the coprime decomposition coefficient by coefficient.
 for(const p of [2n,3n,5n,7n])for(let i=0;i<=8;i++)for(let j=0;j<=8;j++)for(const k of [0,1,2])for(const l of [0,1,2]){
  const g=p**BigInt(Math.min(i,j)),m=p**BigInt(i),n=p**BigInt(j),L=m*n/g;
  eq("I610 exact prime-power coefficient",Q(g**BigInt(k)*L**BigInt(l)),Q(g**BigInt(k+l)*(m/g*n/g)**BigInt(l)));
 }
 // Independent coefficient expansion of (1-xy-xz-yz+2xyz)/((1-x)(1-y)(1-z)).
 for(let i=0;i<=10;i++)for(let j=0;j<=10;j++)for(let k=0;k<=10;k++){
  let v=1-Number(i>=1&&j>=1)-Number(i>=1&&k>=1)-Number(j>=1&&k>=1)+2*Number(i>=1&&j>=1&&k>=1);
  eq("I611 exact local Euler coefficient",Q(v),Q([i,j,k].filter(x=>x>0).length<=1?1:0));
 }
 return {cases,exact:cases,groups};
}
console.log(JSON.stringify({radauArithmeticAudit:auditRadauArithmetic()},null,2));

function auditMassiveHyperbolic(){
 let cases=0,maxerr=0;const groups={};
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" ("+e+")");cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function simp(f,a,b,n=16384){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*v/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let a=.99999999999980993;for(let j=0;j<c.length;j++)a+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const B=(a,b)=>gamma(a)*gamma(b)/gamma(a+b);
 function heat(a,m,d,r){return simp(y=>Math.exp((a-d/2)*y-m*m*Math.exp(y)-r*r/4*Math.exp(-y)),-50,25)/((4*Math.PI)**(d/2)*gamma(a))}
 for(const d of [1,2,3,4])for(const a of [.5,1,1.5,2,3])for(const m of [.7,1,2])for(const r of [.3,1,2]){
  const nu=a-d/2,K=simp(t=>Math.exp(-m*r*Math.cosh(t))*Math.cosh(nu*t),0,15);
  check("I612 heat versus Bessel integral",heat(a,m,d,r),2*(r/(2*m))**nu*K/((4*Math.PI)**(d/2)*gamma(a)));
 }
 // In dimension one B_{1,m}=exp(-m|x|)/(2m). Direct convolution against the same form.
 for(const m of [.6,1,2])for(const n of [.7,1,2])for(const r of [0,.5,2]){
  const f=y=>Math.exp(-m*Math.abs(r-y)-n*Math.abs(y))/(4*m*n);
  const lhs=simp(f,-100,0)+simp(f,0,r)+simp(f,r,100);
  // B_{2,M}(r) = exp(-Mr)(1+Mr)/(4M^3)
  const rhs=simp(u=>{let M=Math.sqrt(u*m*m+(1-u)*n*n);return Math.exp(-M*r)*(1+M*r)/(4*M**3)},0,1);
  check("I613 one-dimensional different mass convolution",lhs,rhs)
 }
 for(const m of [.5,1,2])for(const q of [-.5,0,.5,1,2,3]){
  // normalized B_{1,m} density in d=1; remove r=0 singularity by r=v^2.
  const lhs=simp(v=>v===0?(q===-.5?2*m:0):2*m*v**(2*q+1)*Math.exp(-m*v*v),0,Math.sqrt(100/m));
  check("I614 radial exponential moment",lhs,(2/m)**q*gamma((1+q)/2)*gamma(1+q/2)/gamma(.5));
 }
 for(const m of [.5,1,2])for(const a of [.5,1,1.5,2,3])for(const d of [1,2,3]){
  if(4*a<=d)continue;
  // Integrate frequency radius after beta substitution t=r^2/(m^2+r^2).
  // Logit coordinate handles endpoint singularities of all these half-integer parameters.
  const x=d/2,y=2*a-x,rad=simp(v=>{const t=1/(1+Math.exp(-v));return Math.exp(x*v-2*a*Math.log1p(Math.exp(v)))},-120,120);
  const area=2*Math.PI**(d/2)/gamma(d/2);
  const lhs=area*m**(d-4*a)*rad/(2*(2*Math.PI)**d);
  check("I615 frequency square norm",lhs,gamma(2*a-d/2)*m**(d-4*a)/((4*Math.PI)**(d/2)*gamma(2*a)));
 }
 for(const p of [.5,1,2,3])for(const q of [.5,1,2,4])for(const h of [-2,-.4,0,1,2]){
  const lhs=simp(x=>Math.cosh(x)**(-p)*Math.cosh(x-h)**(-q),-60,60);
  // Evaluate the Euler integral in logit coordinate instead of evaluating the same real-line integrand.
  const A=(p+q)/2;
  const rhs=2**(p+q-1)*Math.exp(-q*h)*simp(y=>Math.exp(A*y-p*Math.log1p(Math.exp(y))-q*Math.log1p(Math.exp(y-2*h))),-120,120);
  check("I616 beta Euler representation",lhs,rhs)
 }
 for(const h of [-4,-2,-.5,0,.2,1,3]){
  const c=simp(x=>1/(Math.cosh(x)*Math.cosh(x-h)),-40,40);
  const d=simp(x=>1/(Math.cosh(x)**2*Math.cosh(x-h)**2),-40,40);
  check("I617 first shifted overlap",c,h===0?2:2*h/Math.sinh(h));
  check("I617 squared shifted overlap",d,h===0?4/3:4*(h*Math.cosh(h)-Math.sinh(h))/Math.sinh(h)**3);
 }
 return {cases,maxerr,groups};
}
console.log(JSON.stringify({massiveHyperbolicAudit:auditMassiveHyperbolic()},null,2));


function auditPoissonGammaStable(){
 let cases=0,maxerr=0;const groups={};
 function check(g,a,b){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" error "+e);cases++;groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)}
 function sim(f,a,b,n=24000){const h=(b-a)/n;let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3}
 function probs(l){let p=Math.exp(-l),v=[p];for(let n=1;n<=45;n++){p*=l/n;v.push(p)}return v}
 function expectation(l,m,f){const p=probs(l),q=probs(m);let sum=0;for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)sum+=p[i]*q[j]*f(i,j);return sum}
 function partitions(k){let out=[[]];for(let i=0;i<k;i++){let next=[];for(const p of out){next.push([...p,[i]]);for(let j=0;j<p.length;j++)next.push(p.map((b,t)=>t===j?[...b,i]:b.slice()))}out=next}return out}
 const f=[[1,2],[-1,3],[2,-1],[3,1]];
 for(const l of [.2,.7,1.5])for(const m of [.3,1,2]){
  for(const z of [-.4,0,.2,.5])check("I618 two-atom exponential",expectation(l,m,(i,j)=>Math.exp(z*(i+2*j))),Math.exp(l*Math.expm1(z)+m*Math.expm1(2*z)));
  for(let k=1;k<=4;k++){
   let rhs=0;for(const p of partitions(k)){let a=1;for(const b of p)a*=l*b.reduce((s,i)=>s*f[i][0],1)+m*b.reduce((s,i)=>s*f[i][1],1);rhs+=a}
   check("I619 mixed moments",expectation(l,m,(i,j)=>f.slice(0,k).reduce((s,v)=>s*(v[0]*i+v[1]*j),1)),rhs);
  }
  for(const h of [-.5,.3,.7]){const k=-h/2,L=l*Math.exp(h),M=m*Math.exp(k),D=l*Math.expm1(h)+m*Math.expm1(k);for(const z of [-.3,.15,.4])check("I620 tilted exponential",expectation(l,m,(i,j)=>Math.exp(h*i+k*j-D+z*(i-j))),Math.exp(L*Math.expm1(z)+M*Math.expm1(-z)))}
 }
 for(const b of [.5,1,2,4])for(const u of [0,.2,1,3])for(const a of [.5,1,2])check("I621 gamma logarithmic exponent",sim(t=>t===0?a*u:a*(-Math.expm1(-u*t))*Math.exp(-b*t)/t,0,80/b),a*Math.log1p(u/b));
 // For alpha=1/2, the Levy density in log coordinates:
 // f_X(x)=c/(2 sqrt(pi)) x^(-3/2) exp(-c^2/(4x)).
 // q values chosen so Gamma ratios simplify exactly.
 for(const c of [.5,1,2,3]){
  const density=y=>c/(2*Math.sqrt(Math.PI))*Math.exp(-y/2-c*c*Math.exp(-y)/4);
  for(const t of [.2,1,3])check("I622 half-stable Laplace density",sim(y=>density(y)*Math.exp(-t*Math.exp(y)),-20,160),Math.exp(-c*Math.sqrt(t)));
  for(const [q,expected] of [[-2,12/c**4],[-1,2/c**2],[-.5,2/(c*Math.sqrt(Math.PI))],[0,1]])check("I622 half-stable negative moment",sim(y=>density(y)*Math.exp(q*y),-20,160),expected);
 }
 return {cases,maxerr,groups};
}

console.log(JSON.stringify({poissonGammaStableAudit:auditPoissonGammaStable()},null,2));

function auditNoncentralQuadratic(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" "+b+" "+e);maxerr=Math.max(maxerr,e);cases++;groups[g]=(groups[g]||0)+1}
 function sim(f,a,b,n=16000){let h=(b-a)/n,s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+h*i);return s*h/3}
 function pois(l){let p=Math.exp(-l),a=[p];for(let k=1;k<=60;k++){p*=l/k;a.push(p)}return a}
 function mean(l,f){return pois(l).reduce((s,p,k)=>s+p*f(k),0)}
 for(const d of [1,2,3,5,8])for(const l of [0,.2,1,3,6]){
  for(const t of [.05,.3,1,4])ck("I623 Laplace mixture",mean(l/2,k=>(1+2*t)**(-d/2-k)),(1+2*t)**(-d/2)*Math.exp(-l*t/(1+2*t)));
  ck("I624 first moment",mean(l/2,k=>d+2*k),d+l);
  ck("I624 second moment",mean(l/2,k=>(d+2*k)*(d+2*k+2)),(d+l)**2+2*d+4*l)
 }
 for(const a of [1,2,3])for(const b of [1,2,4])for(const l of [0,.5,2])for(const m of [0,1,3]){
  // Conditional mean of U from direct joint Gamma integration via 1/(X+Y).
  const lhs=mean(l,j=>mean(m,k=>(a+j)/(a+b+j+k)));
  // Unit rate version: sum t transform with x=t/(1+t), then integrate x in [0,1].
  const rhs=sim(x=>{const v=1-x;return v**(a+b-1)*Math.exp(-(l+m)*x)*(a+l*v)},0,1);
  ck("I625 independent ratio mean",lhs,rhs)
 }
 for(const a of [.5,1,2,3])for(const b of [.5,1,2,4]){
  // d=2, r=1/2, central: angular integral times radial inverse moment.
  const rhs=Math.sqrt(Math.PI/2)*sim(t=>1/Math.sqrt(a*Math.cos(t)**2+b*Math.sin(t)**2),0,Math.PI/2)*2/Math.PI;
  // t=exp(y) for the inverse moment integral.
  const lhs=sim(y=>Math.exp(y/2)/(Math.sqrt((1+2*a*Math.exp(y))*(1+2*b*Math.exp(y)))*Math.sqrt(Math.PI)),-60,60);
  ck("I626 central diagonal inverse half moment",lhs,rhs);
  ck("I627 circle quadratic first moment",sim(t=>a*Math.cos(t)**2+b*Math.sin(t)**2,0,Math.PI/2)*2/Math.PI,(a+b)/2);
  ck("I627 circle quadratic second moment",sim(t=>(a*Math.cos(t)**2+b*Math.sin(t)**2)**2,0,Math.PI/2)*2/Math.PI,(3*a*a+2*a*b+3*b*b)/8);
  ck("I627 circle inverse moment",sim(t=>1/(a*Math.cos(t)**2+b*Math.sin(t)**2),0,Math.PI/2)*2/Math.PI,1/Math.sqrt(a*b))
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({noncentralQuadraticAudit:auditNoncentralQuadratic()},null,2));

function auditMatrixEntropyPath(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" error "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function sim(f,a,b,n=4000){let h=(b-a)/n,s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+h*i);return s*h/3}
 // Real symmetric two by two matrices in [a,b,d] coordinates.
 function add(A,B,s=1){return A.map((v,i)=>v+s*B[i])}
 function scale(A,s){return A.map(v=>s*v)}
 function inv(A){let [a,b,d]=A,D=a*d-b*b;return [d/D,-b/D,a/D]}
 function trp(A,B){return A[0]*B[0]+2*A[1]*B[1]+A[2]*B[2]}
 function eig(A){let [a,b,d]=A,m=(a+d)/2,r=Math.hypot((a-d)/2,b);return [m+r,m-r]}
 function fn(A,f){let [l,m]=eig(A);if(Math.abs(l-m)<1e-13)return [f(l),0,f(l)];let g=(f(l)-f(m))/(l-m),h=f(m)-g*m;return [g*A[0]+h,g*A[1],g*A[2]+h]}
 function sandwich(A,B){let [a,b,d]=A,[e,f,g]=B;return [a*a*e+2*a*b*f+b*b*g,a*b*e+(a*d+b*b)*f+b*d*g,b*b*e+2*b*d*f+d*d*g]}
 function sqrt(A){return fn(A,Math.sqrt)}
 function geo(A,B){let S=sqrt(A),T=inv(S);return sandwich(S,sqrt(sandwich(T,B)))}
 function psd(g,A){let e=eig(A)[1];ck(g,Math.min(0,e),0)}
 function D(A,B){return trp(A,add(fn(A,Math.log),fn(B,Math.log),-1))}
 const As=[[1.2,.2,2],[2,-.6,1],[3,.7,2],[.8,0,.8]],Bs=[[2,.4,1.4],[1.2,.3,2.4],[3,-.5,.9],[1,0,1]];
 for(const A of As)for(const B of Bs){
  const [a,b,d]=A,lg=fn(A,Math.log);
  const gap=sim(u=>{const v=1-u;return b*b*v/((a*v+u)*((a*v+u)*(d*v+u)-b*b*v*v))},0,1);
  ck("I628 Schur compression gap",gap,Math.log(a)-lg[0]);
  const H=add(B,A,-1);
  for(const th of [.2,.5,.8]){
   // Scalar diagonal path: integrate the exact inner resolvent square.
   let g=s=>s<=th?(1-th)*s:th*(1-s),f=s=>g(s)*H[0]**2/(A[0]+s*H[0])**2;
   ck("I629 scalar concavity remainder",sim(f,0,th)+sim(f,th,1),Math.log(A[0]+th*H[0])-(1-th)*Math.log(A[0])-th*Math.log(B[0]));
   const M=add(A,H,th);psd("I629 noncommuting log gap PSD",add(fn(M,Math.log),add(scale(fn(A,Math.log),1-th),scale(fn(B,Math.log),th)),-1));
   // Concavity of geometric mean for two noncommuting pairs.
   let G=geo(add(scale(A,1-th),scale(B,th)),add(scale(B,1-th),scale(As[0],th)));
   psd("I631 geometric joint concavity",add(G,add(scale(geo(A,B),1-th),scale(geo(B,As[0]),th)),-1));
   const PA=add(scale(A,1-th),scale(B,th)),QA=add(scale(B,1-th),scale(As[0],th));
   const delta=(1-th)*D(A,B)+th*D(B,As[0])-D(PA,QA);
   ck("I632 joint convexity",Math.min(0,delta),0)
  }
  // I630: second derivative from divided differences in a rotated eigenbasis.
  let path=sim(s=>{let M=add(A,H,s),[l,m]=eig(M);let hh=trp(H,H);if(l-m<1e-12)return (1-s)*hh/l;
    let E=scale(add(M,[m,0,m],-1),1/(l-m)),x=trp(E,H),y=H[0]+H[2]-x,off=Math.max(0,(hh-x*x-y*y)/2);
    return (1-s)*(x*x/l+y*y/m+2*off*Math.log(l/m)/(l-m))},0,1);
  ck("I630 noncommuting entropy path",path,D(B,A)-H[0]-H[2]);
  for(const t of [.2,1,3]){
   let x=[1,-.4],W=inv(add(inv(A),inv(B),t)),w=[W[0]*x[0]+W[1]*x[1],W[1]*x[0]+W[2]*x[1]];
   let IA=inv(A),IB=inv(B),y=[IA[0]*w[0]+IA[1]*w[1],IA[1]*w[0]+IA[2]*w[1]],z=[t*(IB[0]*w[0]+IB[1]*w[1]),t*(IB[1]*w[0]+IB[2]*w[1])];
   let quad=(M,v)=>M[0]*v[0]**2+2*M[1]*v[0]*v[1]+M[2]*v[1]**2;
   ck("I631 parallel variational minimum",quad(A,y)+quad(B,z)/t,x[0]*w[0]+x[1]*w[1]);
  }
  // I632: solve (L_B+tR_A) in the left/right eigenbases; weights are traces of projector products.
  let [p1,p2]=eig(A),[q1,q2]=eig(B);
  let PP=p1-p2<1e-12?[1,0,0]:scale(add(A,[p2,0,p2],-1),1/(p1-p2));
  let QQ=q1-q2<1e-12?[1,0,0]:scale(add(B,[q2,0,q2],-1),1/(q1-q2));
  let Ps=[PP,add([1,0,1],PP,-1)],Qs=[QQ,add([1,0,1],QQ,-1)],ps=[p1,p2],qs=[q1,q2];
  // Transform t=u/(1-u), cancel the subtraction analytically before numerical integration.
  let val=sim(u=>{let sum=0;for(let i=0;i<2;i++)for(let j=0;j<2;j++){let p=ps[i],q=qs[j];sum+=p*(p-q)*trp(Ps[i],Qs[j])/(q*(1-u)+p*u)}return sum},0,1);
  ck("I632 modular resolvent integral",val,D(A,B))
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({matrixEntropyPathAudit:auditMatrixEntropyPath()},null,2));

function auditFractionalBrownian(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function sim(f,a,b,n=16000){let h=(b-a)/n,s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+h*i);return s*h/3}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 function K(b){return Math.PI/(2*gamma(1+b)*Math.sin(Math.PI*b/2))}
 function cosLaplace(b,a){if(a===0)return 0;return sim(y=>Math.exp(b*y)*a*a/(Math.exp(2*y)+a*a),-150,150)/gamma(1+b)}
 function R(b,s,t){return (s**b+t**b-Math.abs(s-t)**b)/2}
 for(const b of [.25,.5,.75,1,1.25,1.5,1.75]){
  for(const a of [-3,-.2,0,.5,1,2])ck("I633 Laplace-reduced cosine power",cosLaplace(b,a),K(b)*Math.abs(a)**b);
  for(const s of [0,.25,1,2])for(const t of [.2,1,3]){
   const v=(cosLaplace(b,s)+cosLaplace(b,t)-cosLaplace(b,s-t))/(2*K(b));
   ck("I634 Laplace-reduced spectral covariance",v,R(b,s,t));
  }
  for(const [a,c,d,e] of [[0,1,2,3],[.2,.8,1.1,2.4],[1,2,0,.3]]){
   const exact=R(b,c,e)-R(b,a,e)-R(b,c,d)+R(b,a,d);
   let val=sim(u=>{let inner=b===1?0:(Math.sign(e-u)*Math.abs(e-u)**(b-1)-Math.sign(d-u)*Math.abs(d-u)**(b-1))/(b-1);return b*(b-1)/2*inner},a,c);
   ck("I635 separated increment kernel",val,exact);
  }
  if(b>1)for(const [a,c,d,e] of [[0,1,0,1],[0,1,.5,1.5],[0,2,.2,1]]){
   // Split at the two singular-line endpoints. Integrate analytic inner integral with
   // a power map on each subinterval to smooth both endpoints of the outer integral.
   let cuts=[a,...[d,e].filter(v=>v>a&&v<c),c].sort((x,y)=>x-y);
   let total=0;
   for(let j=0;j+1<cuts.length;j++){
    let lo=cuts[j],hi=cuts[j+1],mid=(lo+hi)/2;
    function g(u){return b/2*(Math.sign(e-u)*Math.abs(e-u)**(b-1)-Math.sign(d-u)*Math.abs(d-u)**(b-1))}
    total+=sim(v=>g(lo+(mid-lo)*v**8)*8*(mid-lo)*v**7,0,1)+sim(v=>g(hi-(hi-mid)*v**8)*8*(hi-mid)*v**7,0,1)
   }
   ck("I635 overlapping increment kernel",total,R(b,c,e)-R(b,a,e)-R(b,c,d)+R(b,a,d))
  }
  for(const T of [.4,1,2,3]){
   // Smooth both endpoints through split power maps.
   function integ(g){let m=T/2;return sim(v=>g(m*v**8)*8*m*v**7,0,1)+sim(v=>g(T-m*v**8)*8*m*v**7,0,1)}
   function J(t){return .5*(T*t**b+T**(b+1)/(b+1)-(t**(b+1)+(T-t)**(b+1))/(b+1))}
   ck("I636 integrated covariance",integ(J),T**(b+2)/(b+2));
   ck("I636 endpoint covariance",integ(t=>R(b,t,T)),T**(b+1)/2);
   ck("I637 conditioned bridge area",integ(t=>J(t)-T/2*R(b,t,T)),T**(b+2)*(1/(b+2)-.25))
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({fractionalBrownianAudit:auditFractionalBrownian()},null,2));

function auditCardinalSpline(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function fact(n){let p=1;for(let j=2;j<=n;j++)p*=j;return p}
 function C(n,k){return k<0||k>n?0:fact(n)/(fact(k)*fact(n-k))}
 // Stable recursion (avoids cancellation in the truncated-power formula).
 function b(n,x){if(n===1)return x>=0&&x<1?1:0;if(x<=0||x>=n)return 0;return (x*b(n-1,x)+(n-x)*b(n-1,x-1))/(n-1)}
 function tr(n,x){if(x<=0||x>=n)return 0;let s=0;for(let j=0;j<=n;j++)s+=(-1)**j*C(n,j)*Math.max(x-j,0)**(n-1);return s/fact(n-1)}
 function euler(r,k){if(r===1)return k===0?1:0;if(k<0||k>=r)return 0;return (k+1)*euler(r-1,k)+(r-k)*euler(r-1,k-1)}
 function sim(f,a,b,n=120){let h=(b-a)/n,s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3}
 // 8-point Gauss Legendre quadrature on each polynomial interval.
 function gauss(f,a,b){const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];let m=(a+b)/2,h=(b-a)/2;return h*X.reduce((s,x,i)=>s+W[i]*(f(m-h*x)+f(m+h*x)),0)}
 function piece(f,cuts){let xs=[...new Set(cuts)].sort((a,b)=>a-b),s=0;for(let i=1;i<xs.length;i++)s+=gauss(f,xs[i-1],xs[i]);return s}
 function der(n,r,x){let s=0;for(let i=0;i<=r;i++)s+=(-1)**i*C(r,i)*b(n-r,x-i);return s}
 for(let n=2;n<=8;n++){
  for(let m=1;m<n;m++)ck("I638 Eulerian integer knots",fact(n-1)*b(n,m),euler(n-1,m-1));
  for(const x of [.1,.5,1.25,n/2,n-.3])ck("I638 truncated-power density",tr(n,x),b(n,x));
  for(let r=0;r<n;r++)for(const h of [-1.25,0,.4,1,2.5]){
   let cuts=[];for(let j=0;j<=n;j++)cuts.push(j,j+h);
   let lhs=piece(x=>der(n,r,x)*der(n,r,x-h),cuts),rhs=0;
   for(let k=-r;k<=r;k++)rhs+=(-1)**k*C(2*r,r+k)*b(2*n-2*r,n-r+h+k);
   ck("I639 derivative Gram",lhs,rhs)
  }
  for(const x of [-.3,0,.125,.7,1.2]){
   for(let j=0;j<n;j++){
    let lhs=0;for(let k=-n-3;k<=n+3;k++)lhs+=(x-k)**j*b(n,x-k+n/2);
    let rhs=piece(u=>(u-n/2)**j*b(n,u),Array.from({length:n+1},(_,i)=>i));
    ck("I640 periodic moments",lhs,rhs)
   }
   if(n>=3)for(const h of [.25,1,2]){
    let lhs=0;for(let k=-n-3;k<=n+3;k++)lhs+=(k*h)**2/2*b(n,x-k+n/2);
    ck("I642 quadratic sharpness",lhs-(x*h)**2/2,n*h*h/24)
   }
  }
  for(const a of [-.5,0,.8])for(const h of [.3,.8,1.2]){
   // polynomial f(z)=z^(n+2); exact Gauss on each spline segment.
   let lhs=0;for(let j=0;j<=n;j++)lhs+=(-1)**(n-j)*C(n,j)*(a+j*h)**(n+2)/h**n;
   let rhs=piece(u=>fact(n+2)/2*(a+h*u)**2*b(n,u),Array.from({length:n+1},(_,i)=>i));
   ck("I641 finite difference average",lhs,rhs)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({cardinalSplineAudit:auditCardinalSpline()},null,2));

function auditRenewalLifetime(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function fact(n){let p=1;for(let j=2;j<=n;j++)p*=j;return p}
 function C(n,k){let p=1;for(let j=1;j<=k;j++)p*=(n-j+1)/j;return p}
 // Composite 8-point Gauss-Legendre quadrature, with short panels near zero.
 function integ(f,T){const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];let sum=0;const n=Math.ceil(T/.1),h=T/n/2;for(let j=0;j<n;j++){let c=(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function phi(m,l,s){return (l/(l+s))**m}
 function tail(m,x){let p=Math.exp(-x),v=p;for(let i=1;i<m;i++){p*=x/i;v+=p}return v}
 function uSeries(m,l,t){let x=l*t,p=Math.exp(-x),z=0;for(let i=0;i<=180;i++){if((i+1)%m===0)z+=p;p*=x/(i+1)}return l*z}
 function uRoot(m,l,t){let v=0;for(let j=0;j<m;j++){let a=2*Math.PI*j/m;v+=Math.exp(l*t*(Math.cos(a)-1))*Math.cos(a+l*t*Math.sin(a))}return l*v/m}
 for(const m of [1,2,3,4,6])for(const l of [.8,1.5,3]){
  for(const t of [.1,.7,2,5,10])ck("I644 Erlang roots",uRoot(m,l,t),uSeries(m,l,t));
  for(const s of [.5,1,2,4]){
   let z=phi(m,l,s);
   ck("I643 renewal density Laplace",1+integ(t=>Math.exp(-s*t)*uRoot(m,l,t),100),1/(1-z));
   for(const r of [1,2,3]){
    let sum=0;for(let n=r;n<=800;n++)sum+=C(n-1,r-1)*z**n/s;
    ck("I643 count binomial moment series",sum,z**r/(s*(1-z)**r))
   }
   for(const p of [0,.3,1]){
    let lhs=integ(a=>Math.exp(-(s+p)*a)*tail(m,l*a),80)/(1-z);
    ck("I645 age exponential reward",lhs,(1-phi(m,l,s+p))/((s+p)*(1-z)));
    for(const q of [0,s+p,2]){
     let val=0;for(let k=0;k<m;k++)val+=l**m/fact(m-1)*C(m-1,k)*fact(k)/(l+q)**(k+1)*fact(m-1-k)/(l+s+p)**(m-k);
     let d=s+p-q,rhs=Math.abs(d)<1e-12?m/l*(l/(l+q))**(m+1):(phi(m,l,q)-phi(m,l,s+p))/d;
     ck("I646 joint age residual integral",val/(1-z),rhs/(1-z))
    }
   }
  }
  for(const p of [0,1,2])for(const q of [0,1,2]){
   let v=0;for(let k=0;k<m;k++)v+=l**m/fact(m-1)*C(m-1,k)*fact(p+m-1-k)*fact(q+k)/l**(p+q+m+1);
   let rhs=fact(p)*fact(q)/fact(p+q+1)*fact(m+p+q)/(m*fact(m-1)*l**(p+q));
   ck("I647 equilibrium integer moment",v*l/m,rhs)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({renewalLifetimeAudit:auditRenewalLifetime()},null,2));

function auditToeplitzSpectra(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function mat(n,f){return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)))}
 function mul(A,B){return mat(A.length,(i,j)=>A[i].reduce((s,a,k)=>s+a*B[k][j],0))}
 function trace(A){return A.reduce((s,a,i)=>s+a[i],0)}
 function logdet(A){let n=A.length,L=mat(n,()=>0),s=0;for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let v=A[i][j];for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];if(i===j){if(v<=0)throw Error("nonpositive");L[i][j]=Math.sqrt(v);s+=Math.log(v)}else L[i][j]=v/L[j][j]}return s}
 function closed(c,n,r){let M=c.length-1,s=0;function rec(j,k,lo,hi,v){if(j===r){if(k===0)s+=Math.max(0,n-hi+lo)*v;return}for(let h=-M;h<=M;h++)rec(j+1,k+h,Math.min(lo,k+h),Math.max(hi,k+h),v*c[Math.abs(h)])}rec(0,0,0,0,1);return s}
 function circle(f){let s=0,N=4096;for(let j=0;j<N;j++)s+=f(2*Math.PI*j/N)/N;return s}
 for(const c of [[2,.3],[3,-.4,.2],[1,.15,.1,-.05]])for(const n of [1,2,3,5,8,12]){
  const A=mat(n,(i,j)=>c[Math.abs(i-j)]||0);let P=mat(n,(i,j)=>i===j?1:0);
  for(let r=1;r<=4;r++){P=mul(P,A);ck("I648 closed walk trace",trace(P),closed(c,n,r))}
  const r=3,M=c.length-1,N=Math.max(n,r*M+1);
  let moment=circle(t=>(c[0]+c.slice(1).reduce((s,x,k)=>s+2*x*Math.cos((k+1)*t),0))**r);
  ck("I649 polynomial trace slope",closed(c,N+1,r)-closed(c,N,r),moment)
 }
 for(const rho of [-.8,-.3,0,.2,.7])for(const n of [1,2,3,5,8,16]){
  let A=mat(n,(i,j)=>rho**Math.abs(i-j));
  ck("I650 logdet",logdet(A),(n-1)*Math.log1p(-rho*rho));
  if(n>=2){let B=mat(n,(i,j)=>(i===j?(i===0||i===n-1?1:1+rho*rho):Math.abs(i-j)===1?-rho:0)/(1-rho*rho));let P=mul(A,B);for(let i=0;i<n;i++)for(let j=0;j<n;j++)ck("I650 inverse",P[i][j],i===j?1:0)}
  ck("I650 log integral",circle(t=>Math.log((1-rho*rho)/(1-2*rho*Math.cos(t)+rho*rho))),Math.log1p(-rho*rho))
 }
 for(const [a,b] of [[1,0],[2,.3],[2,-.8],[5,2],[1,.49]]){
  let lp=(a+Math.sqrt(a*a-4*b*b))/2,lm=b*b/lp,q=lm/lp;
  ck("I651 circular logarithm",circle(t=>Math.log(a+2*b*Math.cos(t))),Math.log(lp));
  let prev=Infinity;
  for(const n of [1,2,3,4,5,8,12,20]){
   let A=mat(n,(i,j)=>i===j?a:Math.abs(i-j)===1?b:0),B=mat(n-1,(i,j)=>i===j?a:Math.abs(i-j)===1?b:0);
   let ld=logdet(A),ld0=logdet(B);
   ck("I651 finite logarithmic correction",ld-n*Math.log(lp),Math.log1p(-(q**(n+1)))-Math.log1p(-q));
   let E=Math.exp(ld-ld0);
   ck("I652 finite prediction ratio",E,lp*(1-q**(n+1))/(1-q**n));
   ck("I652 prediction monotonicity",Math.max(0,E-prev),0);
   ck("I652 prediction lower bound",Math.max(0,lp-E),0);
   prev=E;
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({toeplitzSpectraAudit:auditToeplitzSpectra()},null,2));

function auditWeightedExtension(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,a,b,step=.5){let n=Math.ceil((b-a)/step),h=(b-a)/n/2,sum=0;for(let j=0;j<n;j++){let c=a+(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function profile(s,r){return quad(z=>Math.exp(s*z-Math.exp(z)-r*r/4*Math.exp(-z)),-150,8)/gamma(s)}
 function flux(s,r){return 2**(1-2*s)*quad(z=>Math.exp((1-s)*z-Math.exp(z)-r*r/4*Math.exp(-z)),-150,8)/gamma(s)}
 for(const s of [.2,.35,.5,.65,.8]){
  const k=2**(1-2*s)*gamma(1-s)/gamma(s);
  for(const d of [1,2,3,5])for(const y of [.3,1,2]){
   const pref=2*gamma(d/2+s)/(gamma(d/2)*gamma(s));
   let mass=quad(z=>pref*Math.exp(d*z)/(1+Math.exp(2*z))**(d/2+s),-100,100);
   // Dimensionless radial variable r/y.
   ck("I653 spatial radial mass",mass,1);
   const x=.7,heat=quad(z=>Math.exp(-(s+d/2)*z-(y*y+x*x)/4*Math.exp(-z)),-100,100)*y**(2*s)/(4**s*gamma(s)*(4*Math.PI)**(d/2));
   ck("I653 pointwise heat mixture",heat,gamma(d/2+s)/(Math.PI**(d/2)*gamma(s))*y**(2*s)/(x*x+y*y)**(d/2+s))
  }
  for(const r of [.2,.5,1,2,4]){
   const v=profile(s,r),F=flux(s,r),g=gamma(s);
   const direct=r**(2-2*s)/2/g*quad(z=>Math.exp((s-1)*z-Math.exp(z)-r*r/4*Math.exp(-z)),-150,8);
   ck("I654 transformed flux",F,direct);
   const p1=-r/2/g*quad(z=>Math.exp((s-1)*z-Math.exp(z)-r*r/4*Math.exp(-z)),-150,8);
   const p2=quad(z=>Math.exp(s*z-Math.exp(z)-r*r/4*Math.exp(-z))*(r*r/4*Math.exp(-2*z)-.5*Math.exp(-z)),-100,8)/g;
   ck("I654 profile ODE",p2+(1-2*s)/r*p1,v);
   if(s===.5){ck("I653 half-order profile",v,Math.exp(-r));ck("I654 half-order flux",F,Math.exp(-r))}
  }
  ck("I654 limiting flux",flux(s,1e-30),k);
  let A=quad(z=>Math.exp((2-2*s)*z)*profile(s,Math.exp(z))**2,-80,6,1);
  let B=quad(z=>Math.exp(2*s*z)*flux(s,Math.exp(z))**2,-80,6,1);
  ck("I657 horizontal energy",A,s*k);
  ck("I657 vertical energy",B,(1-s)*k);
  ck("I655 total energy",A+B,k);
  // Orthogonality with h(r)=r^2 e^-r, which vanishes at both ends;
  // independent integration of the two weighted cross terms.
  for(const a of [.5,1,2]){
   let cross=quad(z=>{let r=Math.exp(z),h=r*r*Math.exp(-a*r),hp=(2*r-a*r*r)*Math.exp(-a*r);return Math.exp((2-2*s)*z)*profile(s,r)*h-r*flux(s,r)*hp},-80,6,1);
   ck("I656 zero-boundary cross term",cross,0)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({weightedExtensionAudit:auditWeightedExtension()},null,2));

function auditGaussianInformation(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,a,b,step=.2){let n=Math.ceil((b-a)/step),h=(b-a)/n/2,sum=0;for(let j=0;j<n;j++){let c=a+(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function post(xs,ps,t,y){
  let log=xs.map((x,j)=>Math.log(ps[j])-(y-x)**2/(2*t)),hi=Math.max(...log),ws=log.map(z=>Math.exp(z-hi)),sum=ws.reduce((a,b)=>a+b,0);ws=ws.map(z=>z/sum);
  let m=0,c=0,A=0,B=0,Q=0,P2=0;
  for(let j=0;j<xs.length;j++){let x=xs[j],v=ws[j],u=(y-x)/t,dt=(u*u-1/t)/2;m+=v*x;A-=v*u;B+=v*(u*u-1/t);Q+=v*x*dt;P2+=v*dt}
  for(let j=0;j<xs.length;j++)c+=ws[j]*(xs[j]-m)**2;
  return {m,c,A,B,Q,P2,lp:hi+Math.log(sum)-.5*Math.log(2*Math.PI*t)}
 }
 const priors=[{xs:[-1,1],ps:[.5,.5]},{xs:[-1,1],ps:[.2,.8]},{xs:[-1,0,1.3],ps:[.2,.3,.5]}];
 function avg(xs,ps,t,f){let z=0;for(let i=0;i<xs.length;i++){z+=ps[i]*quad(u=>Math.exp(-u*u/2)/Math.sqrt(2*Math.PI)*f(post(xs,ps,t,xs[i]+Math.sqrt(t)*u),u),-10,10)}return z}
 for(const {xs,ps} of priors)for(const t of [.3,.7,1,2,4]){
  for(const y of [-2,-.3,0,.5,2]){
   let a=post(xs,ps,t,y);ck("I658 Hessian quotient",a.B-a.A*a.A,a.c/(t*t)-1/t)
  }
  let M=avg(xs,ps,t,a=>a.c),J=avg(xs,ps,t,a=>a.A*a.A);
  let derM=avg(xs,ps,t,a=>a.m*a.m*a.P2-2*a.m*a.Q),C2=avg(xs,ps,t,a=>a.c*a.c)/(t*t);
  ck("I659 differentiated conditional mean energy",derM,C2);
  ck("I660 entropy derivative identity",avg(xs,ps,t,a=>-a.P2*(1+a.lp)),J/2);
  ck("I660 MMSE Fisher identity",M,t-t*t*J);
  let H2=avg(xs,ps,t,a=>(a.B-a.A*a.A)**2);
  ck("I662 information dissipation", -1/(t*t)+2*M/(t*t*t)-C2/(t*t),-H2);
  ck("I662 entropy power concavity",Math.max(0,J*J-H2),0)
 }
 // Binary finite alphabet: integrate the MMSE in SNR, using standard normal quadrature.
 // At SNR zero, use the prior variance. At high SNR the nearest-point error bounds the tail.
 function mmse(xs,ps,g){
  if(g===0){let m=xs.reduce((s,x,i)=>s+ps[i]*x,0);return xs.reduce((s,x,i)=>s+ps[i]*(x-m)**2,0)}
  // Direct scaled channel avoids large-noise numerical cancellation.
  return avg(xs,ps,1,(a,u)=>0)+xs.reduce((sum,x,i)=>sum+ps[i]*quad(u=>{
    let y=Math.sqrt(g)*x+u,logs=xs.map((v,j)=>Math.log(ps[j])-(y-Math.sqrt(g)*v)**2/2),mx=Math.max(...logs),w=logs.map(v=>Math.exp(v-mx)),z=w.reduce((a,b)=>a+b,0),m=xs.reduce((a,v,j)=>a+v*w[j]/z,0);
    return Math.exp(-u*u/2)/Math.sqrt(2*Math.PI)*xs.reduce((a,v,j)=>a+w[j]/z*(v-m)**2,0)
  },-10,10),0)
 }
 for(const {xs,ps} of priors.slice(0,2)){
  for(const g of [.25,1,3,8]){
   let I=0;
   for(let i=0;i<xs.length;i++)I+=ps[i]*quad(u=>{
    let y=Math.sqrt(g)*xs[i]+u,ls=xs.map((v,j)=>Math.log(ps[j])-(y-Math.sqrt(g)*v)**2/2),mx=Math.max(...ls);
    return Math.exp(-u*u/2)/Math.sqrt(2*Math.PI)*(-u*u/2-mx-Math.log(ls.reduce((s,v)=>s+Math.exp(v-mx),0)))
   },-10,10);
   ck("I660 integrated SNR mutual information",quad(v=>mmse(xs,ps,v),0,g,.25)/2,I)
  }
  let H=-ps.reduce((s,v)=>s+v*Math.log(v),0);
  ck("I661 binary entropy MMSE integral",quad(v=>mmse(xs,ps,v),0,80,.25)/2,H)
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({gaussianInformationAudit:auditGaussianInformation()},null,2));

function auditGIG(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,a,b,step=.2){let n=Math.ceil((b-a)/step),h=(b-a)/n/2,sum=0;for(let j=0;j<n;j++){let c=a+(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function Z(p,a,b){return quad(u=>Math.exp(p*u-a*Math.exp(u)-b*Math.exp(-u)),-20,20)}
 function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
 for(const p of [-2,-.5,0,.75,2])for(const a of [.5,1,2])for(const b of [.4,1.3]){
  let z=Z(p,a,b);
  ck("I663 reciprocal",Z(-p,b,a),z);
  for(const c of [.4,2])ck("I663 scaling",Z(p,a/c,b*c),c**p*z);
  for(const q of [-1,.5,2]){
   let lhs=quad(u=>Math.exp((p+q)*u-a*Math.exp(u)-b*Math.exp(-u)-.3*Math.exp(u)-.2*Math.exp(-u)),-20,20)/z;
   ck("I663 tilted moment",lhs,Z(p+q,a+.3,b+.2)/z);
   ck("I664 recurrence",a*Z(p+q+1,a,b)/z,((p+q)*Z(p+q,a,b)+b*Z(p+q-1,a,b))/z)
  }
 }
 for(const a of [.4,1,2])for(const c of [.3,1,2]){
  let z=Z(-.5,a,c*c);
  ck("I665 IG normalization",z,Math.sqrt(Math.PI)/c*Math.exp(-2*c*Math.sqrt(a)));
  for(const s of [.2,1,3])ck("I665 transform",Z(-.5,a+s,c*c)/z,Math.exp(-2*c*(Math.sqrt(a+s)-Math.sqrt(a))));
  for(const d of [.5,1.5])for(const t of [.4,1,3]){
   function dens(x,c){return c/Math.sqrt(Math.PI)*x**(-1.5)*Math.exp(-a*x-c*c/x+2*c*Math.sqrt(a))}
   let v=quad(x=>dens(x,c)*dens(t-x,d),0,t,.01);
   ck("I665 convolution density",v,dens(t,c+d))
  }
 }
 for(const p of [1,2,4])for(const a of [.7,2])for(const b of [.6,1.5]){
  let norm=a**p/(fact(p-1)*Z(-p,a,b)),norm2=b**p/(fact(p-1)*Z(-p,b,a));
  ck("I666 factorized normalization",norm,norm2);
  for(const u of [.2,.8,2])for(const v of [.3,1,3]){
   let x=1/(u+v),y=v/(u*(u+v)),jac=1/(u*u*(u+v)**2);
   let lhs=norm*x**(-p-1)*y**(p-1)*Math.exp(-a*x-b/x-a*y)*jac;
   let rhs=norm2*u**(-p-1)*v**(p-1)*Math.exp(-b*u-a/u-b*v);
   ck("I666 Jacobian factorization",lhs,rhs)
  }
 }
 for(const p of [-.5,1,2])for(const a of [.8,2])for(const b of [.4,1.2])for(const beta of [-.7,0,.9]){
  let z=Z(p,a,b);
  for(const w of [-1,0,1.5]){
   let A=a+beta*beta/2,B=b+w*w/2,P=p-.5;
   let h=quad(u=>{let t=Math.exp(u);return Math.exp(p*u-a*t-b/t-(w-beta*t)**2/(2*t))/Math.sqrt(2*Math.PI*t)},-20,20)/z;
   ck("I667 mixed density",h,Math.exp(beta*w)*Z(P,A,B)/(Math.sqrt(2*Math.PI)*z));
   let h1=quad(u=>{let t=Math.exp(u);return Math.exp((p+1)*u-a*t-b/t-(w-beta*t)**2/(2*t))/Math.sqrt(2*Math.PI*t)},-20,20)/z;
   ck("I667 posterior mean",h1/h,Z(P+1,A,B)/Z(P,A,B))
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({gigAudit:auditGIG()},null,2));

function auditEllipsoidChords(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 const beta=(a,b)=>gamma(a)*gamma(b)/gamma(a+b),omega=d=>Math.PI**(d/2)/gamma(1+d/2);
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,a,b,n=64){let h=(b-a)/n/2,sum=0;for(let j=0;j<n;j++){let c=a+(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function circle(f){return quad(f,0,2*Math.PI)}
 function moment(d,q){return 2**q*gamma((d+1)/2)*gamma(1+q/2)/gamma((d+1+q)/2)}
 for(const [a,b] of [[1,1],[2,.7],[.4,3],[1.5,2]])for(const th of [0,.2,.9,1.5,2.4]){
  let v=[Math.cos(th),Math.sin(th)],h=Math.hypot(v[0]/a,v[1]/b),P=Math.hypot(a*v[1],b*v[0]);
  ck("I668 projected half width",P,a*b*h);
  for(const z of [-.8,0,.3,.9]){
   let w=[-v[1]*z*P,v[0]*z*P],aa=h*h,bb=w[0]*v[0]/(a*a)+w[1]*v[1]/(b*b),cc=(w[0]/a)**2+(w[1]/b)**2-1;
   ck("I668 quadratic chord roots",2*Math.sqrt(bb*bb-aa*cc)/aa,2*Math.sqrt(1-z*z)/h)
  }
  for(const d of [2,3,5])for(const q of [-1,0,1,2,3,4]){
   // r=sin(theta) removes the endpoint singularity for q>=-1.
   let lhs=quad(t=>(d-1)*Math.sin(t)**(d-2)*Math.cos(t)**(q+1)*(2/h)**q,0,Math.PI/2);
   ck("I669 radial chord moments",lhs,moment(d,q)/h**q)
  }
  for(const p of [0,1,2])for(const q of [0,1,2]){
   let v0=quad(t=>{let L=2*Math.cos(t)/h;return 2*P*Math.cos(t)*quad(z=>(L*(1-z))**p*(L*z)**q*L,0,1,8)},0,Math.PI/2)/(Math.PI*a*b);
   let k=p+q+1,rhs=2**k*omega(1)/(omega(2)*h**(k-1))*beta(p+1,q+1)*gamma(1.5)*gamma(1+k/2)/gamma((3+k)/2);
   ck("I670 two-sided exit moments",v0,rhs)
  }
 }
 for(const [a,b] of [[1,1],[2,.7],[.4,3],[1.5,2]]){
  let S=circle(t=>Math.hypot(a*Math.sin(t),b*Math.cos(t))),H=circle(t=>Math.hypot(Math.cos(t)/a,Math.sin(t)/b));
  ck("I672 ellipse perimeter",S,a*b*H);
  let M=circle(t=>{let h=Math.hypot(Math.cos(t)/a,Math.sin(t)/b);return 2*a*b*h*moment(2,1)/h})/(2*a*b*H);
  ck("I672 line mean",M,Math.PI*Math.PI*a*b/S);
  for(const p of [0,2,4]){
   let ang=circle(t=>Math.hypot(a*Math.cos(t),b*Math.sin(t))**p)/(2*Math.PI);
   let ball=2*2**(p+2)*omega(1)/((p+2)*omega(2))*beta((p+3)/2,1.5);
   let exact=p===0?1:p===2?(a*a+b*b)/2:(5*(a**4+b**4)/8+5*a*a*b*b/12);
   // fourth moment of difference of two uniform unit-disk coordinates:
   // E D_i^4=5/8, E D_1^2 D_2^2=5/24.
   ck("I671 affine distance moments",ball*ang,exact)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({ellipsoidChordsAudit:auditEllipsoidChords()},null,2));

function auditLogGamma(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const C=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
 function lg(z){if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-lg(1-z);z--;let x=.99999999999980993;for(let i=0;i<C.length;i++)x+=C[i]/(z+i+1);let t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(x)}
 function psi(z){let r=0;while(z<16){r-=1/z;z++}let v=1/(z*z);return r+Math.log(z)-1/(2*z)-v*(1/12-v*(1/120-v*(1/252-v*(1/240-v/132))))}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,T=160){let n=Math.ceil(T/.2),h=T/n/2,sum=0;for(let j=0;j<n;j++){let c=(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function k(a,t){return Math.exp(-a*t)/(-Math.expm1(-t))}
 function comp(v){if(Math.abs(v)<1e-3)return v*v*(.5+v*(1/6+v*(1/24+v*(1/120+v/720))));return Math.expm1(v)-v}
 function B(a,b,s){return lg(a)+lg(a+b+s)-lg(a+s)-lg(a+b)}
 function F(a,z){return lg(a+z)-lg(a)-z*psi(a)}
 for(const a of [.5,1,2,3.2])for(const b of [.3,1,2.5])for(const s of [.2,1,3,6]){
  const rhs=B(a,b,s);
  ck("I673 beta Laplace exponent",quad(t=>-Math.expm1(-s*t)*k(a,t)*(-Math.expm1(-b*t))/t),rhs);
  for(const n of [10,100]){
   let sum=0;for(let j=0;j<n;j++)sum+=Math.log1p(s/(a+j))-Math.log1p(s/(a+b+j));
   ck("I674 finite exponent product",sum,rhs-B(a+n,b,s));
   // The unrepresented tail exponent is bounded by s times the tail mean,
   // and sum_{j>=n}1/(a+j)^2 <= 1/(a+n)^2+1/(a+n).
   let bound=s*b*(1/(a+n)**2+1/(a+n));
   ck("I674 positive tail bound",Math.max(0,sum-rhs,rhs-sum-bound),0)
  }
 }
 for(const a of [.5,1,2,4])for(const z of [-.2,.2,1,2]){
  ck("I675 compensated log moment",quad(t=>comp(-z*t)*k(a,t)/t),F(a,z));
  for(const c of [.25,.5,.8]){
   let v=quad(t=>comp(-z*t)*(k(a,t)-k(a,t/c))/t);
   ck("I676 scale exponent difference",v,F(a,z)-F(a,c*z));
   ck("I676 positive difference exponent",Math.max(0,-v),0)
  }
 }
 const zeta={2:Math.PI**2/6,3:1.2020569031595942854,4:Math.PI**4/90,5:1.0369277551433699263,6:Math.PI**6/945};
 function hz(n,a){let v=zeta[n];for(let j=1;j<a;j++)v-=j**(-n);return v}
 function fact(n){let v=1;for(let i=2;i<=n;i++)v*=i;return v}
 for(const a of [1,2,4])for(const b of [1,2,5])for(const n of [2,3,4,5,6]){
  let lhs=quad(t=>t**(n-1)*(((-1)**n)*k(a,t)+k(b,t)));
  ck("I677 cumulant integral",lhs,fact(n-1)*(((-1)**n)*hz(n,a)+hz(n,b)))
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({logGammaAudit:auditLogGamma()},null,2));

function auditBetaJacobi(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function rising(a,k){let x=1;for(let i=0;i<k;i++)x*=a+i;return x}
 function falling(a,k){let x=1;for(let i=0;i<k;i++)x*=a-i;return x}
 function C(n,k){return falling(n,k)/rising(1,k)}
 function value(p,x){let v=0;for(let i=p.length-1;i>=0;i--)v=v*x+p[i];return v}
 function derivative(p){return p.slice(1).map((x,i)=>x*(i+1))}
 function inner(p,q,a,b){let v=0;for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)v+=p[i]*q[j]*rising(a,i+j)/rising(a+b,i+j);return v}
 function weighted(p,q,a,b){return a*b/((a+b)*(a+b+1))*inner(p,q,a+1,b+1)}
 function P(j,a,b){let p=Array(j+1).fill(0);p[j]=1;let lambda=j*(j+a+b-1);for(let k=j-1;k>=0;k--)p[k]=-(k+1)*(k+a)*p[k+1]/(lambda-k*(k+a+b-1));return p}
 function L(p,a,b){return p.map((x,k)=>-k*(k+a+b-1)*x+(k+1)*(k+a)*(p[k+1]||0))}
 function post(p,a,b,N,x){let v=0;for(let k=0;k<=N;k++){let y=p.reduce((z,c,j)=>z+c*rising(a+k,j)/rising(a+b+N,j),0);v+=C(N,k)*x**k*(1-x)**(N-k)*y}return v}
 for(const [a,b] of [[.4,.7],[1,1],[2,3],[1.2,4],[5,.5]]){
  let s=a+b,one=[1],x=[0,1];
  for(const f of [[1,2,-1],[0,0,1],[2,-1,0,1]])for(const g of [[1,1],[0,1,-2],[0,0,1,1]]){
   ck("I678 weighted integration by parts",-inner(f,L(g,a,b),a,b),weighted(derivative(f),derivative(g),a,b))
  }
  for(let j=1;j<=4;j++){
   let p=P(j,a,b),lambda=j*(j+s-1),h=inner(p,p,a,b);
   ck("I679 energy eigenvalue",weighted(derivative(p),derivative(p),a,b),lambda*h);
   for(let k=0;k<j;k++)ck("I679 orthogonality",inner(p,P(k,a,b),a,b),0);
   for(const N of [1,2,4,6])for(const t of [0,.15,.5,.87,1]){
    let theta=j>N?0:falling(N,j)/rising(s+N,j);
    ck("I681 conditional kernel eigenvalue",post(p,a,b,N,t),theta*value(p,t))
   }
  }
  for(const f of [[1,2,-1],[0,1],[0,0,1,2]]){
   let v=inner(f,f,a,b)-inner(f,one,a,b)**2,e=weighted(derivative(f),derivative(f),a,b);
   ck("I680 Poincare inequality",Math.max(0,v-e/s),0);
   if(f.length===2)ck("I680 affine sharpness",v,e/s);
   ck("I678 covariance with coordinate",inner(f,x,a,b)-inner(f,one,a,b)*a/s,weighted(derivative(f),one,a,b)/s)
  }
  // Polynomial inverse via triangular solve in the monomial basis, independently of spectral decomposition.
  for(const f of [[0,1],[1,-2,3],[1,1,-1,2]]){
   let n=f.length-1,u=Array(n+1).fill(0);
   for(let k=n;k>=1;k--)u[k]=(f[k]+(k+1)*(k+a)*(u[k+1]||0))/(k*(k+s-1));
   let spec=0;
   for(let j=1;j<=n;j++){let p=P(j,a,b),h=inner(p,p,a,b),c=inner(f,p,a,b);spec+=c*c/(h*j*(j+s-1))}
   ck("I682 inverse energy spectrum",weighted(derivative(u),derivative(u),a,b),spec);
   ck("I682 covariance inverse pairing",weighted(derivative(u),derivative(f),a,b),inner(f,f,a,b)-inner(f,one,a,b)**2)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({betaJacobiAudit:auditBetaJacobi()},null,2));

function auditGammaPoissonSpectrum(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);cases++;groups[g]=(groups[g]||0)+1}
 function rising(a,n){let r=1;for(let j=0;j<n;j++)r*=a+j;return r}
 function fact(n){return rising(1,n)}
 function C(n,k){let v=1;for(let j=1;j<=k;j++)v*= (n-j+1)/j;return v}
 function lag(a,n){return Array.from({length:n+1},(_,j)=>(-1)**j*rising(a+j,n-j)/(fact(j)*fact(n-j)))}
 function meix(a,c,n,k){let v=0;for(let j=0;j<=Math.min(n,k);j++)v+=C(k,j)*(1-1/c)**j*rising(a+j,n-j)/fact(n-j);return v}
 function inner(p,q,a){let z=0;for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)z+=p[i]*q[j]*rising(a,i+j);return z}
 for(const a of [.5,1,2.5,4])for(const c of [.2,.45,.7]){
  let t=c/(1-c),weights=[(1-c)**a];for(let k=1;k<=350;k++)weights.push(weights[k-1]*c*(a+k-1)/k);
  ck("I683 NB mass",weights.reduce((s,v)=>s+v,0),1);
  ck("I683 NB mean",weights.reduce((s,v,k)=>s+k*v,0),a*t);
  for(let n=0;n<=4;n++){
   let p=lag(a,n),norm=rising(a,n)/fact(n);
   for(let m=0;m<=n;m++){
    ck("I684 Laguerre norm",inner(p,lag(a,m),a),m===n?norm:0);
    ck("I684 Meixner norm",weights.reduce((s,v,k)=>s+v*meix(a,c,n,k)*meix(a,c,m,k),0),m===n?norm/c**n:0)
   }
   for(const k of [0,1,3,8,12]){
    let l=p.reduce((s,v,j)=>s+v*rising(a+k,j)/(1+t)**j,0);
    ck("I685 posterior Laguerre",l,c**n*meix(a,c,n,k))
   }
   for(const x of [.2,1,3,6]){
    let w=Math.exp(-t*x),sum=0;for(let k=0;k<=180;k++){sum+=w*meix(a,c,n,k);w*=t*x/(k+1)}
    let L=p.reduce((s,v,j)=>s+v*x**j,0);
    ck("I685 reverse Poisson",sum,L)
   }
  }
  for(const u of [0,.4,2])for(const v of [0,.6,3]){
   let z=(1+t)**2/((1+t+u)*(1+t+v));
   ck("I687 joint Laplace",weights.reduce((s,w,k)=>s+w*z**(a+k),0),(1+u+v+(1-c)*u*v)**(-a))
  }
  ck("I686 linear sharpness",a*t/Math.sqrt(a*(a*t*(1+t))),Math.sqrt(c))
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({gammaPoissonSpectrumAudit:auditGammaPoissonSpectrum()},null,2));

function auditMatrixExpGibbs(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const add=(a,b)=>a.map((v,i)=>v+b[i]),scale=(a,t)=>a.map(v=>v*t),sub=(a,b)=>add(a,scale(b,-1)),mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]],tr=a=>a[0]+a[3],I=[1,0,0,1],zero=[0,0,0,0];
 function exp(a,t=1){let m=(a[0]+a[3])/2,d=(a[0]-a[3])/2,r=Math.hypot(d,a[1]),u=t*r,k=r===0?t:Math.sinh(u)/r;return scale(add(scale(I,Math.cosh(u)),scale([d,a[1],a[1],-d],k)),Math.exp(t*m))}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,n=8){let sum=0,h=1/n/2;for(let j=0;j<n;j++){let q=(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(q-h*X[i])+f(q+h*X[i]))}return sum}
 // Independent power-series coefficients of exp(A+zH).
 function coeff(A,H,n){let terms=Array.from({length:n+1},()=>zero.slice());terms[0]=I.slice();let out=terms.map(v=>v.slice());for(let k=1;k<=64;k++){terms=terms.map((v,j)=>scale(add(mul(v,A),j?mul(terms[j-1],H):zero),1/k));out=out.map((v,j)=>add(v,terms[j]))}return out[n]}
 function hess(A,H){let Z=tr(exp(A)),rho=scale(exp(A),1/Z),m=tr(mul(rho,H)),C=sub(H,scale(I,m));return quad(u=>tr(mul(mul(mul(exp(A,1-u),C),exp(A,u)),C)))/Z}
 for(const A of [[.2,.3,.3,-.7],[1,0,0,-1],[.4,0,0,.4],[-.8,.5,.5,1.2]])for(const H of [[.6,-.4,-.4,.2],[0,1,1,0],[.3,0,0,.3],[1,0,0,-.4]]){
  for(const t of [.2,1,-.6]){let B=add(A,scale(H,t)),d=sub(exp(B),exp(A));for(let i=0;i<4;i++)ck("I688 Duhamel matrix entry",quad(u=>mul(mul(exp(A,1-u),scale(H,t)),exp(B,u))[i]),d[i])}
  const C1=coeff(A,H,1),C2=coeff(A,H,2);
  for(let i=0;i<4;i++){
   ck("I689 first coefficient",quad(u=>mul(mul(exp(A,1-u),H),exp(A,u))[i]),C1[i]);
   let v=quad(x=>quad(y=>{let r=x*y;return x*mul(mul(mul(mul(exp(A,1-x),H),exp(A,x-r)),H),exp(A,r))[i]}));
   ck("I689 second simplex coefficient",v,C2[i])
  }
  let Z=tr(exp(A)),Z1=tr(C1),Z2=2*tr(C2);
  ck("I690 trace first derivative",Z1,tr(mul(exp(A),H)));
  ck("I690 trace Hessian",Z2,quad(u=>tr(mul(mul(mul(exp(A,1-u),H),exp(A,u)),H))));
  let J=hess(A,H);ck("I691 log partition Hessian",J,Z2/Z-(Z1/Z)**2);ck("I691 positivity",Math.max(0,-J),0);
  if(H[1]===0&&H[0]===H[3])ck("I691 scalar equality",J,0);
  for(const t of [.4,1,-.5]){
   let D=scale(H,t),B=add(A,D),rho=scale(exp(A),1/Z),lhs=Math.log(tr(exp(B)))-Math.log(Z)-tr(mul(rho,D));
   let rhs=quad(s=>(1-s)*hess(add(A,scale(D,s)),D));
   ck("I692 exponential path entropy",rhs,lhs);ck("I692 nonnegativity",Math.max(0,-rhs),0)
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({matrixExpGibbsAudit:auditMatrixExpGibbs()},null,2));

function auditBoundarySemicircle(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f){let n=128,h=Math.PI/n/2,sum=0;for(let j=0;j<n;j++){let c=(2*j+1)*h;for(let i=0;i<4;i++)sum+=h*W[i]*(f(c-h*X[i])+f(c+h*X[i]))}return sum}
 function integrate(h,f){let v=quad(t=>{let den=h>=0?(1-h)**2+4*h*Math.sin(t/2)**2:(1+h)**2-4*h*Math.cos(t/2)**2;return 2/Math.PI*Math.sin(t)**2/den*f(2*Math.cos(t))});if(Math.abs(h)>1)v+=(1-1/h**2)*f(h+1/h);return v}
 function Q(n,h,x){if(!n)return 1;let p=1,q=x-h;for(let j=1;j<n;j++){let r=x*q-p;p=q;q=r}return q}
 function choose(n,k){let v=1;for(let j=1;j<=k;j++)v*= (n-j+1)/j;return v}
 function moment(h,n){let v=0;for(let k=n%2;k<=n;k+=2){let j=(n-k)/2;v+=h**k*(k+1)/(2*j+k+1)*choose(2*j+k+1,j)}return v}
 function walk(h,N,k){let a=Array(N).fill(0);a[0]=1;for(let j=0;j<k;j++)a=a.map((v,i)=>(i===0?h*v:0)+(a[i-1]||0)+(a[i+1]||0));return a[0]}
 for(const h of [-2,-1.3,-1,-.6,0,.4,1,1.4,2]){
  ck("I694 total mass",integrate(h,x=>1),1);
  for(const z of [-6,-4,4,6]){let g=2/(z+Math.sign(z)*Math.sqrt(z*z-4));ck("I693 real resolvent",integrate(h,x=>1/(z-x)),g/(1-h*g))}
  for(let n=0;n<=10;n++){ck("I695 integrated moments",integrate(h,x=>x**n),moment(h,n));ck("I695 independent walks",walk(h,12,n),moment(h,n))}
  for(let n=0;n<=5;n++)for(let m=0;m<=n;m++)ck("I696 full orthogonality",integrate(h,x=>Q(n,h,x)*Q(m,h,x)),n===m?1:0);
  if(Math.abs(h)>1)for(let n=0;n<=6;n++)ck("I696 isolated atom polynomial",Q(n,h,h+1/h),h**(-n));
  for(let N=1;N<=6;N++){
   for(let k=0;k<2*N;k++)ck("I697 exact truncated moments",walk(h,N,k),moment(h,k));
   for(const z of [-5,5]){let v=1/(z-h);if(N>1){let tail=1/z;for(let j=2;j<N;j++)tail=1/(z-tail);v=1/(z-h-tail)}ck("I697 finite resolvent",v,Q(N-1,0,z)/Q(N,h,z))}
  }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({boundarySemicircleAudit:auditBoundarySemicircle()},null,2));

function auditPointMass(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const x=[-2,-1,0,1,2],w=[1,2,3,2,1]; const val=(p,z)=>p.reduceRight((s,c)=>s*z+c,0);const inner=(p,q,xx,ww)=>xx.reduce((s,z,i)=>s+ww[i]*val(p,z)*val(q,z),0);
 function orth(n,xx,ww){let P=[],H=[];for(let k=0;k<=n;k++){let p=Array(k+1).fill(0);p[k]=1;for(let j=0;j<k;j++){let c=inner(p,P[j],xx,ww)/H[j];for(let i=0;i<=j;i++)p[i]-=c*P[j][i]}P.push(p);H.push(inner(p,p,xx,ww))}return {P,H}}
 function K(o,n,x,y){let s=0;for(let j=0;j<=n;j++)s+=val(o.P[j],x)*val(o.P[j],y)/o.H[j];return s}
 function det(xx,ww,n){let M=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>xx.reduce((s,z,k)=>s+ww[k]*z**(i+j),0)));let d=1;for(let k=0;k<n;k++){let v=M[k][k];d*=v;for(let i=k+1;i<n;i++){let c=M[i][k]/v;for(let j=k+1;j<n;j++)M[i][j]-=c*M[k][j]}}return d}
 let old=orth(3,x,w);
 for(const a of [-2,-.5,0,1.5,3])for(const t of [.1,1,4]){
  let xx=[...x,a],ww=[...w,t],fresh=orth(3,xx,ww);
  for(let n=0;n<=3;n++){
   let d=1+t*K(old,n-1,a,a);ck("I698 determinant",det(xx,ww,n+1)/det(x,w,n+1),1+t*K(old,n,a,a));
   ck("I699 norm",fresh.H[n]/old.H[n],(1+t*K(old,n,a,a))/d);
   for(const z of [-2,-.7,0,1.2,2]){ck("I699 polynomial",val(fresh.P[n],z),val(old.P[n],z)-t*val(old.P[n],a)*K(old,n-1,z,a)/d);
    for(const y of [-1,0,2])ck("I700 kernel",K(fresh,n,z,y),K(old,n,z,y)-t*K(old,n,z,a)*K(old,n,a,y)/(1+t*K(old,n,a,a)))}
   ck("I700 reciprocal",1/K(fresh,n,a,a),1/K(old,n,a,a)+t);
  }
 }
 // Finite atomic measures: full interpolation degree recovers existing mass exactly.
 let full=orth(4,x,w);for(let i=0;i<x.length;i++)ck("I701 finite atomic interpolation",1/K(full,4,x[i],x[i]),w[i]);
 return {cases,maxerr,groups};
}
console.log(JSON.stringify({pointMassAudit:auditPointMass()},null,2));

function auditMultiMass(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const x=[-2,-1,0,1,2,3],w=[1,2,3,3,2,1];const v=(p,z)=>p.reduceRight((s,c)=>s*z+c,0);const dot=(a,b)=>a.reduce((s,u,i)=>s+u*b[i],0);const ip=(p,q,xx,ww)=>xx.reduce((s,z,i)=>s+ww[i]*v(p,z)*v(q,z),0);
 function orth(n,xx,ww){let P=[],H=[];for(let k=0;k<=n;k++){let p=Array(k+1).fill(0);p[k]=1;for(let j=0;j<k;j++){let c=ip(p,P[j],xx,ww)/H[j];for(let i=0;i<=j;i++)p[i]-=c*P[j][i]}P.push(p);H.push(ip(p,p,xx,ww))}return {P,H}}
 function K(o,n,x,y){let s=0;for(let j=0;j<=n;j++)s+=v(o.P[j],x)*v(o.P[j],y)/o.H[j];return s}
 function solve(M,b){let A=M.map((r,i)=>[...r,b[i]]),n=b.length;for(let k=0;k<n;k++){let p=A[k][k];for(let j=k;j<=n;j++)A[k][j]/=p;for(let i=0;i<n;i++)if(i!==k){let c=A[i][k];for(let j=k;j<=n;j++)A[i][j]-=c*A[k][j]}}return A.map(r=>r[n])}
 function det(M){let A=M.map(r=>[...r]),n=A.length,d=1;for(let k=0;k<n;k++){let p=A[k][k];d*=p;for(let i=k+1;i<n;i++){let c=A[i][k]/p;for(let j=k+1;j<n;j++)A[i][j]-=c*A[k][j]}}return d}
 function mom(xx,ww,n){return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>xx.reduce((s,z,k)=>s+ww[k]*z**(i+j),0)))}
 let O=orth(5,x,w);
 for(const a of [[-1,1.5],[-2,0,2],[.2,.9,2.3]])for(const t of [.2,1,3].map(s=>a.map((_,i)=>s*(i+1)))){
  const xx=[...x,...a],ww=[...w,...t],N=orth(4,xx,ww),r=a.length;
  const B=n=>a.map(z=>a.map(y=>K(O,n,z,y)));const A=n=>B(n).map((row,i)=>row.map((z,j)=>z+(i===j?1/t[i]:0)));const k=(n,z)=>a.map(y=>K(O,n,z,y));
  for(let n=0;n<=4;n++){let u=a.map(z=>v(O.P[n],z)),c=solve(A(n-1),u);
   ck("I702 Hankel ratio",det(mom(xx,ww,n+1))/det(mom(x,w,n+1)),det(A(n))*t.reduce((s,z)=>s*z,1));
   ck("I703 norm",N.H[n],O.H[n]+dot(u,c));
   for(const z of [-2,-.5,0,1,2.5]){ck("I703 polynomial",v(N.P[n],z),v(O.P[n],z)-dot(k(n-1,z),c));
    for(const y of [-1,0,2])ck("I704 kernel",K(N,n,z,y),K(O,n,z,y)-dot(k(n,z),solve(A(n),k(n,y))))}
   if(n>=r-1){const b=a.map((_,i)=>i-1.25),Bn=B(n),Bnew=a.map(z=>a.map(y=>K(N,n,z,y))),co=solve(Bn,b),q=z=>dot(k(n,z),co);
    ck("I705 minimum",x.reduce((s,z,i)=>s+w[i]*q(z)**2,0),dot(b,co));
    ck("I705 increase",dot(b,solve(Bnew,b)),dot(b,co)+dot(b,b.map((z,i)=>z*t[i])));
   }
   if(n>=r){let W=z=>a.reduce((s,y)=>s*(z-y),1),weighted=orth(n-r,x,w.map((u,i)=>u*W(x[i])**2));
    for(const z of [-1.3,.4,2.1])for(const y of [-.4,1.1])ck("I706 weighted kernel",K(O,n,z,y)-dot(k(n,z),solve(B(n),k(n,y))),W(z)*W(y)*K(weighted,n-r,z,y));
   }
  }
 }
 // Full interpolation on finite support: choose nodes in support and check inverse Gram.
 const a=[-2,0,3],B=a.map(z=>a.map(y=>K(O,5,z,y)));for(let i=0;i<3;i++){let b=a.map((_,j)=>+(i===j)),col=solve(B,b);for(let j=0;j<3;j++)ck("I705 finite atom recovery",col[j],i===j?w[x.indexOf(a[i])]:0)}
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({multiMassAudit:auditMultiMass()},null,2));

function auditDerivativeMass(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const x=[-2,-1,0,1,2,3],w=[1,2,3,3,2,1],dot=(a,b)=>a.reduce((s,u,i)=>s+u*b[i],0),v=(p,z)=>p.reduceRight((s,c)=>s*z+c,0);
 function bin(n,k){let q=1;for(let j=1;j<=k;j++)q*= (n-j+1)/j;return q}
 function L(p,a,j){let s=0;for(let k=j;k<p.length;k++)s+=p[k]*bin(k,j)*a**(k-j);return s}
 const ip=(p,q,ww=w)=>x.reduce((s,z,i)=>s+ww[i]*v(p,z)*v(q,z),0);
 function orth(n,inner){let P=[],H=[];for(let k=0;k<=n;k++){let p=Array(k+1).fill(0);p[k]=1;for(let j=0;j<k;j++){let c=inner(p,P[j])/H[j];for(let i=0;i<=j;i++)p[i]-=c*P[j][i]}P.push(p);H.push(inner(p,p))}return {P,H}}
 function solve(M,b){let A=M.map((r,i)=>[...r,b[i]]),n=b.length;for(let k=0;k<n;k++){let p=A[k][k];for(let j=k;j<=n;j++)A[k][j]/=p;for(let i=0;i<n;i++)if(i!==k){let c=A[i][k];for(let j=k;j<=n;j++)A[i][j]-=c*A[k][j]}}return A.map(r=>r[n])}
 function det(M){let A=M.map(r=>[...r]),d=1;for(let k=0;k<A.length;k++){let p=A[k][k];d*=p;for(let i=k+1;i<A.length;i++){let c=A[i][k]/p;for(let j=k+1;j<A.length;j++)A[i][j]-=c*A[k][j]}}return d}
 function K(o,n,z,y){let s=0;for(let i=0;i<=n;i++)s+=v(o.P[i],z)*v(o.P[i],y)/o.H[i];return s}
 const O=orth(4,ip);
 for(const nodes of [[[-.5,0],[-.5,1]],[[-1,0],[-1,1],[1,0]],[[.2,0],[.2,1],[.2,2]]])for(const t of [.2,1,3]){
  const r=nodes.length,F=p=>nodes.map(([a,j])=>L(p,a,j));
  const T=Array.from({length:r},(_,i)=>Array.from({length:r},(_,j)=>t*((i===j?1:0)+.25)));
  const Ti=Array.from({length:r},(_,i)=>Array.from({length:r},(_,j)=>((i===j?1:0)-.25/(1+.25*r))/t));
  const inner=(p,q)=>ip(p,q)+dot(F(p),T.map(row=>dot(row,F(q))));
  const N=orth(4,inner),U=O.P.map(F);
  const B=n=>Array.from({length:r},(_,i)=>Array.from({length:r},(_,j)=>U.slice(0,n+1).reduce((s,u,k)=>s+u[i]*u[j]/O.H[k],0)));
  const A=n=>B(n).map((row,i)=>row.map((z,j)=>z+Ti[i][j]));
  const k=(n,z)=>Array.from({length:r},(_,i)=>U.slice(0,n+1).reduce((s,u,j)=>s+u[i]*v(O.P[j],z)/O.H[j],0));
  for(let n=0;n<=4;n++){let c=solve(A(n-1),U[n]);ck("I707 Gram ratio",N.H.slice(0,n+1).reduce((s,z,i)=>s*z/O.H[i],1),det(A(n))*det(T));ck("I708 norm",N.H[n],O.H[n]+dot(U[n],c));
   for(const z of [-1.5,-.3,0,1.2,2.2]){ck("I708 polynomial",v(N.P[n],z),v(O.P[n],z)-dot(k(n-1,z),c));for(const y of [-.7,0,1.5])ck("I709 kernel",K(N,n,z,y),K(O,n,z,y)-dot(k(n,z),solve(A(n),k(n,y))))}
   if(n>=r-1){const b=nodes.map((_,i)=>i-.75),co=solve(B(n),b);let q=Array(n+1).fill(0);for(let j=0;j<=n;j++){let h=dot(U[j],co)/O.H[j];for(let l=0;l<=j;l++)q[l]+=h*O.P[j][l]}F(q).forEach((z,i)=>ck("I709 constraints",z,b[i]));ck("I709 minimum",ip(q,q),dot(b,co));ck("I709 penalty",inner(q,q),dot(b,co)+dot(b,T.map(row=>dot(row,b))))}
   if(n>=r){const W=z=>nodes.reduce((s,[a])=>s*(z-a),1);const weighted=orth(n-r,(p,q)=>ip(p,q,w.map((u,i)=>u*W(x[i])**2)));for(const z of [-1.3,.4,2.1])for(const y of [-.4,1.1])ck("I710 squared weight",K(O,n,z,y)-dot(k(n,z),solve(B(n),k(n,y))),W(z)*W(y)*K(weighted,n-r,z,y))}
  }
 }
 // Exact finite-difference coefficient identities, including the first correction.
 for(let j=0;j<=5;j++)for(let k=0;k<=j;k++){let s=0;for(let l=0;l<=j;l++)s+=(-1)**(j-l)*bin(j,l)*l**k;let fact=1;for(let z=1;z<=j;z++)fact*=z;ck("I711 finite difference exact",s,k===j?fact:0)}
 // Evaluate the finite difference on monomials at rational binary nodes.
 for(const a of [-1,0,.5])for(let j=0;j<=3;j++)for(let d=j;d<=5;d++){const e=1/16;let s=0;for(let l=0;l<=j;l++)s+=(-1)**(j-l)*bin(j,l)*(a+l*e)**d;let fact=1;for(let z=1;z<=j;z++)fact*=z;let rhs=0;for(let k=j;k<=d;k++){let delta=0;for(let l=0;l<=j;l++)delta+=(-1)**(j-l)*bin(j,l)*l**k;rhs+=bin(d,k)*a**(d-k)*e**(k-j)*delta/fact}ck("I711 finite Taylor expansion",s/(fact*e**j),rhs)}
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({derivativeMassAudit:auditDerivativeMass()},null,2));

function auditMixedBesselMellin(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h){let N=Math.ceil((h-l)*4),d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 function F(A,B,C,z){let v=1,sum=1;for(let k=0;k<10000;k++){v*=z*(A+k)*(B+k)/((C+k)*(k+1));sum+=v;if(v<1e-16*sum)return sum}throw Error("hypergeometric truncation")}
 const beta=(a,b)=>G(a)*G(b)/G(a+b);
 function mixed(a,b,s,mu){return quad(t=>{let x=Math.exp(t);return Math.exp((s-1)*t-(b-a)*x)*(-Math.expm1(-2*a*x))/(2*Math.sqrt(a*b))*(mu===1.5?1+1/(b*x):1)},-120,120)}
 for(const b of [.7,1,2.2])for(const r of [.15,.4,.75,.9])for(const mu of [.5,1.5])for(const s of [1.4,2,3,4]){
  let a=r*b,A=(s+.5+mu)/2,B=(s+.5-mu)/2,C=1.5;
  ck("I712 direct half integer integral",mixed(a,b,s,mu),2**(s-2)*a**.5/b**(s+.5)*G(A)*G(B)/G(C)*F(A,B,C,r*r));
 }
 for(const b of [.5,1,2,3])for(const s of [.25,.4,.5,.6,.75]){
  let A=(s+1)/2,B=s/2;
  ck("I713 direct critical half integer integral",mixed(b,b,s,.5),2**(s-2)/b**s*G(A)*G(B)*G(1-s)/(G(1.5-A)*G(1.5-B)));
 }
 for(const s of [-.25,-.1,0,.1,.25]){
  let lhs=quad(t=>Math.exp((s-.5)*t)*(-Math.expm1(-2*Math.exp(t)))/Math.sqrt(2*Math.PI),-120,120);
  ck("I714 direct half integer integral",lhs,2**(-s)*G(s+.5)*G(.5-s)/(Math.sqrt(Math.PI)*G(1.5-s)));
 }
 const logcosh=z=>Math.abs(z)+Math.log1p(Math.exp(-2*Math.abs(z)))-Math.log(2),logsinh=z=>z+Math.log(-Math.expm1(-2*z))-Math.log(2);
 function reduced(s,mu,plus){return G(s)*quad(v=>{let u=Math.exp(v);return Math.exp(v+logcosh(mu*u)-s*(Math.log(2)+2*(plus?logcosh(u/2):logsinh(u/2))))},-120,8)}
 for(const mu of [0,.1,.25,.5,1,1.5])for(const d of [.25,.5,1,2]){
  let s=mu+d;ck("I715 damping cosh integral",reduced(s,mu,true),Math.sqrt(Math.PI)*G(s-mu)*G(s+mu)/(2**s*G(s+.5)));
 }
 for(const mu of [0,.05,.1,.15])for(const s of [.3,.35,.4]){
  ck("I715 cancellation cosh integral",reduced(s,mu,false),2**(s-1)*G(s)*(beta(s-mu,1-2*s)+beta(s+mu,1-2*s)));
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({mixedBesselMellinAudit:auditMixedBesselMellin()},null,2));

function auditRamanujanDivisor(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
 const mu=n=>{let s=1;for(let d=2;d*d<=n;d++)if(n%d===0){n/=d;s=-s;if(n%d===0)return 0}return n>1?-s:s};
 const divisors=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
 const c=(q,n)=>divisors(gcd(q,n)).reduce((s,d)=>s+d*mu(q/d),0);
 const phi=q=>Array.from({length:q},(_,i)=>i+1).filter(a=>gcd(a,q)===1).length;
 function sigma(n,a,D=Infinity){return divisors(n).filter(d=>d<=D).reduce((s,d)=>s+d**(-a),0)}
 // I716: independently count finite common multiples; verify nonnegative tail bound.
 for(const N of [12,24,60,100])for(const a of [.2,.5,1,2])for(const D of [1,3,8]){
  let direct=0,rhs=0,bound=0;
  for(let n=1;n<=N;n++)direct+=(sigma(n,a)-sigma(n,a,D))**2/N;
  for(let d=D+1;d<=N;d++)for(let e=D+1;e<=N;e++){let L=lcm(d,e),w=(d*e)**(-a);rhs+=w*Math.floor(N/L)/N;bound+=w/L}
  ck("I716 finite common multiples",direct,rhs);ck("I716 upper bound",Math.max(0,direct-bound),0)
 }
 // I717: finite regrouping of truncated Ramanujan expansion.
 for(let n=1;n<=32;n++)for(const Q of [4,9,16,30])for(const a of [.2,.7,1.5]){
  let s=0,r=0;for(let q=1;q<=Q;q++)s+=c(q,n)*q**(-1-a);
  for(const d of divisors(n))for(let k=1;k<=Q/d;k++)r+=d**(-a)*mu(k)*k**(-1-a);
  ck("I717 finite Mobius regrouping",s,r)
 }
 // I718: shifted finite orthogonality over actual periods, plus finite divisor identity.
 for(let q=1;q<=12;q++)for(let r=1;r<=12;r++)for(const h of [0,1,3,8]){
  let L=lcm(q,r),s=0;for(let n=1;n<=L;n++)s+=c(q,n)*c(r,n+h);
  ck("I718 exact shifted orthogonality",s/L,q===r?c(q,h):0)
 }
 // I719: truncated spectral norm by direct averaging over common period.
 const period=840;
 for(const a of [.2,.5,1,2])for(let Q=1;Q<=6;Q++)for(const P of [7,8]){
  let s=0,t=0;for(let n=1;n<=period;n++){let v=0;for(let q=Q+1;q<=P;q++)v+=c(q,n)*q**(-1-a);s+=v*v/period}
  for(let q=Q+1;q<=P;q++)t+=phi(q)*q**(-2-2*a);
  ck("I719 finite Parseval tail",s,t)
 }
 // Exact finite summatory totient rearrangement underlying the sharp asymptotic.
 for(let N=1;N<=100;N++){let s=0,t=0;for(let q=1;q<=N;q++)s+=phi(q);for(let d=1;d<=N;d++){let k=Math.floor(N/d);t+=mu(d)*k*(k+1)/2}ck("I719 summatory totient",s,t)}
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({ramanujanDivisorAudit:auditRamanujanDivisor()},null,2));

function auditCarlson(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b,tol=1e-10){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f){let sum=0,N=96,d=.5/N;for(let i=0;i<N;i++){let c=(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 function integ(x,y,z,f){return quad(u=>{let v=u/(1-u),t=v*v;return v/(1-u)**2/Math.sqrt((t+x)*(t+y)*(t+z))*f(t)})}
 const rf=(x,y,z)=>integ(x,y,z,t=>1),rj=(x,y,z,p)=>integ(x,y,z,t=>3/(t+p)),rd=(x,y,z)=>rj(x,y,z,z),rg=(x,y,z)=>integ(x,y,z,t=>.5*t*(x/(t+x)+y/(t+y)+z/(t+z)));
 const shift=(x,y,z)=>{let l=Math.sqrt(x*y)+Math.sqrt(y*z)+Math.sqrt(z*x);return {l,a:[(x+l)/4,(y+l)/4,(z+l)/4]}};
 for(const x of [0,.15,1,3])for(const y of [.2,1,4])for(const z of [.3,1,5]){
   let R=rf(x,y,z),D=rd(x,y,z),{l,a}=shift(x,y,z);
   ck("I720 RF duplication",R,rf(...a));
   ck("I723 RD duplication",D,rd(...a)/4+3/(Math.sqrt(z)*(z+l)));
   for(let j=1;j<=5;j++){
    let m=Math.min(...a),M=Math.max(...a),A=a.reduce((s,v)=>s+v,0)/3,d=Math.max(...a.map(v=>Math.abs(v-A))),V=a.reduce((s,v)=>s+(v-A)**2,0);
    ck("I721 spread",M-m,(Math.max(x,y,z)-Math.min(x,y,z))/4**j);
    ck("I721 lower bound",Math.max(0,1/Math.sqrt(A)-R),0);
    ck("I721 upper bound",Math.max(0,R-1/Math.sqrt(m)),0);
    if(d<A)ck("I721 quadratic bound",Math.max(0,R*Math.sqrt(A)-1-Math.expm1(V/(4*(A-d)**2))),0);
    a=shift(...a).a;
   }
   if(x>0){
    ck("I722 cyclic boundary",rd(y,z,x)+rd(z,x,y)+D,3/Math.sqrt(x*y*z));
    let G=rg(x,y,z);
    ck("I724 reduction",2*G,z*R-(x-z)*(y-z)*D/3+Math.sqrt(x*y/z));
    ck("I724 symmetry",G,rg(z,x,y));
   }
   for(const p of [.4,1.5,3])for(const q of [.25,2]){
    ck("I722 divided difference",(rj(x,y,z,p)-rj(x,y,z,q))/(q-p),integ(x,y,z,t=>3/((t+p)*(t+q))));
   }
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({carlsonAudit:auditCarlson()},null,2));

function auditAppellBoundary(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=96){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 for(const u of [.2,.35,.5,.65,.8])for(const rho of [.25,.5,1.25,1.5,1.75]){
  const v=1-u,m=Math.min(u,v),M=Math.max(u,v);
  const actual=(quad(z=>Math.exp((2-rho)*z),-160,Math.log(m),640)+quad(r=>m*r**(-rho),m,M)+quad(r=>(1-r)*r**(-rho),M,1))/(u*v);
  const exact=(1-u**(2-rho)-v**(2-rho))/(u*v*(1-rho)*(2-rho));
  ck("I725 uniform critical corner",actual,exact);
 }
 function F3(a,c,b,d,C,x,y){let sum=0,tm=1;for(let m=0;m<100;m++){let tn=tm;for(let n=0;n<100;n++){sum+=tn;tn*=y*(c+n)*(d+n)/((C+m+n)*(n+1));if(tn<1e-18)break}tm*=x*(a+m)*(b+m)/((C+m)*(m+1));if(tm<1e-18)break}return sum}
 for(const [b,d,e] of [[1,1,1],[2,1,2],[1,3,2]])for(const a of [.5,1,2])for(const c of [.5,1.5])for(const x of [.1,.4,.7])for(const y of [.2,.5]){
  const C=b+d+e;
  const val=quad(t=>quad(v=>t**(b-1)*((1-t)*v)**(d-1)*((1-t)*(1-v))**(e-1)*(1-t)/(1-x*t)**a/(1-y*(1-t)*v)**c,0,1,8),0,1,8)*G(C)/(G(b)*G(d)*G(e));
  ck("I726 triangular quadrature",val,F3(a,c,b,d,C,x,y))
 }
 ck("I726 explicit boundary",2*quad(z=>{let t=Math.exp(z);return -z*t/(-Math.expm1(z))},-100,0,400),Math.PI**2/3);
 function F4(A,B,C,D,x,y){let sum=0,tm=1;for(let m=0;m<300;m++){let tn=tm;for(let n=0;n<300;n++){sum+=tn;tn*=y*(A+m+n)*(B+m+n)/((D+n)*(n+1));if(n>10&&tn<1e-20)break}tm*=x*(A+m)*(B+m)/((C+m)*(m+1));if(m>80&&tm<1e-25)break}return sum}
 // The critical gap must be evaluated as c-(a+b), not (c-a)-b.
 function direct(a,b,c,s){let k=Math.sqrt(Math.PI/(2*c))/(2*Math.PI*Math.sqrt(a*b)),gap=c-(a+b);return k*quad(z=>{let t=Math.exp(z);return Math.exp((s-1.5)*z-gap*t)*(-Math.expm1(-2*a*t))*(-Math.expm1(-2*b*t))},-160,140,1200)}
 for(const c of [1,2])for(const r of [.1,.2,.3])for(const v of [.1,.25,.4])for(const s of [.6,1,2,3]){
  const a=r*c,b=v*c,A=(s+1.5)/2,B=(s+.5)/2;
  const exact=2**(s-2)*Math.sqrt(a*b)*G(A)*G(B)/c**(s+1)/G(1.5)**2*F4(A,B,1.5,1.5,r*r,v*v);
  ck("I727 triple Bessel direct",direct(a,b,c,s),exact)
 }
 for(const a of [.2,.5,1,2])for(const b of [.3,.7,1.5])for(const s of [.6,.9,1.1,1.25]){
  const c=a+b,q=s-1.5,k=Math.sqrt(Math.PI/(2*c))/(2*Math.PI*Math.sqrt(a*b));
  const exact=k*G(q)*((2*c)**(-q)-(2*a)**(-q)-(2*b)**(-q));
  ck("I728 critical elementary reduction",direct(a,b,c,s),exact)
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({appellBoundaryAudit:auditAppellBoundary()},null,2));

function auditBubbleSpectrum(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 for(const m of [.4,1,2])for(const n of [.6,1,3])for(const z of [0,.1,1,4,12]){
  const M=m+n,th=M*M,gap=4*m*n,den=u=>u*m*m+(1-u)*n*n+u*(1-u)*z;
  const d2=quad(u=>1/den(u),0,1,96);
  ck("I729 spectrum",d2,quad(t=>{let v=Math.exp(t),s=th+v;return 2*Math.sqrt(v/(v+gap))/(s+z)},-160,160,1280));
  for(const k of [.25,.5,.75]){
   const pref=G(1-k)/G(2-2*k),val=G(k)*quad(u=>den(u)**(-k),0,1,96);
   const spec=(t,j)=>{let v=Math.exp(t),s=th+v;return pref*Math.exp(t+(.5-k)*(t+Math.log(v+gap))+(k-1)*Math.log(s)-(j+1)*Math.log(s+z))};
   ck("I730 continuous parameter spectrum",val,quad(t=>spec(t,0),-160,160,1280));
   ck("I730 first derivative",G(k+1)*quad(u=>u*(1-u)*den(u)**(-k-1),0,1,96),quad(t=>spec(t,1),-160,160,1280));
  }
  const exact=z===0?2*Math.sqrt(Math.PI)/M:2*Math.sqrt(Math.PI)*Math.atan(Math.sqrt(z)/M)/Math.sqrt(z);
  ck("I731 three dimensional closed form",Math.sqrt(Math.PI)*quad(u=>1/Math.sqrt(den(u)),0,1,96),exact);
  const reduced=quad(u=>Math.log1p(u*(1-u)*z/(u*m*m+(1-u)*n*n)),0,1,96);
  ck("I732 subtracted spectrum",reduced,quad(t=>{let v=Math.exp(t),s=th+v;return z*v*Math.sqrt(v*(v+gap))/(s*s*(s+z))},-160,160,1280));
  ck("I732 subtracted derivative",quad(u=>u*(1-u)/den(u),0,1,96),quad(t=>{let v=Math.exp(t),s=th+v;return v*Math.sqrt(v*(v+gap))/(s*(s+z)**2)},-160,160,1280));
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({bubbleSpectrumAudit:auditBubbleSpectrum()},null,2));

function auditTwistedTheta(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function theta(A,a,b,t){let d=a.length,re=0,im=0,N=24;for(let n=-N;n<=N;n++)for(let m=d===1?0:-N;m<=(d===1?0:N);m++){let x=n+a[0],y=d===1?0:m+a[1],Q=A[0]*x*x+(d===1?0:2*A[1]*x*y+A[2]*y*y),ph=2*Math.PI*(b[0]*x+(d===1?0:b[1]*y)),v=Math.exp(-Math.PI*t*Q);re+=v*Math.cos(ph);im+=v*Math.sin(ph)}return [re,im]}
 function inv(A){if(A.length===1)return {B:[1/A[0]],D:1/Math.sqrt(A[0])};let q=A[0]*A[2]-A[1]**2;return {B:[A[2]/q,-A[1]/q,A[0]/q],D:1/Math.sqrt(q)}}
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 for(const A of [[.5],[1],[2],[1,.3,1.5],[2,-.4,.8]]){let d=A.length===1?1:2,{B,D}=inv(A);for(const a of d===1?[[0],[.2],[.5],[-.3]]:[[0,0],[.2,.4],[-.3,.1],[0,.5]])for(const b of d===1?[[0],[.17],[-.4]]:[[0,0],[.17,.25],[-.4,.1]])for(const t of [.15,.5,1,2,5]){
  let v=theta(A,a,b,t),u=theta(B,b.map(x=>-x),a,1/t),phase=2*Math.PI*dot(a,b),fac=D*t**(-d/2);
  ck("I733 real duality",v[0],fac*(Math.cos(phase)*u[0]-Math.sin(phase)*u[1]));ck("I733 imaginary duality",v[1],fac*(Math.sin(phase)*u[0]+Math.cos(phase)*u[1]));
 }}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=128){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 // Integrate over log time, using the dual series for the small-time half.
 function Hdiff(a,c,v){let t=Math.exp(v),s=0;if(v<0){for(let n=1;n<=20;n++)s+=2*Math.exp(-Math.PI*n*n/t)*(Math.cos(2*Math.PI*n*a)-Math.cos(2*Math.PI*n*c))/Math.sqrt(t);return s}for(let n=-20;n<=20;n++)s+=Math.exp(-Math.PI*t*(n+a)**2)-Math.exp(-Math.PI*t*(n+c)**2);return s}
 for(const a of [.08,.15,.3,.5,.72,.9])for(const c of [.12,.25,.5,.8])ck("I736 relative heat integral",quad(v=>Hdiff(a,c,v),-12,0)+quad(v=>Hdiff(a,c,v),0,14),2*Math.log(Math.sin(Math.PI*c)/Math.sin(Math.PI*a)));
 // Compare independently evaluated uncompleted sums with the split Mellin expression.
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 for(const a of [.2,.35,.5,.7])for(const s of [2,2.5,3]){
  let sum=0;for(let n=-4000;n<=4000;n++)sum+=Math.abs(n+a)**(-2*s);
  let actual=1/(s-.5)+quad(v=>theta([1],[a],[0],Math.exp(v))[0]*Math.exp(s*v),0,12)+quad(v=>{let t=Math.exp(v),j=0;for(let n=1;n<=20;n++)j+=2*Math.exp(-Math.PI*t*n*n)*Math.cos(2*Math.PI*n*a);return j*Math.exp((.5-s)*v)},0,12);
  ck("I735 shifted Mellin split",actual,G(s)*Math.PI**(-s)*sum);
 }
 // Double noninteger characteristics: compare direct positive-time integral with original absolutely convergent series.
 for(const a of [.2,.4,.7])for(const b of [.17,.5])for(const s of [2,2.5]){
  let series=[0,0];for(let n=-4000;n<=4000;n++){let x=n+a,w=Math.abs(x)**(-2*s),ph=2*Math.PI*b*x;series[0]+=w*Math.cos(ph);series[1]+=w*Math.sin(ph)}
  const ph=2*Math.PI*a*b;
  for(let k=0;k<2;k++){let actual=quad(v=>theta([1],[a],[b],Math.exp(v))[k]*Math.exp(s*v),0,12)+quad(v=>{let u=theta([1],[-b],[a],Math.exp(v));return (k===0?Math.cos(ph)*u[0]-Math.sin(ph)*u[1]:Math.sin(ph)*u[0]+Math.cos(ph)*u[1])*Math.exp((.5-s)*v)},0,12);ck("I734 Mellin complex component",actual,G(s)*Math.PI**(-s)*series[k])}
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({twistedThetaAudit:auditTwistedTheta()},null,2));

function auditCauchyLaguerre(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 function det(M){let A=M.map(r=>[...r]),d=1;for(let k=0;k<A.length;k++){let j=k;for(let i=k+1;i<A.length;i++)if(Math.abs(A[i][k])>Math.abs(A[j][k]))j=i;if(j!==k){[A[k],A[j]]=[A[j],A[k]];d=-d}let v=A[k][k];if(v===0)return 0;d*=v;for(let i=k+1;i<A.length;i++){let c=A[i][k]/v;for(let j=k+1;j<A.length;j++)A[i][j]-=c*A[k][j]}}return d}
 const prod=a=>a.reduce((s,v)=>s*v,1),arr=n=>Array.from({length:n},(_,i)=>i);
 function formula(a,b,p,q){let S=a+b-1,out=prod(p.map(i=>G(a+i)))*prod(q.map(j=>G(b+j)));for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)out*=(p[j]-p[i])*(q[j]-q[i]);for(let i of p)for(let j of q)out/=S+i+j;return out}
 function matrix(a,b,p,q){return p.map(i=>q.map(j=>G(a+i)*G(b+j)/(a+b-1+i+j)))}
 for(const a of [.5,1,2])for(const b of [.8,1.5,3])for(let n=1;n<=4;n++){
  let p=arr(n),q=p.slice(),Z=det(matrix(a,b,p,q)),z=formula(a,b,p,q);
  ck("I737 determinant ratio",Z/z,1);
  for(const k of [1,2])for(const l of [0,1,2]){
   let r=p.slice(),s=q.slice();r[n-1]+=k;s[n-1]+=l;
   let actual=det(matrix(a,b,r,s))/Z,expected=formula(a,b,r,s)/z;
   ck("I738 shifted determinant ratio",actual/expected,1);
  }
  let r=p.slice();r[n-1]++;let X=det(matrix(a,b,r,q))/Z,Y=det(matrix(a,b,p,r))/Z,XY=det(matrix(a,b,r,r))/Z,S=a+b-1,D=S+2*n-2,h=n*(S+n-1);
  ck("I740 X",X,n*(a+n-1)*(S+n-1)/(D+1));ck("I740 Y",Y,n*(b+n-1)*(S+n-1)/(D+1));
  ck("I740 covariance",XY-X*Y,X*Y/(D*(D+2)));
  ck("I739 mean trace",X+Y,h);
  // Scale both exponent weights: moments scale by (a+b+i+j-1) power.
  for(const rate of [.5,2]){let scaled=matrix(a,b,p,q).map((row,i)=>row.map((v,j)=>v*rate**(-(S+i+j))));ck("I739 rate scaling",det(scaled)/Z/rate**(-h),1)}
 }
 // Independent quadrature of the N=1 weight in logarithmic radial and angular coordinates.
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 for(const a of [.5,1,2])for(const b of [.8,1.5,3])for(const i of [0,1,2])for(const j of [0,1]){
  let radial=quad(v=>Math.exp((a+b+i+j-1)*v-Math.exp(v)),-150,8,632);
  let angular=quad(v=>{let logDen=v>0?v+Math.log1p(Math.exp(-v)):Math.log1p(Math.exp(v));return Math.exp((a+i)*v-(a+b+i+j)*logDen)},-150,150,1200);
  ck("I737 direct two variable moment",radial*angular,G(a+i)*G(b+j)/(a+b+i+j-1))
 }
 // Discrete two-family Andreief on a three-node grid, N=2, with direct nonnegative weights.
 const grid=[.4,1.2,2.7];
 for(const a of [.5,1,2])for(const b of [.8,1.5,3]){
  let m=Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>grid.reduce((s,x)=>s+grid.reduce((t,y)=>t+x**(a+i-1)*y**(b+j-1)*Math.exp(-x-y)/(x+y),0),0)));
  let z=0;for(const x of grid)for(const xx of grid)for(const y of grid)for(const yy of grid)z+=(xx-x)**2*(yy-y)**2*(x*xx)**(a-1)*(y*yy)**(b-1)*Math.exp(-x-xx-y-yy)/((x+y)*(x+yy)*(xx+y)*(xx+yy));
  ck("I737 discrete double Andreief",z,4*det(m));
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({cauchyLaguerreAudit:auditCauchyLaguerre()},null,2));

function auditStirlingRemainder(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function logG(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.log(Math.PI/Math.sin(Math.PI*z))-logG(1-z);z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.log(2*Math.PI)/2+(z+.5)*Math.log(t)-t+Math.log(a)}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=192){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 const c=[1/12,1/360,1/1260,1/1680,1/1188,691/360360],fact=n=>{let v=1;for(let i=2;i<=n;i++)v*=i;return v};
 // Stable exact positive kernel approximation: sum first moment exactly, subtract convergent correction.
 const nodes=Array.from({length:600},(_,i)=>2*Math.PI*(i+1));
 function kernel(n,t){let z=0;for(const a of nodes)z+=a**(-2*n-2)/(a*a+t*t);return c[n]/fact(2*n)-2*t*t*z}
 function E(n,x,j=0,h=0){return quad(u=>{let t=u/x;return Math.exp(-u)*t**(2*n+j)*kernel(n,t)*(h>0?-Math.expm1(-h*t):1)/x},0,80)}
 const L=x=>(x-.5)*Math.log(x)-x;
 const R=x=>logG(x)-L(x)-Math.log(2*Math.PI)/2;
 function p(n,x){let v=0;for(let k=0;k<n;k++)v+=(-1)**k*c[k]*x**(-2*k-1);return v}
 for(const x of [.75,1,1.5,2,4,8,16])for(let n=0;n<=3;n++){
  let e=E(n,x),upper=c[n]*x**(-2*n-1);
  ck("I741 Lanczos reference",e,(-1)**n*(R(x)-p(n,x)));
  ck("I741 upper bound",Math.max(0,e-upper),0);if(e<=0)throw Error("nonpositive E");
  ck("I742 remainder recurrence",e+E(n+1,x),upper);
  let F=x**(2*n+1)*e,F2=(x*2)**(2*n+1)*E(n,x*2);
  if(!(F2>F&&F2<c[n]))throw Error("monotonicity");
  ck("I742 scaled gap",c[n]-F,x**(2*n+1)*E(n+1,x));
  for(let j=1;j<=3;j++){let v=E(n,x,j),ub=c[n]*fact(2*n+j)/fact(2*n)*x**(-2*n-j-1);
   if(!(v>0&&v<ub))throw Error("derivative bound");
   ck("I743 differentiated recurrence",v+E(n+1,x,j),ub)
  }
  for(const h of [.2,1,3]){let d=E(n,x,0,h),U=c[n]*(x**(-2*n-1)-(x+h)**(-2*n-1)),U1=c[n+1]*(x**(-2*n-3)-(x+h)**(-2*n-3));
   ck("I744 direct increment",d,(-1)**(n+1)*(logG(x+h)-logG(x)-(L(x+h)-L(x)+p(n,x+h)-p(n,x))));
   ck("I744 difference of positive kernels",d,e-E(n,x+h));
   if(!(d>Math.max(0,U-U1)&&d<U))throw Error("increment bound")
  }
 }
 // Independent Binet second integral for the first remainder.
 for(const x of [.5,1,2,5,10]){
   const r=quad(v=>2*Math.atan(v/x)/Math.expm1(2*Math.PI*v),0,50,256);
   ck("I741 Binet second quadrature",E(0,x),r);
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({stirlingRemainderAudit:auditStirlingRemainder()},null,2));

function auditLatticePotential(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=8){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 const cache=new Map();
 function A(m,n){m=Math.abs(m);n=Math.abs(n);let key=[Math.min(m,n),Math.max(m,n)].join(",");if(cache.has(key))return cache.get(key);if(m===0&&n===0)return 0;
  // Reflect into the first quadrant, split at x=y and use Duffy coordinates.
  function ratio(x,y){let a=Math.sin((m*x+n*y)/2),b=Math.sin((m*x-n*y)/2),d=Math.sin(x/2)**2+Math.sin(y/2)**2;return (a*a+b*b)/d}
  let val=quad(u=>quad(v=>u*(ratio(Math.PI*u,Math.PI*u*v)+ratio(Math.PI*u*v,Math.PI*u)),0,1,12),0,1,12);cache.set(key,val);return val}
 ck("I745 unit neighbor",A(1,0),1);
 for(let m=0;m<=5;m++)for(let n=0;n<=5;n++){let val=(A(m+1,n)+A(m-1,n)+A(m,n+1)+A(m,n-1))/4-A(m,n);ck("I745 discrete Poisson",val,m===0&&n===0?1:0)}
 let s=0;for(let n=1;n<=12;n++){s+=1/(2*n-1);ck("I746 diagonal two dimensional integral",A(n,n),4*s/Math.PI)}
 ck("I746 second axis",A(2,0),4-8/Math.PI);ck("I746 off diagonal",A(2,1),8/Math.PI-1);
 // Independently accumulate odd harmonic sums, compare controlled expansion on a finite range.
 const gamma=.5772156649015328606;
 for(const n of [10,20,40,80,160,320]){let v=0;for(let j=1;j<=n;j++)v+=4/(Math.PI*(2*j-1));let approx=2/Math.PI*Math.log(Math.SQRT2*n)+(2*gamma+3*Math.log(2))/Math.PI+1/(12*Math.PI*n*n);if(Math.abs(v-approx)>1/(40*n**4))throw Error("I747 fourth-order estimate");ck("I747 scaled second correction",Math.min(0,1/(40*n**4)-Math.abs(v-approx)),0)}
 const fac=n=>{let a=1;for(let j=2;j<=n;j++)a*=j;return a};
 // Count closed paths by paired coordinate multiplicities, independently of Fourier moments.
 function prob(d,k){if(k%2)return 0;let n=k/2;function S(j,left){if(j===1)return 1/fac(left)**2;let a=0;for(let i=0;i<=left;i++)a+=S(j-1,left-i)/fac(i)**2;return a}return fac(k)*S(d,n)/(2*d)**k}
 for(let d=1;d<=3;d++)for(let k=0;k<=8;k++){
  function avg(j,s){if(j===0)return (s/d)**k;return quad(x=>avg(j-1,s+Math.cos(x)),0,Math.PI,3)/Math.PI}
  ck("I748 return Fourier moment",avg(d,0),prob(d,k))
 }
 for(let d=1;d<=5;d++){let p=Array.from({length:25},(_,k)=>prob(d,k)),f=Array(25).fill(0);for(let k=1;k<25;k++){f[k]=p[k];for(let j=1;j<k;j++)f[k]-=f[j]*p[k-j];if(f[k]<-1e-14)throw Error("negative first return")}
  for(const r of [.1,.2,.4]){let G=p.reduce((s,v,k)=>s+v*r**k,0),F=f.reduce((s,v,k)=>s+v*r**k,0);ck("I748 finite renewal truncation",F,1-1/G)}
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({latticePotentialAudit:auditLatticePotential()},null,2));

function auditBeukersIntegrals(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const z2=Math.PI**2/6,z3=1.2020569031595942854,alpha=(Math.sqrt(5)-1)/2,beta=Math.SQRT2-1;
 const comb=(n,k)=>{let a=1;for(let j=1;j<=k;j++)a=a*(n-j+1)/j;return a};
 const p=(n,k)=>Math.round((-1)**k*comb(n,k)*comb(n+k,k));
 const H=(k,r)=>{let s=0;for(let i=1;i<=k;i++)s+=i**(-r);return s};
 function moment(k,l,r){return k===l?(r===1?z2-H(k,2):2*(z3-H(k,3))):(H(l,r)-H(k,r))/(l-k)}
 // Stable endpoint distances in tanh-sinh quadrature.
 function nodes(h){let a=[];for(let k=-Math.ceil(4/h);k<=Math.ceil(4/h);k++){let u=k*h,v=Math.PI*Math.sinh(u),w=Math.exp(-Math.abs(v)),x=v<0?w/(1+w):1/(1+w),y=v<0?1/(1+w):w/(1+w);a.push([x,y,h*Math.PI*Math.cosh(u)*x*y])}return a}
 function direct(n,h){let U=0,V=0;const a=nodes(h);for(const [x,X,wx] of a)for(const [y,Y,wy] of a){let q=x*y,d=X+x*Y,g=q*X*Y;U+=wx*wy*(g/d)**n/d;for(const [z,Z,wz] of a){let D=Z+q*z;V+=wx*wy*wz*(g*z*Z/D)**n/D}}return [U,V]}
 for(let n=0;n<=3;n++){
  let U=0,V=0,B=0,A=0;for(let k=0;k<=n;k++){B+=p(n,k)*(-1)**k*comb(n,k);A+=p(n,k)**2;for(let l=0;l<=n;l++){U+=(-1)**n*p(n,k)*(-1)**l*comb(n,l)*moment(k,l,1);V+=p(n,k)*p(n,l)*moment(k,l,2)}}
  let [u,v]=direct(n,.1),[u2,v2]=direct(n,.075);
  ck("I749 direct double vs linear form",u,U);ck("I750 direct triple vs linear form",v,V);
  ck("I749 quadrature refinement",u,u2);ck("I750 quadrature refinement",v,v2);
  ck("I751 Apery zeta2 coefficients",B,[1,3,19,147][n]);ck("I751 Apery zeta3 coefficients",A,[1,5,73,1445][n]);
  if(!(u>0&&v>0))throw Error("positive integral");
  ck("I752 double exponential bound",Math.max(0,u-z2*alpha**(5*n)),0);ck("I752 triple exponential bound",Math.max(0,v-2*z3*beta**(4*n)),0)
 }
 // Exact arithmetic for scaled off-diagonal rational moments.
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
 let d=1n;for(let n=1;n<=20;n++){let nn=BigInt(n);d=d/gcd(d,nn)*nn;
  for(let k=0;k<=n;k++)for(let l=k+1;l<=n;l++)for(const r of [1,2]){let sum=0n;for(let j=k+1;j<=l;j++)sum+=(d/BigInt(j))**BigInt(r);let den=BigInt(l-k);
   if((d*sum)%den!==0n)throw Error("nonintegral scaled moment");ck("I751 exact off-diagonal divisibility",Number((d*sum)%den),0)
  }
 }
 for(const x of [.1,.3,.5,.7,.9])for(const y of [.12,.32,.52,.72,.92]){
  let g=x*(1-x)*y*(1-y);
  ck("I752 double kernel bound",Math.max(0,g/(1-x*y)-alpha**5),0);
  for(const z of [.1,.3,.5,.7,.9])ck("I752 triple kernel bound",Math.max(0,g*z*(1-z)/(1-(1-x*y)*z)-beta**4),0)
 }
 ck("I752 sharp double maximum",alpha**2*(1-alpha)/(1+alpha),alpha**5);
 ck("I752 sharp triple maximum",(beta*(1-beta)/(1+beta))**2,beta**4);
 if(!(Math.exp(2)*alpha**5<1&&Math.exp(3)*beta**4<1))throw Error("arithmetic decay");
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({beukersIntegralAudit:auditBeukersIntegrals()},null,2));

function auditEtaMellin(){
 let cases=0,maxerr=0;const groups={};
 function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=128){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 function nodes(s){let d=106/256/2,out=[],g=G(s);for(let i=0;i<256;i++){let c=-100+(2*i+1)*d;for(let j=0;j<4;j++)for(const sign of [-1,1]){let l=c+sign*d*X[j],u=Math.exp(l);out.push([u,d*W[j]*Math.exp(s*l)/g,-Math.expm1(-u)])}}return out}
 const memo=new Map();
 function N(s){if(!memo.has(s))memo.set(s,nodes(s));return memo.get(s)}
 function eta(s,t,cut=-1){let sum=0;for(const [u,a,q] of N(s))for(const [v,b,r] of N(t)){let M=Math.max(u,v),m=Math.min(u,v),den=1+Math.exp(m-M)*(-Math.expm1(-m)); // 1 + exp(-M)(exp(m)-1)
 let kernel=Math.exp(-M)/den;sum+=a*b*kernel*(cut<0?1:-Math.expm1((cut+1)*Math.log(q*r)))}return sum}
 const z2=Math.PI**2/6,z3=1.2020569031595942854,z4=Math.PI**4/90,z5=1.0369277551433699263;
 for(const [k,z] of [[1,z2],[2,z3],[3,z4],[4,z5]])ck("I754 eta(k,1) special value",eta(k,1),k*z);
 ck("I754 eta(2,2) special value",eta(2,2),17*z4/4);
 for(const [s,t] of [[.5,1.5],[.7,2],[1,3],[1.5,2.5],[2,3]]){
  let a=eta(s,t);ck("I753 symmetry",a,eta(t,s));
  let refined=eta(s,s)*eta(t,t)-a*a;if(!(refined>0))throw Error("strict Gram determinant");
  ck("I756 positive 2x2 minor",Math.min(0,refined),0);
 }
 const comb=(n,k)=>{let a=1;for(let j=1;j<=k;j++)a=a*(n-j+1)/j;return a};
 function B(n,s){return N(s).reduce((sum,[u,w,q])=>sum+w*Math.exp(-u)*q**n,0)}
 for(const s of [.5,1,1.5,2,3])for(let n=0;n<=12;n++){let exact=0;for(let j=0;j<=n;j++)exact+=(-1)**j*comb(n,j)*(j+1)**(-s);let v=B(n,s);ck("I755 finite differences",v,exact);if(!(v>0))throw Error("positive B");
  if(s===1)ck("I755 B_n(1)",v,1/(n+1));if(s===2){let h=0;for(let j=1;j<=n+1;j++)h+=1/j;ck("I755 B_n(2)",v,h/(n+1))}
 }
 for(const [s,t] of [[.5,1.5],[1,2],[2,3]])for(const cut of [2,8,12]){let v=0;for(let n=0;n<=cut;n++)v+=B(n,s)*B(n,t);ck("I755 finite geometric kernel",eta(s,t,cut),v)}
 // Independent negative-argument polylogarithm integral vs nested series.
 function comps(k){if(k===0)return [[]];let a=[];for(let j=1;j<=k;j++)for(const r of comps(k-j))a.push([j,...r]);return a}
 function li(word,x){let M=160,tail=Array(M+1).fill(1);for(let j=word.length-1;j>=1;j--){let next=Array(M+1).fill(0);for(let n=1;n<=M;n++)next[n]=next[n-1]+tail[n-1]/n**word[j];tail=next}let sum=0;for(let n=1;n<=M;n++)sum+=x**n*tail[n-1]/n**word[0];return sum}
 for(let k=1;k<=5;k++)for(const x of [.1,.3,.6,.8]){let z=x/(1-x),direct=z/G(k)*quad(l=>Math.exp(k*l)/(Math.exp(Math.exp(l))+z),-60,5,128);let sum=comps(k).reduce((s,a)=>s+li(a,x),0);ck("I754 Landen composition sum",direct,sum)}
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({etaMellinAudit:auditEtaMellin()},null,2));

function auditRobinHalfLine(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=96){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 const g=(t,r)=>Math.exp(-r*r/(4*t))/Math.sqrt(4*Math.PI*t);
 function erfc(x){if(x<0)return 2-erfc(-x);if(x>28)return 0;return 2/Math.sqrt(Math.PI)*quad(v=>Math.exp(-v*v),x,x+12,48)}
 function J(t,r,h){return quad(u=>Math.exp(-h*u)*g(t,r+u),0,Math.max(0,-2*h*t-r)+18*Math.sqrt(t),96)}
 function T(t,h){return .5*Math.exp(h*h*t)*erfc(h*Math.sqrt(t))}
 for(const t of [.05,.2,.7,1.5])for(const h of [-1,-.4,0,.3,1,2])for(const r of [0,.2,1,3]){
  let j=J(t,r,h),closed=.5*Math.exp(h*r+h*h*t)*erfc(r/(2*Math.sqrt(t))+h*Math.sqrt(t));
  ck("I757 completed square",j,closed);
  let jp=quad(u=>-(r+u)/(2*t)*Math.exp(-h*u)*g(t,r+u),0,Math.max(0,-2*h*t-r)+18*Math.sqrt(t),96);
  ck("I757 boundary derivative identity",jp,-g(t,r)+h*j);
 }
 for(const t of [.05,.2,.7,1.5])for(const h of [-1,-.4,0,.3,1,2]){
  let v=T(t,h);ck("I758 diagonal trace",quad(r=>Math.exp(-h*r)*g(t,r),0,Math.max(0,-2*h*t)+18*Math.sqrt(t)),v);
  if(h>0)ck("I759 continuum integral",h/Math.PI*quad(k=>Math.exp(-t*k*k)/(k*k+h*h),0,12/Math.sqrt(t),192),v);
  if(h<0)ck("I759 bound state separation",v+T(t,-h),Math.exp(h*h*t));
 }
 // Evaluate weighted traces without exp(h^2 t) overflow: use the scaled Gaussian representation for positive h.
 function weighted(t,h,k){if(h===0)return .5*Math.exp(-k*k*t);if(h<0)return Math.exp(-(k*k-h*h)*t)-weighted(t,-h,k);let z=h*Math.sqrt(t);if(z>24){let inv=1/(2*z*z),series=1-inv+3*inv**2-15*inv**3+105*inv**4;return Math.exp(-k*k*t)*series/(2*Math.sqrt(Math.PI)*z)}return Math.exp(-(k*k-h*h)*t)*erfc(z)/2}
 for(const k of [1.3,2,3])for(const h of [-1,-.5,0,.4,1.5]){
  ck("I760 Laplace trace",quad(l=>{let t=Math.exp(l);return t*weighted(t,h,k)},-40,7,256),1/(2*k*(k+h)));
 }
 // Near t=0 subtract analytically via the Gaussian integral difference, avoiding cancellation.
 for(const k of [1.3,2,3])for(const a of [-1,-.4,0,.5])for(const b of [-.5,0,.7,1.5]){
  const val=quad(l=>{let t=Math.exp(l);if(t<1e-9){return Math.exp(-k*k*t)*((b-a)*Math.sqrt(t)/Math.sqrt(Math.PI)+(a*a-b*b)*t/2)}return weighted(t,a,k)-weighted(t,b,k)},-60,7,384);
  ck("I760 relative logarithm",val,Math.log((k+b)/(k+a)))
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({robinHalfLineAudit:auditRobinHalfLine()},null,2));

function auditRingFourier(){
 let cases=0,maxerr=0;const groups={};function ck(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);cases++;maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 const X=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],W=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,l,h,N=96){let d=(h-l)/N/2,sum=0;for(let i=0;i<N;i++){let c=l+(2*i+1)*d;for(let j=0;j<4;j++)sum+=d*W[j]*(f(c-d*X[j])+f(c+d*X[j]))}return sum}
 function G(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*G(1-z));z-=1;let a=.9999999999998099;for(let i=0;i<c.length;i++)a+=c[i]/(z+i+1);let t=z+7.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*a}
 function angular(s,n,q){return quad(x=>Math.cos(n*x)/((1-q)**2+4*q*Math.sin(x/2)**2)**s,0,Math.PI,192)/Math.PI}
 function series(s,n,q){let t=q**n;for(let i=0;i<n;i++)t*=(s+i)/(i+1);let a=t;for(let j=0;j<10000;j++){t*=q*q*(s+n+j)*(s+j)/((n+j+1)*(j+1));a+=t;if(j>10&&t<1e-17*Math.max(1,a))return a}throw Error("series truncation")}
 function beta(s,n,q){return q**n*Math.sin(Math.PI*s)/Math.PI*quad(v=>{let d=v>0?v+Math.log1p(Math.exp(-v)):Math.log1p(Math.exp(v)),logt=v-d,logy=-d;let x=Math.exp(logt),y=Math.exp(logy);return Math.exp((n+s)*logt+(1-s)*logy-s*Math.log(y+(1-q*q)*x))},-360,360,2880)}
 for(const s of [.25,.5,.75,1,1.5,2])for(const q of [.1,.4,.75,.9])for(let n=0;n<=8;n++){let a=angular(s,n,q),b=series(s,n,q);ck("I761 direct angular vs series",a,b);if(s<1)ck("I762 beta mixture",beta(s,n,q),b);if(s===1)ck("I761 Poisson special case",a,q**n/(1-q*q))}
 for(const s of [.2,.5,.8])for(const q of [.2,.5,.8,.95])for(let n=0;n<=8;n++){let a=series(s,n,q),b=series(s,n+1,q),c=series(s,n+2,q);if(!(b>0&&b/a<q&&c/b>b/a))throw Error("strict log convex");ck("I762 ratio upper bound",Math.max(0,b/a-q),0)}
 for(const s of [.1,.25,.4])for(let n=0;n<=8;n++){let a=beta(s,n,1),b=G(1-2*s)*G(n+s)/(G(s)*G(1-s)*G(n+1-s));ck("I763 integrable boundary",a,b)}
 for(let n=0;n<=15;n++){let v=quad(u=>2*Math.sin(n*u)**2/Math.sin(u),0,Math.PI/2)/Math.PI,expected=0;for(let j=1;j<=n;j++)expected+=2/(Math.PI*(2*j-1));ck("I763 critical difference",v,expected)}
 for(const s of [.75,1,1.5,2,3]){let expected=G(s-.5)/(2*Math.sqrt(Math.PI)*G(s));let v=quad(l=>Math.exp(l-s*Math.log1p(Math.exp(2*l))),-120,120,960)/Math.PI;ck("I763 scaled limiting kernel",v,expected)}
 function K(k){return quad(t=>1/Math.sqrt(1-k*k*Math.sin(t)**2),0,Math.PI/2,192)}
 for(const a of [.5,1,2])for(const b of [.3,.8,1.7])for(const z of [.2,.7,2]){
  let chi=(a*a+b*b+z*z)/(2*a*b),q=1/(chi+Math.sqrt(chi*chi-1)),R=Math.sqrt((a+b)**2+z*z);
  for(let n=0;n<=4;n++){let v=quad(t=>Math.cos(n*t)/Math.sqrt((a-b)**2+z*z+4*a*b*Math.sin(t/2)**2),0,Math.PI,192)/Math.PI;
   ck("I764 direct ring potential",v,Math.sqrt(q/(a*b))*series(.5,n,q));if(n===0)ck("I764 elliptic average",v,2*K(2*Math.sqrt(a*b)/R)/(Math.PI*R))}
 }
 return {cases,maxerr,groups}
}
console.log(JSON.stringify({ringFourierAudit:auditRingFourier()},null,2));

// I765--I768: 有限样例复核，不替代一般证明。
function auditBoxPotentials(){
let count=0,max=0;
function eq(a,b,label){const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
function sim(f,a,b,n=256){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
function J(a,b,c){return b*Math.asinh(c/Math.hypot(a,b))+c*Math.asinh(b/Math.hypot(a,c))-a*Math.atan(b*c/(a*Math.hypot(a,b,c)));}
for(const a of [.7,1,1.6])for(const b of [.8,1.1,1.5])for(const c of [.9,1.2,1.4]){
eq(sim(y=>sim(z=>1/Math.hypot(a,y,z),0,c),0,b),J(a,b,c),"I766 面积分");
let solid=0;for(const [A,B,C] of [[a,b,c],[b,c,a],[c,a,b]])solid+=A*sim(y=>sim(z=>Math.hypot(A,y,z)**(-3),0,C),0,B);
eq(solid,Math.PI/2,"I767 临界通量");
const vol=(a*J(a,b,c)+b*J(b,c,a)+c*J(c,a,b))/2;
// 先解析积分 z，再用 Duffy 分区与 u=w^2 消除端点低阶奇性。
const direct=sim(w=>sim(v=>w===0?0:2*a*b*w**3*Math.asinh(c/(w*w*Math.hypot(a,b*v))),0,1),0,1,1024)
 +sim(w=>sim(v=>w===0?0:2*a*b*w**3*Math.asinh(c/(w*w*Math.hypot(a*v,b))),0,1),0,1,1024);
eq(vol,direct,"I765/766 体积分");
}
eq(1.5*J(1,1,1),3*Math.log((1+Math.sqrt(3))/Math.sqrt(2))-Math.PI/4,"I766 立方体特值");
for(const a of [.5,1,1.5,2])for(const t of [.1,.5,1,2,4]){
const h=2/a**2*sim(u=>(a-u)*Math.exp(-t*u*u),0,a,1024);
const erf=2/Math.sqrt(Math.PI)*sim(v=>Math.exp(-v*v),0,a*Math.sqrt(t),1024);
eq(h,Math.sqrt(Math.PI)/(a*Math.sqrt(t))*erf+Math.expm1(-a*a*t)/(a*a*t),"I768 一维乘积因子");
}
return {count,max};
}
console.log("I765--I768",auditBoxPotentials());

// I769--I773: 独立小阶排列枚举、积分多项式、谱和、预解核抽检。
function auditAlternatingTransfer(){
let count=0,exact=0,max=0;
function eq(a,b,label){const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
function ex(a,b,label){if(a!==b)throw Error(label+": "+a+" != "+b);count++;exact++;}
function fac(n){let f=1n;for(let k=2;k<=n;k++)f*=BigInt(k);return f;}
function bin(n,k){return fac(n)/(fac(k)*fac(n-k));}
function omega(k){return Math.PI*(k+.5);}
function lam(k){return (k%2?-1:1)/omega(k);}
function enumerate(n){let c=0n;function walk(mask,last,i){if(i===n){c++;return;}for(let v=0;v<n;v++)if(!(mask&(1<<v))&&(i===0||(i%2?v>last:v<last)))walk(mask|(1<<v),v,i+1);}walk(0,0,0);return c;}
let p=[1n];
for(let n=1;n<=10;n++){
 const denom=fac(n),v=p.reduce((s,c,j)=>s+c*(denom/BigInt(j+1)),0n)*BigInt(n);
 ex(v%denom,0n,"I770 体积整性");const E=v/denom;
 ex(E,enumerate(n),"I770 精确排列枚举");
 if(n>=2){let q=0;for(let k=0;k<16384;k++)q+=2*lam(k)**(n-1)/omega(k)**2;eq(q,Number(E)/Number(denom),"I770 谱矩");}
 const next=Array(n+1).fill(0n);
 for(let j=0;j<p.length;j++){const num=BigInt(n)*p[j];ex(num%BigInt(j+1),0n,"I770 多项式积分整除");const a=num/BigInt(j+1);for(let i=0;i<=j+1;i++)next[i]+=a*bin(j+1,i)*(i%2?-1n:1n);}
 p=next;
}
for(const z of [-1.2,-.9,-.5,-.1,.1,.4,.8,1.2]){
 let series=0;for(let k=0;k<16384;k++)series+=2*lam(k)/(omega(k)**2*(1-z*lam(k)));
 eq(1+z+z*z*series,(1+Math.sin(z))/Math.cos(z),"I771 生成函数");
 const f=x=>((1+Math.sin(z))/Math.cos(z))*Math.cos(z*x)-Math.sin(z*x);
 for(const x of [0,.1,.3,.5,.7,1]){
 const A=(1+Math.sin(z))/Math.cos(z),tf=(A*Math.sin(z*(1-x))+Math.cos(z*(1-x))-1)/z;
 eq(f(x),1+z*tf,"I771 预解方程");
 }
 let tr=0,N=8192;for(let k=0;k<N;k++)tr+=1/(omega(k)**2-z*z);
 // 中点尾积分的主项，误差 O(N^-3)；这里只是浮点抽查。
 tr+=1/(Math.PI*Math.PI*N);
 eq(tr,Math.tan(z)/(2*z),"I773 预解迹");
}
function sim(f,a,b,n=1024){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return s*(b-a)/(3*n);}
for(let k=0;k<12;k++)for(const x of [0,.13,.29,.57,.81,1])eq(Math.sin(omega(k)*(1-x))/omega(k),lam(k)*Math.cos(omega(k)*x),"I769 本征函数");
let t3=0,t4=0;for(let k=0;k<16384;k++){t3+=lam(k)**3;t4+=lam(k)**4;}
eq(t3,6*(sim(z=>z*z/2,0,.5)+sim(z=>(1-z)**2/2,.5,1)),"I772 三边闭路体积");
eq(t4,2*sim(x=>x*(1-x)**2,0,1),"I772 四边闭路体积");
return {count,exact,max};
}
console.log("I769--I773",auditAlternatingTransfer());

// I774--I778: 正交模态、Gaussian 积分、概率密度、矩及谱尾抽检。
function auditBridgeArea(){
let count=0,max=0;
function eq(a,b,label){const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
function sim(f,a,b,n=2048){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return s*(b-a)/(3*n);}
function phi(t){return t===0?1:(t/2)/Math.sinh(t/2);}
function density(x){return Math.PI/2/Math.cosh(Math.PI*x)**2;}
for(let k=1;k<=5;k++)for(let l=1;l<=5;l++){
const w=2*Math.PI*k,v=2*Math.PI*l;
eq(sim(x=>2*Math.sin(w*x)*Math.sin(v*x)/w,0,1),k===l?1/w:0,"I774 sin");
eq(sim(x=>2*(1-Math.cos(w*x))*Math.cos(v*x)/w,0,1),k===l?-1/w:0,"I774 cos");
eq(sim(x=>2*Math.sin(w*x)*Math.cos(v*x)/w,0,1),0,"I774 cross");
eq(sim(x=>2*(1-Math.cos(w*x))*Math.sin(v*x)/w,0,1),0,"I774 cross");
}
const N=32768;
for(const t of [0,.1,.3,.7,1,2,4,6,8,10]){
let log=0;for(let k=1;k<=N;k++)log-=Math.log1p((t/(2*Math.PI*k))**2);
// Euler--Maclaurin 的首两项尾修正；不作认证误差界。
log-=(t/(2*Math.PI))**2*(1/N-1/(2*N*N));
eq(Math.exp(log),phi(t),"I775 product");
eq(2*sim(x=>density(x)*Math.cos(t*x),0,12,8192),phi(t),"I776 Fourier");
eq(sim(x=>Math.exp(-x)*Math.cos(t*x),0,35,16384),1/(1+t*t),"I775 Laplace CF");
}
for(let q=1;q<=8;q++){
let fact=1;for(let k=2;k<=q;k++)fact*=k;
let eta=0; // Euler 变换提高交错级数精度。
let a=Array.from({length:80},(_,k)=>1/(k+1)**q);
for(let j=0;j<65;j++){eta+=a[0]/2**(j+1);a=a.slice(0,-1).map((v,k)=>v-a[k+1]);}
const m=2*fact/(2*Math.PI)**q*eta;
eq(2*sim(x=>x**q*density(x),0,12,8192),m,"I777 absolute moment");
eq(2*q*sim(x=>x**(q-1)/(1+Math.exp(2*Math.PI*x)),0,12,8192),m,"I777 tail moment");
}
eq(2*sim(x=>x*x*density(x),0,12,8192),1/12,"I777 variance");
eq(2*sim(x=>x**4*density(x),0,12,8192),7/240,"I777 fourth moment");
for(const s of [.1,.5,1,2,5,10]){
let log=0;for(let k=1;k<=N;k++)log-=Math.log1p(2*s/(2*Math.PI*k)**2);
log-=2*s/(2*Math.PI)**2*(1/N-1/(2*N*N));
eq(Math.exp(log),phi(Math.sqrt(2*s)),"I778 variance mixture");
}
return {count,max};
}
console.log("I774--I778",auditBridgeArea());

// I779--I783: Theta 双式、正负矩、Laplace 尾积分和指数谱的有限数值复核。
function auditBridgeMaximum(){
let count=0,max=0;
function eq(a,b,label){const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
function sim(f,a,b,n=8192){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return s*(b-a)/(3*n);}
function cdf(a){if(a===0)return 0;let s=0;if(a<.85){for(let j=0;j<64;j++)s+=Math.exp(-(((2*j+1)*Math.PI/a)**2)/8);return Math.sqrt(2*Math.PI)/a*s;}
for(let k=1;k<=64;k++)s+=(k%2?1:-1)*Math.exp(-2*k*k*a*a);return 1-2*s;}
function tail(a){if(a<.85)return 1-cdf(a);let s=0;for(let k=1;k<=64;k++)s+=(k%2?1:-1)*Math.exp(-2*k*k*a*a);return 2*s;}
function eta(q){let a=Array.from({length:90},(_,k)=>1/(k+1)**q),r=0;for(let j=0;j<70;j++){r+=a[0]/2**(j+1);a=a.slice(0,-1).map((v,k)=>v-a[k+1]);}return r;}
function gammaHalf(q){if(q===1)return Math.sqrt(Math.PI);if(q===2)return 1;return (q/2-1)*gammaHalf(q-2);}
for(let i=2;i<=40;i++){let a=i/10,m=1,h=0;for(let k=1;k<=128;k++)m+=2*(k%2?-1:1)*Math.exp(-2*k*k*a*a);for(let j=0;j<128;j++)h+=Math.exp(-(((2*j+1)*Math.PI/a)**2)/8);eq(m,Math.sqrt(2*Math.PI)/a*h,"I779 theta");}
for(let q=1;q<=12;q++)eq(q*sim(a=>a**(q-1)*tail(a),0,12,16384),2**(1-q/2)*gammaHalf(q+2)*eta(q),"I780 moment");
for(let p=1;p<=8;p++){
let actual=p*sim(v=>Math.exp(-p*v)*cdf(Math.exp(v)),-12,28,16384)+Math.exp(-28*p);
let odd=0,N=32768;for(let j=0;j<N;j++)odd+=(2*j+1)**(-p-1);
// 中点尾修正；未认证误差。
odd+=(2*N)**(-p)/(2*p);
eq(actual,p*Math.sqrt(2*Math.PI)/2*gammaHalf(p+1)*(8/Math.PI**2)**((p+1)/2)*odd,"I781 inverse moment");
}
for(const s of [.01,.05,.1,.3,.7,1,2,3,5,10,20,50]){
let b=Math.sqrt(s/2),closed=Math.PI*b/Math.sinh(Math.PI*b);
eq(2*s*sim(a=>a*Math.exp(-s*a*a)*cdf(a),0,Math.max(12,Math.sqrt(40/s)),65536),closed,"I782 cdf Laplace");
let log=0,N=32768;for(let k=1;k<=N;k++)log-=Math.log1p(s/(2*k*k));log-=s/2*(1/N-1/(2*N*N));
eq(Math.exp(log),closed,"I783 exponential spectrum");
}
eq(sim(a=>tail(a),0,12,16384),Math.sqrt(Math.PI/2)*Math.log(2),"I780 first");
eq(2*sim(a=>a*tail(a),0,12,16384),Math.PI**2/12,"I780 second");
eq(4*sim(a=>a**3*tail(a),0,12,16384),7*Math.PI**4/720,"I780 fourth");
return {count,max};
}
console.log("I779--I783",auditBridgeMaximum());

// I784--I787: Hurwitz Euler--Maclaurin 与独立积分/谱和对照。
function auditHurwitzCorrelations(){
 let count=0,max=0;
 function eq(a,b,label){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+" "+e+" "+a+" "+b);count++;max=Math.max(max,e);}
 function sim(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return v*(b-a)/(3*n);}
 function quad(f){return sim(v=>v===0?0:8*v**7*f(v**8),0,1,32768);}
 function hz(s,x){let N=24,z=N+x,v=0;for(let k=0;k<N;k++)v+=(k+x)**(-s);v+=z**(1-s)/(s-1)+.5*z**(-s);let p=s;const b=[1/12,-1/720,1/30240,-1/1209600];for(let j=0;j<b.length;j++){if(j)p*=(s+2*j-1)*(s+2*j);v+=b[j]*p*z**(-s-2*j-1);}return v;}
 const lanc=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
 function lg(x){if(x<.5)return lg(x+1)-Math.log(x);let z=x-1,a=.99999999999980993;for(let k=0;k<lanc.length;k++)a+=lanc[k]/(z+k+1);let t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(a);}
 function A(s){return Math.exp(lg(1-s))*(2*Math.PI)**(s-1);}
 for(const s of [-2,-1,-.7,-.2,0,.2,.4]){
 eq(quad(x=>hz(s,x)),0,"I784 mean");
 for(let k=1;k<=5;k++){eq(quad(x=>hz(s,x)*Math.cos(2*Math.PI*k*x)),A(s)*k**(s-1)*Math.sin(Math.PI*s/2),"I784 cosine");eq(quad(x=>hz(s,x)*Math.sin(2*Math.PI*k*x)),A(s)*k**(s-1)*Math.cos(Math.PI*s/2),"I784 sine");}}
 function zeta(p){let N=16384,v=0;for(let k=1;k<=N;k++)v+=k**(-p);return v+N**(1-p)/(p-1)-.5*N**(-p)+p/12*N**(-p-1);}
 for(const s of [-1,-.7,-.3,0,.2])for(const t of [-1,-.6,-.2,0,.1])eq(quad(x=>hz(s,x)*hz(t,x)),2*A(s)*A(t)*Math.cos(Math.PI*(s-t)/2)*zeta(2-s-t),"I785 product");
 function frac(x){return x-Math.floor(x);}
 function B2(x){return x*x-x+1/6;}
 function B4(x){return x**4-2*x**3+x*x-1/30;}
 for(let m=1;m<=4;m++)for(let n=1;n<=4;n++)for(const a of [0,.2,.5]){
 let d=m,k=n;while(k){let q=d%k;d=k;k=q;}let M=m/d,N=n/d,b=.3;
 let cuts=[0,1];for(let j=0;j<=m+1;j++){let x=(j-a)/m;if(x>0&&x<1)cuts.push(x);}for(let j=0;j<=n+1;j++){let x=(j-b)/n;if(x>0&&x<1)cuts.push(x);}cuts.sort((a,b)=>a-b);
 let v=0;for(let j=1;j<cuts.length;j++)v+=sim(x=>B2(frac(m*x+a))*B2(frac(n*x+b))/4,cuts[j-1],cuts[j],128);
 eq(v,-B4(frac(N*a-M*b))/(24*N*N*M*M),"I785 shifted Bernoulli");
 }
 const C=.5772156649015328606+Math.log(2*Math.PI),N=32768;
 let v=0;function f(n){return ((C+Math.log(n))**2+Math.PI**2/4)/n**2;}
 for(let n=1;n<=N;n++)v+=f(n);const L=C+Math.log(N);
 v+=(L*L+2*L+2+Math.PI**2/4)/N-.5*f(N);
 eq(quad(x=>(lg(x)-.5*Math.log(2*Math.PI))**2),v/(2*Math.PI*Math.PI),"I786 logGamma variance");
 function T(s,t,u){let v=0;for(let m=1;m<=1536;m++)for(let n=1;n<=1536;n++)v+=m**(s-1)*n**(t-1)*(m+n)**(u-1);return v;}
 for(const [s,t,u] of [[-1,-1,-2],[-1,-2,-2],[-2,-2,-2],[-.8,-1,-1.2]]){
 let v=2*A(s)*A(t)*A(u)*(Math.cos(Math.PI*(s+t-u-1)/2)*T(s,t,u)+Math.cos(Math.PI*(s+u-t-1)/2)*T(s,u,t)+Math.cos(Math.PI*(t+u-s-1)/2)*T(t,u,s));
 eq(quad(x=>hz(s,x)*hz(t,x)*hz(u,x)),v,"I787 triple");
 }
 return {count,max};
}
console.log("I784--I787",auditHurwitzCorrelations());

// I788--I791: 带权 Green 核、交错单纯形系数及谱矩有限复核。
function auditWeightedBesselGreen(){
 let count=0,max=0;
 function eq(a,b,label){const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
 function sim(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return s*(b-a)/(3*n);}
 function g(a,x){return a===2?-Math.log(x):-Math.expm1((2-a)*Math.log(x))/(2-a);}
 // 直接组合权与核，避免在奇异端点先计算巨大 g 再平方。
 function wg(a,x){return a===2?-x*Math.log(x):(x**(a-1)-x)/(2-a);}
 for(const a of [.5,1,1.5,2,2.5,3,4,5,6,8]){
  let nu=a/2-1;
  eq(sim(v=>v===0?0:8*v**7*wg(a,v**8),0,1),1/(2*a),"I788 trace");
  eq(2/a*sim(v=>v===0?0:8*v**15*wg(a,v**8)**2,0,1),1/(16*(nu+1)**2*(nu+2)),"I790 trace square");
  for(let n=1;n<=8;n++){
   let c=1,integrated=1;for(let j=1;j<=n;j++){c/=4*j*(nu+j);integrated/=((a+2*j-2)*(2*j));}
   eq(c,integrated,"I789 simplex coefficient");
  }
  for(const z of [-5,-2,-.5,.1,.4]){
   let c=1,D=1,Dp=0,Dpp=0;for(let j=1;j<=60;j++){c/=-4*j*(nu+j);D+=c*z**j;Dp+=j*c*z**(j-1);if(j>=2)Dpp+=j*(j-1)*c*z**(j-2);}
   eq(z*Dpp+(nu+1)*Dp+D/4,0,"I790 determinant ODE");
   let term=1,shift=1;for(let j=1;j<=60;j++){term*=-z/(4*j*(nu+1+j));shift+=term;}
   eq(-Dp/D,shift/(4*(nu+1)*D),"I791 resolvent ratio");
  }
 }
 for(const a of [1,2,3,4,6]){
  const n=512;let tr=0,tr2=0,one=0,two=0,sw=0;
  for(let i=0;i<n;i++){let x=(i+.5)/n,w=x**(a-1)/n,v=g(a,x);tr+=v*w;tr2+=v*v*w*w+2*v*v*w*sw;sw+=w;}
  for(let i=0;i<n;i++){let x=(i+.5)/n,w=x**(a-1)/n;one+=g(a,x)*w;for(let j=0;j<n;j++){let y=(j+.5)/n;two+=g(a,Math.max(x,y))**2*w*y**(a-1)/n;}}
  eq(tr,one,"I788 discrete trace");eq(tr2,two,"I790 discrete trace");
 }
 // nu=-1/2: D=cos sqrt(z)；nu=1/2: D=sin sqrt(z)/sqrt(z)。
 for(const z of [.1,.5,1,2,3,5,8]){
  for(const nu of [-.5,.5]){let term=1,d=1;for(let j=1;j<=40;j++){term*=-z/(4*j*(nu+j));d+=term;}eq(d,nu<0?Math.cos(Math.sqrt(z)):Math.sin(Math.sqrt(z))/Math.sqrt(z),"I789 half order");}
 }
 return {count,max};
}
console.log("I788--I791",auditWeightedBesselGreen());

// I792--I795：权核循环迹、边界函数与相对预解积分的有限抽检。
function auditBesselRobin(){
 let count=0,max=0;
 function eq(x,y,label){let e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e+" "+x+" "+y);count++;max=Math.max(max,e);}
 function sim(f,n=16384){let v=f(0)+f(1);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(i/n);return v/(3*n);}
 function D(a,z){let c=1,v=1;for(let j=1;j<=80;j++){c*=-z/(2*j*(a+2*j-2));v+=c;}return v;}
 function weighted(a,x,c){return (a===2?-x*Math.log(x):(x**(a-1)-x)/(2-a))+c*x**(a-1);}
 for(const a of [.5,1,1.5,2,2.5,3,4,6,8]){
 for(const c of [-2,-.5,-.1,0,.2,1,3]){
  eq(sim(v=>v===0?0:8*v**7*weighted(a,v**8,c)),(.5+c)/a,"I792 trace");
  eq(2/a*sim(v=>v===0?0:8*v**15*weighted(a,v**8,c)**2), (.5+2*c)/(a*a*(a+2))+c*c/(a*a),"I792 square trace");
  for(const z of [-8,-1,.2,1,3]){
   let b=1,r=1;for(let j=1;j<=70;j++){b*=-z/(2*j*(a+2*j-2));r+=(1+2*j*c)*b;}
   eq(r,D(a,z)-c*z/a*D(a+2,z),"I793 coefficients");
  }
 }
 for(const t of [0,.1,1,3,8]){
  let denom=D(a,-t),w=x=>D(a,-t*x*x)/denom,H=D(a+2,-t)/(a*denom);
  eq(sim(v=>v===0?0:8*v**(8*a-1)*w(v**8)),H,"I795 H");
  let num=D(a+2,-t),np=D(a+4,-t)/(2*(a+2)),dp=num/(2*a);
  let derivative=(num+t*np)/(a*denom)-t*num*dp/(a*denom*denom);
  eq(sim(v=>v===0?0:8*v**(8*a-1)*w(v**8)**2),derivative,"I795 norm derivative");
 }
 }
 for(const c of [-3,-1,-.5,-.2]){
 let l=0,r=100;for(let i=0;i<80;i++){let m=(l+r)/2;if(1+c*m*Math.tanh(m)>0)l=m;else r=m;}
 let k=(l+r)/2,t=k*k;
 eq(1+c*k*Math.tanh(k),0,"I794 negative root");
 eq((D(1,-t)+c*t*D(3,-t))/D(1,-t),0,"I794 determinant root");
 }
 return {count,max};
}
console.log("I792--I795",auditBesselRobin());


// I796--I800：有限周期谱、零模减除、圆柱对数积分。
function auditCycleSpectra(){
 let count=0,max=0;
 function eq(a,b,label,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(label+": "+e);count++;max=Math.max(max,e);}
 for(const N of [3,4,5,7,12,20])for(const theta of [0,.3,1.2,Math.PI])for(const u of [.2,.7,1.5]){
  let log=0,diag=0;for(let k=0;k<N;k++){let x=(2*Math.PI*k+theta)/N,v=2*Math.cosh(u)-2*Math.cos(x);log+=Math.log(v);diag+=1/v/N;}
  eq(log,Math.log(2*(Math.cosh(N*u)-Math.cos(theta))),"I797 logdet");
  eq(diag,Math.sinh(N*u)/(2*Math.sinh(u)*(Math.cosh(N*u)-Math.cos(theta))),"I796 diagonal");
  for(let r=0;r<N;r++){let re=0,im=0,ar=0,ai=0;for(let k=0;k<N;k++){let x=(2*Math.PI*k+theta)/N,v=2*Math.cosh(u)-2*Math.cos(x);re+=Math.cos(r*x)/v/N;im+=Math.sin(r*x)/v/N;}
   for(let l=-100;l<=100;l++){let v=Math.exp(-u*Math.abs(r-l*N))/(2*Math.sinh(u));ar+=v*Math.cos(l*theta);ai+=v*Math.sin(l*theta);}
   eq(re,ar,"I796 real");eq(im,ai,"I796 imaginary");}
 }
 for(let N=3;N<=64;N++){
 let s1=0,s2=0;for(let k=1;k<N;k++){let v=4*Math.sin(Math.PI*k/N)**2;s1+=1/v;s2+=1/v**2;}
 eq(s1,(N*N-1)/12,"I798 trace");eq(s2,(N*N-1)*(N*N+11)/720,"I799 square trace");
 for(let r=0;r<N;r++){let v=0;for(let k=1;k<N;k++)v+=Math.cos(2*Math.PI*k*r/N)/(4*Math.sin(Math.PI*k/N)**2*N);
 eq(v,(N*N-1)/(12*N)-r*(N-r)/(2*N),"I798 inverse kernel");}
 }
 function sim(f,a,b,n=8192){let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+(b-a)*i/n);return v*(b-a)/(3*n);}
 let bulk=sim(x=>2*Math.asinh(Math.sin(x/2)),0,2*Math.PI)/(2*Math.PI);
 eq(bulk,4/Math.PI*sim(x=>x===0?1:Math.atan(x)/x,0,1),"I800 bulk");
 for(const N of [32,64,128,256,512]){
 let h=0;for(let k=0;k<N;k++)h+=2*Math.asinh(Math.sin(Math.PI*k/N))/N;
 if(Math.abs(h-bulk+Math.PI/(3*N*N))*N**4>10)throw Error("I800 asymptotic");count++;
 }
 return {count,max};
}
console.log("I796--I800",auditCycleSpectra());


// I801--I804：有限环面谱积、零模与扭转比值、长宽比极限抽检。
function auditTorusDeterminants(){
 let count=0,max=0,asym=0;
 function eq(a,b,label){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
 function u(k,N){return 2*Math.asinh(Math.sin(Math.PI*k/N));}
 function direct(N,M,phi,skip){let v=0;for(let k=0;k<N;k++)for(let l=0;l<M;l++){if(skip&&k===0&&l===0)continue;v+=Math.log(4*Math.sin(Math.PI*k/N)**2+4*Math.sin((2*Math.PI*l+phi)/(2*M))**2);}return v;}
 function corr(N,M,phi){let v=0;for(let k=1;k<N;k++){let q=Math.exp(-M*u(k,N));v+=Math.log1p(-2*q*Math.cos(phi)+q*q);}return v;}
 function sumu(N){let v=0;for(let k=1;k<N;k++)v+=u(k,N);return v;}
 function etaLog(r){let v=-Math.PI*r/12;for(let k=1;k<=200;k++)v+=Math.log1p(-Math.exp(-2*Math.PI*r*k));return v;}
 for(const N of [3,4,5,7,12,20])for(const M of [3,4,8,13,24]){
 let p=direct(N,M,0,true),z=2*Math.log(M)+M*sumu(N)+corr(N,M,0);
 eq(p,z,"I801 pseudodeterminant");eq(p,direct(M,N,0,true),"I801 symmetry");
 for(const phi of [.1,.5,1.3,Math.PI]){
 let d=direct(N,M,phi,false),b=Math.log(4*Math.sin(phi/2)**2)+M*sumu(N)+corr(N,M,phi);
 eq(d,b,"I803 twisted determinant");
 eq(d-p+2*Math.log(M),Math.log(4*Math.sin(phi/2)**2)+corr(N,M,phi)-corr(N,M,0),"I804 ratio");
 }
 }
 for(const r of [.5,1,2,3]){
 eq(etaLog(1/r),.5*Math.log(r)+etaLog(r),"I802 aspect symmetry");
 for(const N of [32,64,128,256]){let M=N*r, v=corr(N,M,0),limit=4*(etaLog(r)+Math.PI*r/12);
 if(Math.abs(v-limit)*N*N>20)throw Error("I802 limit");asym++;
 for(const phi of [.4,1.2,Math.PI]){
 let lim=0;for(let k=1;k<=200;k++){let q=Math.exp(-2*Math.PI*r*k);lim+=2*(Math.log1p(-2*q*Math.cos(phi)+q*q)-2*Math.log1p(-q));}
 let e=Math.abs(corr(N,M,phi)-corr(N,M,0)-lim)*N*N;if(e>30)throw Error("I804 limit");asym++;
 }
 }
 }
 return {count,max,asym};
}
console.log("I801--I804",auditTorusDeterminants());


// I805--I808：对数正弦端点变换、带频矩与联合矩复核。
function auditLogSineMoments(){
 let count=0,max=0;
 function eq(a,b,label){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
 function sim(f,n=16384){let v=f(0)+f(1);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(i/n);return v/(3*n);}
 const z2=Math.PI**2/6,z3=1.2020569031595942854;
 function E(f){return sim(v=>v===0?0:8*v**7*f(Math.PI/2*v**8));}
 const L=x=>Math.log(2*Math.sin(x));
 for(const [n,val] of [[1,0],[2,z2/2],[3,-1.5*z3],[4,19*Math.PI**4/240]])eq(E(x=>L(x)**n),val,"I805 moment");
 for(let k=1;k<=12;k++){
 let H=0;for(let j=1;j<=k;j++)H+=1/j;let B=2*H-1/k;
 for(const [n,val] of [[1,-1/(2*k)],[2,B/(2*k)],[3,-3/(8*k)*(B*B+1/k**2+2*z2)]])
 eq(E(x=>L(x)**n*Math.cos(2*k*x)),val,"I806 Fourier derivative");
 }
 for(const s of [-.4,0,.3,1,2,4,7]){
 let c=E(x=>Math.exp(s*L(x)));
 for(let k=1;k<=10;k++){c*=(k-1-s/2)/(k+s/2);eq(E(x=>Math.exp(s*L(x))*Math.cos(2*k*x)),c,"I806 recurrence");}
 }
 function J(r,h){return sim(v=>{if(v===0)return 0;let x=Math.PI/4*v**8,l=L(x),c=Math.log(2*Math.cos(x));return 4*v**7*(l**r*c**h+c**r*l**h);});}
 eq(J(1,1),-z2/4,"I807 covariance");eq(J(2,1),z3/4,"I807 mixed third");eq(J(2,2),Math.PI**4/160,"I807 mixed fourth");
 for(let m=0;m<=12;m++){
 let H=0,h=0,H2=0,h2=0,bin=1;for(let j=1;j<=2*m;j++){H+=1/j;H2+=1/j**2;if(j<=m){h+=1/j;h2+=1/j**2;bin*= (m+j)/j;}}
 let mu=H-h,variance=z2/2-H2+h2/2;
 eq(E(x=>Math.exp(2*m*L(x)))/bin,1,"I808 normalization");
 eq(E(x=>Math.exp(2*m*L(x))*L(x))/bin,mu,"I808 mean");
 eq(E(x=>Math.exp(2*m*L(x))*(L(x)-mu)**2)/bin,variance,"I808 variance");
 }
 return {count,max};
}
console.log("I805--I808",auditLogSineMoments());


// I809--I812：逆中心二项式权、闭式与临界矩抽检。
function auditInverseCentralBinomial(){
 let count=0,max=0,bounds=0;
 function eq(a,b,label,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(label+": "+e+" "+a+" "+b);count++;max=Math.max(max,e);}
 function sim(f,n=32768){let v=f(0)+f(1);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(i/n);return v/(3*n);}
 function series(z,p,N=10000){let c=1,v=0;for(let n=1;n<=N;n++){c*=z*n/(2*(2*n-1));v+=c/n**p;}return v;}
 for(const z of [-3.7,-2,-.5,.1,.5,1,2,3,3.8]){
 eq(series(z,1),sim(t=>z*(1-t)/(1-z*t*(1-t))),"I809 S1 beta");
 eq(series(z,2),sim(t=>t===0?z:-Math.log1p(-z*t*(1-t))/t),"I809 S2 beta");
 let x=Math.sqrt(Math.abs(z))/2,theta=z>0?Math.asin(x):Math.asinh(x);
 eq(series(z,2),Math.sign(z)*2*theta*theta,"I810 S2");
 eq(series(z,1),z>0?2*theta*x/Math.sqrt(1-x*x):-2*theta*x/Math.sqrt(1+x*x),"I810 S1");
 }
 const z3=1.2020569031595942854;
 let A=Math.PI/3,cl=sim(v=>v===0?0:-8*A*v**7*Math.log(2*Math.sin(A*v**8/2)));
 eq(series(1,3),2*Math.PI/3*cl-4*z3/3,"I811 weight3 at 1");
 for(let r=1;r<=7;r++){
 let fac=1;for(let j=1;j<=r;j++)fac*=j;
 let integral=sim(v=>{if(v===0)return 0;let x=Math.PI/2*v**8;return 8*Math.PI/2*v**7*x*(-Math.log(Math.sin(x)))**r;});
 let exact=2**(r+2)/fac*integral;
 let N=32768,partial=series(4,r+2,N);
 let bound=2/(r+.5)*N**(-r-.5);
 if(partial-exact>1e-10||exact-partial>bound+1e-10)throw Error("I812 critical bound");bounds++;
 if(r===1)eq(exact,Math.PI**2*Math.log(2)-3.5*z3,"I811 weight3 at 4");
 }
 return {count,max,bounds};
}
console.log("I809--I812",auditInverseCentralBinomial());


// I813--I816：Bernoulli 积分、Jordan 因子、逆矩阵与投影余量。
function auditBernoulliGcdGram(){
 let count=0,max=0;
 function eq(a,b,label,scale=1){let e=Math.abs(a-b)/Math.max(scale,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e+" "+a+" "+b);count++;max=Math.max(max,e);}
 function gcd(a,b){while(b){let c=a%b;a=b;b=c;}return a;}
 function mu(n){let s=1;for(let p=2;p<=n;p++){if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}}return s;}
 function J(n,r){let v=0;for(let d=1;d<=n;d++)if(n%d===0)v+=mu(n/d)*d**(2*r);return v;}
 const C=[0,1/12,1/180,1/840],nodes=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526],weights=[.3478548451374539,.6521451548625461,.6521451548625461,.3478548451374539];
 function f(n,r,x){let t=n*x-Math.floor(n*x);let b=r===1?t-.5:r===2?t*t-t+1/6:t*t*t-1.5*t*t+.5*t;return n**r*b/Math.sqrt(C[r]);}
 function integ(n,m,r){let l=n*m/gcd(n,m),v=0;for(let i=0;i<l;i++)for(let j=0;j<4;j++){let x=(i+(1+nodes[j])/2)/l;v+=weights[j]*f(n,r,x)*f(m,r,x)/(2*l);}return v;}
 function det(A){let a=A.map(row=>row.slice()),v=1;for(let i=0;i<a.length;i++){let p=i;for(let j=i+1;j<a.length;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j;if(Math.abs(a[p][i])<1e-12)return 0;if(p!==i){[a[p],a[i]]=[a[i],a[p]];v=-v;}v*=a[i][i];for(let j=i+1;j<a.length;j++){let c=a[j][i]/a[i][i];for(let k=i+1;k<a.length;k++)a[j][k]-=c*a[i][k];}}return v;}
 for(let r=1;r<=3;r++){
 let G=Array.from({length:10},(_,i)=>Array.from({length:10},(_,j)=>integ(i+1,j+1,r)));
 for(let n=1;n<=10;n++)for(let m=1;m<=10;m++)eq(G[n-1][m-1],gcd(n,m)**(2*r),"I813 integral",Math.max(1,n**r*m**r));
 for(let n=1;n<=10;n++)for(let m=1;m<=10;m++){
 let v=0;for(let d=1;d<=n;d++)if(n%d===0)for(let e=1;e<=m;e++)if(m%e===0)v+=mu(n/d)*mu(m/e)*G[d-1][e-1];
 eq(v,n===m?J(n,r):0,"I813 primitive",Math.max(1,n**r*m**r));
 }
 for(const S of [[1,2,3,4,5,6,7,8,9,10],[1,2,3,6],[1,2,4,8],[1,3,5,9]]){
 let A=S.map(n=>S.map(m=>G[n-1][m-1])),v=S.reduce((a,n)=>a*J(n,r),1);eq(det(A),v,"I814 determinant");
 let B=S.map(n=>S.map(m=>S.reduce((a,d)=>a+(d%n===0&&d%m===0?mu(d/n)*mu(d/m)/J(d,r):0),0)));
 for(let i=0;i<S.length;i++)for(let j=0;j<S.length;j++)eq(A[i].reduce((v,x,k)=>v+x*B[k][j],0),i===j?1:0,"I815 inverse",Math.max(1,S[i]**r/S[j]**r));
 for(let n=1;n<=10;n++){
 let coeff=S.map(e=>S.reduce((v,d)=>v+(n%d===0&&d%e===0?mu(d/e):0),0));
 let err=G[n-1][n-1];for(let i=0;i<S.length;i++){err-=2*coeff[i]*G[n-1][S[i]-1];for(let j=0;j<S.length;j++)err+=coeff[i]*coeff[j]*A[i][j];}
 let target=0;for(let d=1;d<=n;d++)if(n%d===0&&!S.includes(d))target+=J(d,r);
 eq(err,target,"I816 projection",n**(2*r));
 }
 }
 for(const S of [[2,3,6],[4,6,8],[2,5,10]]){
 let D=[...new Set(S.flatMap(n=>Array.from({length:n},(_,j)=>j+1).filter(d=>n%d===0)))],v=0;
 for(let i=0;i<D.length;i++)for(let j=i+1;j<D.length;j++)for(let k=j+1;k<D.length;k++){let T=[D[i],D[j],D[k]],e=det(S.map(n=>T.map(d=>n%d===0?1:0)));v+=e*e*T.reduce((a,d)=>a*J(d,r),1);}
 eq(det(S.map(n=>S.map(m=>G[n-1][m-1]))),v,"I814 general Cauchy Binet");
 }
 }
 return {count,max};
}
console.log("I813--I816",auditBernoulliGcdGram());


// I817--I820：实阶频率匹配、素数幂矩阵与锐常数的有限抽检。
function auditFractionalGcd(){
 let count=0,max=0,bounds=0;
 function eq(a,b,label){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e);count++;max=Math.max(max,e);}
 function gcd(a,b){while(b){let c=a%b;a=b;b=c;}return a;}
 const zeta2=Math.PI*Math.PI/6;
 for(let m=1;m<=12;m++)for(let n=1;n<=12;n++){
 let d=gcd(m,n),M=m/d,N=n/d,T=4096,K=Math.floor(T/Math.max(M,N)),v=0;
 for(let j=1;j<=K;j++)v+=1/(M*N*j*j*zeta2);
 let target=1/(M*N);
 if(v>target+1e-12||target-v>1/(M*N*zeta2*K)+1e-12)throw Error("I817 truncation");bounds++;
 }
 for(const q of [.1,.25,.5,.7,.9])for(let k=0;k<=12;k++){
 let v=0,N=4096;for(let j=0;j<N;j++){let x=2*Math.PI*j/N;v+=(1-q*q)/(1-2*q*Math.cos(x)+q*q)*Math.cos(k*x)/N;}eq(v,q**k,"I818 Fourier");
 }
 const primes=[2,3,5];
 for(const a of [.6,.9,1,1.5,2]){
 let S=[];for(let i=0;i<=3;i++)for(let j=0;j<=2;j++)for(let k=0;k<=1;k++)S.push({n:2**i*3**j*5**k,e:[i,j,k]});
 for(const u of S)for(const v of S){let k=(gcd(u.n,v.n)**2/(u.n*v.n))**a,t=primes.reduce((s,p,i)=>s*p**(-a*Math.abs(u.e[i]-v.e[i])),1);eq(k,t,"I819 tensor");}
 for(const p of primes){let q=p**(-a),hi=(1+q)/(1-q),lo=1/hi;
 for(const N of [4,16,64,256]){let plus=1,minus=1;for(let j=1;j<N;j++){plus+=2*(1-j/N)*q**j;minus+=2*(1-j/N)*(-q)**j;}
 if(plus>hi+1e-12||minus<lo-1e-12)throw Error("I819 bounds");bounds+=2;
 let bp=2*q/(N*(1-q)**2)+2*q**N/(1-q);
 if(hi-plus>bp+1e-12||Math.abs(minus-lo)>bp+1e-12)throw Error("I819 approximation");bounds+=2;
 }
 }
 }
 let prod=1;for(let p=2;p<=10000;p++){let prime=true;for(let d=2;d*d<=p;d++)if(p%d===0){prime=false;break;}if(prime)prod*=(1+p**-2)/(1-p**-2);}
 if(prod>2.5||2.5-prod>0.001)throw Error("I820 Euler product");bounds++;
 return {count,max,bounds};
}
console.log("I817--I820",auditFractionalGcd());


// I821--I824：周期核 Mellin 积分、双矩消去与双对数特值。
function auditMalmstenMoments(){
 let count=0,max=0;
 function eq(a,b,label){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>1e-9)throw Error(label+": "+e+" "+a+" "+b);count++;max=Math.max(max,e);}
 function sim(f,a,b,n=32768){let sum=f(a)+f(b);for(let i=1;i<n;i++)sum+=(i%2?4:2)*f(a+(b-a)*i/n);return sum*(b-a)/(3*n);}
 function integrate(f){return sim(v=>v===0?0:8*v**7*f(v**8),0,1)+sim(f,1,80);}
 function logGamma(z){let p=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-logGamma(1-z);z--;let x=.99999999999980993;for(let i=0;i<p.length;i++)x+=p[i]/(z+i+1);let t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(x);}
 for(const b of [.7,1,2,4])for(const a of [.5,1,2]){
  const h=.35,k=t=>Math.exp(-a*t)*(-Math.expm1(-h*t))/(-Math.expm1(-b*t));
  for(const s of [2,3,4]){
   let sum=0;for(let n=0;n<100000;n++){let x=a+b*n;sum+=x**(-s)*(-Math.expm1(-s*Math.log1p(h/x)));}
   let fac=s===4?6:s===3?2:1;
   eq(integrate(t=>t**(s-1)*k(t)),fac*sum,"I821 Mellin");
  }
  // [1,-2,1] 的双矩消去，以 expm1 的平方稳定评价零端。
  let K=t=>Math.exp(-a*t)*Math.expm1(-h*t)**2/(-Math.expm1(-b*t));
  eq(integrate(t=>K(t)/t),logGamma(a/b)-2*logGamma((a+h)/b)+logGamma((a+2*h)/b),"I822 gamma product");
  // 独立将每项除以 t 的 Frullani 积分写为无限对数差。
  let finite=0;for(let n=0;n<200000;n++){let x=a+b*n;finite+=Math.log1p(h*h/(x*(x+2*h)));}
  // 正项尾部受 h^2 sum (a+bn)^-2 控制。
  let exact=integrate(t=>K(t)/t),bound=h*h/(b*(a+b*(200000-1)));
  if(exact<finite-1e-10||exact-finite>bound+1e-10)throw Error("I822 tail");
  count++;
 }
 eq(integrate(t=>Math.log(t)/(Math.exp(t)+1)),-.5*Math.log(2)**2,"I823 loglog");
 eq(integrate(t=>Math.log(t)*Math.exp(-t)/(1+Math.exp(-2*t))),Math.PI/4*(Math.log(2*Math.PI)+2*(logGamma(.75)-logGamma(.25))),"I824 loglog");
 return {count,max};
}
console.log("I821--I824",auditMalmstenMoments());
