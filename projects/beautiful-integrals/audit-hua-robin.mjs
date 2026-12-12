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
