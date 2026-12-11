import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<344||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};
 function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let i=0;i<c.length;i++)x+=c[i]/(z+i+1);const t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 function bin(n,k){if(k<0||k>n)return 0n;let p=1n;for(let j=1;j<=k;j++)p=p*BigInt(n-j+1)/BigInt(j);return p}
 for(let n=1;n<=30;n++)for(let x=0;x<=5;x++){
  let a=1n,b=BigInt(2+x);for(let j=2;j<=n;j++){[a,b]=[b,BigInt(2+x)*b-a]}
  let p=0n;for(let j=0;j<=n;j++)p+=bin(n+j+1,2*j+1)*BigInt(x)**BigInt(j);
  if(p!==b)throw Error("I334 exact determinant");exact++;count("I334 exact determinant")
 }
 for(const L of [.5,1,2,3])for(const m of [.25,.5,1,2,3]){
  check("I331 Green trace",simp(x=>Math.sinh(m*x)*Math.sinh(m*(L-x))/(m*Math.sinh(m*L)),0,L),L/(2*m*Math.tanh(m*L))-1/(2*m*m));
  check("I332 integrated resolvent",simp(v=>{if(v===0)return L*L/6;const u=L*Math.sqrt(v);return Math.abs(u)<1e-3?L*L*(1/6-u*u/90+u**4/945):L/(2*Math.sqrt(v)*Math.tanh(u))-1/(2*v)},0,m*m),Math.log(Math.sinh(m*L)/(m*L)));
 }
 for(let m=2;m<=9;m++)for(const k of [1,1.5,2,3]){
  const angular=simp(t=>{let p=1;for(let j=0;j<m;j++)p*=Math.abs(Math.SQRT2*Math.cos(t-j*Math.PI/m));return p**(2*k)},0,2*Math.PI,8192*m)/(2*Math.PI);
  const lhs=angular*2**(m*k)*gamma(1+m*k);
  check("I335 dihedral direct polar",lhs,gamma(1+2*k)*gamma(1+m*k)/gamma(1+k)**2)
 }
 for(let n=2;n<=8;n++)for(const k of [.25,.5,1,1.5,2]){
  let a=2**(k*n*(n-1))*Math.PI**(-n/2),b=gamma(1+n*k);
  for(let j=0;j<n;j++)a*=gamma(.5+j*k)*gamma(1+(j+1)*k)/gamma(1+k);
  for(let j=1;j<n;j++)b*=gamma(1+2*j*k);b/=gamma(1+k)**n;
  check("I336 D-type gamma reduction",a,b)
 }
 for(const m of [4,6,8,10])for(let j=0;j<=m/2-1;j++)for(const z of [.1,.3,.6,.85]){
  const a=(2*j+1)/m;
  const lhs=4*simp(u=>{if(u===0)return 2/Math.sqrt(m*(1-z));let x=1-u*u,p=x**m;const v=x===0?1:-Math.expm1(m*Math.log1p(-u*u));return 2*u*x**(2*j)/Math.sqrt(v*(1-z*p))},0,1);
  let sum=1,t=1;for(let n=0;n<300;n++){t*=z*(n+.5)*(n+a)/((n+1)*(n+a+.5));sum+=t}
  check("I340 hyperelliptic period",lhs,4/m*gamma(a)*gamma(.5)/gamma(a+.5)*sum)
 }
 for(let d=2;d<=8;d++)for(const lam of [.5,1,1.5]){
  const s=2*Math.PI**(d/2)/gamma(d/2),C=Math.PI**(d/2)*gamma((d-lam)/2)/gamma(d-lam/2);
  // x=0 radial logarithmic coordinate; exponentially decaying at both ends.
  check("I343 Riesz radial mass",s*simp(u=>Math.exp((d-lam)*u-(d-lam/2)*Math.log1p(Math.exp(2*u))),-80,80,32768),C)
 }
 for(const r of [.1,.25,.5,1,2,4]){
  const f=t=>(1+t*t)**(-2.5);
  const lhs=4*Math.PI*(simp(t=>t*t*f(t),0,r)/r+simp(t=>Math.sin(t)*Math.cos(t)**2,Math.atan(r),Math.PI/2));
  check("I343 nonzero point Newton shell",lhs,4*Math.PI/3/Math.sqrt(1+r*r))
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,isolated:ledger.filter(x=>x.status==="未核实原式，隔离").map(x=>x.id),cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
