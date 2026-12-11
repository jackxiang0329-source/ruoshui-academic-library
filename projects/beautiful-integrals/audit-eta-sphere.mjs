import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<414||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2])}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);const t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 const N=250;let r=Array(N+1).fill(0n);r[0]=1n;
 for(let j=0;j<4;j++){let s=Array(N+1).fill(0n);for(let n=0;n<=N;n++)for(let k=0;k*k+n<=N;k++)s[n+k*k]+=r[n]*(k===0?1n:2n);r=s}
 for(let n=1;n<=N;n++){let v=0n;for(let d=1;d<=n;d++)if(n%d===0&&d%4!==0)v+=8n*BigInt(d);if(v!==r[n])throw Error("I403 four-square");exact++;count("I403 four-square exact coefficients")}
 function eta3(t){if(t<1)return eta3(1/t)/t**1.5;let p=-Math.PI*t/4;for(let n=1;n<=50;n++)p+=3*Math.log1p(-Math.exp(-2*Math.PI*n*t));return Math.exp(p)}
 function M(s){return simp(t=>(t**(s-1)+t**(.5-s))*eta3(t),1,80,32768)}
 for(const s of [1,1.5,2,2.5,3,4]){
  let b=0;for(let n=0;n<200000;n++)b+=(-1)**n/(2*n+1)**(2*s-1);if(s===1)b=Math.PI/4;else b+=.5/(400001**(2*s-1));
  check("I401 eta Mellin",M(s),gamma(s)*(4/Math.PI)**s*b)
 }
 for(const s of [-1,0,.25,.5,1,2,3])check("I402 eta full Mellin",simp(u=>Math.exp(s*u)*eta3(Math.exp(u)),-12,12),M(s))
 function K0(x){return simp(u=>Math.exp(-x*Math.cosh(u)),0,Math.max(8,Math.log(80/x)),512)}
 let cl=0;for(let n=1;n<=300000;n++)cl+=Math.sin(n*Math.PI/3)/n**2;
 check("I405 direct cubic Bessel",simp(v=>{let x=Math.exp(v);return x*x*K0(x)**3},-32,4,8192),cl/Math.sqrt(3))
 for(const [a,b,c] of [[1,1,1],[.5,1,1.5],[2,1,.75],[.5,.5,1],[1,2,4],[2,2,2]]){
  const lhs=simp(v=>{const x=Math.exp(v);return x*x*K0(a*x)*K0(b*x)*K0(c*x)},-32,5,8192)
  const rhs=.25*simp(v=>{const D=a*a*(1+Math.exp(-v))+b*b*(1+Math.exp(v)),z=(D-c*c)/(c*c);return Math.abs(z)<1e-8?(1-z/2+z*z/3)/(c*c):Math.log1p(z)/(c*c*z)},-40,40,32768);
  check("I406 three masses direct quadrature",lhs,rhs)
 }
 function leg(l,x){if(l===0)return 1;let a=1,b=x;for(let n=1;n<l;n++){[a,b]=[b,((2*n+1)*x*b-n*a)/(n+1)]}return b}
 for(const lam of [.5,1,1.5])for(let l=0;l<=8;l++){
  let C=4*Math.PI*2**(-lam)/(1-lam/2),r=1;for(let k=0;k<l;k++)r*=(lam/2+k)/(2-lam/2+k);
  // u=v^4 makes the integrand a polynomial for these three half-integer parameters.
  check("I408 sphere Riesz eigenvalues d2",C*simp(v=>4*(1-lam/2)*v**(3-2*lam)*leg(l,1-2*v**4),0,1,65536),C*r)
 }
 function Imu(nu,r){let a=(r/2)**nu/gamma(nu+1),s=a;for(let k=1;k<100;k++){a*=r*r/(4*k*(k+nu));s+=a;if(a<1e-16*s)break}return s}
 for(const r of [.5,1,2,4])for(let l=0;l<=6;l++)check("I409 sphere exponential eigenvalues d2",2*Math.PI*simp(t=>Math.exp(r*t)*leg(l,t),-1,1,32768),(2*Math.PI)**1.5/Math.sqrt(r)*Imu(l+.5,r))
 for(let D=3;D<=7;D++)for(const a of [0,.25,.75,1,1.5,2,4]){
  const norm=simp(t=>Math.sin(t)**(D-2),0,Math.PI);
  const f=t=>{if(t===0&&a===1)return 1;const dist=Math.hypot(a-1,2*Math.sqrt(a)*Math.sin(t/2));return(Math.sin(t)/dist)**(D-2)};
  check("I410 Newton shell",simp(f,0,Math.PI)/norm,Math.max(a,1)**(2-D))
 }
 for(let D=3;D<=8;D++)for(const a of [0,.25,.75,1,1.5,2]){
  const f=r=>r===0?0:D*r**(D-1)*Math.max(a,r)**(2-D);
  const lhs=a>0&&a<1?simp(f,0,a)+simp(f,a,1):simp(f,0,1);
  check("I411 Newton ball",lhs,a<=1?D/2-(D-2)*a*a/2:a**(2-D))
 }
 for(let D=2;D<=12;D++)for(let R=2;R<=8;R++)for(let r=1;r<R;r++){
  let rhs=0n,B=1n;for(let j=0;j<=D;j++){if(j%2)rhs+=2n*B*BigInt(R)**BigInt(D-j)*BigInt(r)**BigInt(j);if(j<D)B=B*BigInt(D-j)/BigInt(j+1)}
  if(rhs!==BigInt(R+r)**BigInt(D)-BigInt(R-r)**BigInt(D))throw Error("I412 shell");exact++;count("I412 exact spherical tube polynomial")
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
