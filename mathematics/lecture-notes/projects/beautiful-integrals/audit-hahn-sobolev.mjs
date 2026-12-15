import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<329||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function gcd(a,b){a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a}
 function rat(a,b=1n){const d=gcd(a,b);return[a/d,b/d]}
 function add(x,y){return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
 function mul(x,y){return rat(x[0]*y[0],x[1]*y[1])}
 function poch(a,k){let r=1n;for(let j=0;j<k;j++)r*=BigInt(a+j);return r}
 function fact(n){return poch(1,n)}
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(let n=1;n<=8;n++)for(let m=0;m<n;m++){
  let s=[0n,1n];for(let k=0;k<=n;k++)s=add(s,rat(poch(-n,k)*poch(n+2*a+2*b-1,k)*poch(2*a+m,k),poch(2*a,k)*poch(2*a+2*b+m,k)*fact(k)));
  if(s[0]!==0n)throw Error("Hahn orthogonality");exact++;count("I317 exact orthogonality")
 }
 function simp(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 const gammaHalf=x=>{let a=2*x,r=a%2?Math.sqrt(Math.PI):1;for(let k=a%2?1:2;k<a;k+=2)r*=k/2;return r};
 for(const l of [.5,1])for(const u of [-4,-2,-1,0,.5,1,2,4]){
  const f=t=>l===.5?Math.PI/Math.cosh(Math.PI*t):t===0?1:Math.PI*t/Math.sinh(Math.PI*t);
  check("I318 Gamma Fourier",simp(t=>f(t)*Math.cos(u*t),-40,40)/(2*Math.PI),gammaHalf(2*l)/(2*Math.cosh(u/2))**(2*l))
 }
 for(let d=3;d<=16;d++){let S=2*Math.PI**(d/2)/gammaHalf(d/2),A=Math.PI**(d/2)*gammaHalf(d/2)/gammaHalf(d);
  check("I320 bubble mass",S*simp(t=>Math.sin(t)**(d-1)*Math.cos(t)**(d-1),0,Math.PI/2),A);
  check("I320 bubble energy",S*(d-2)**2*simp(t=>Math.sin(t)**(d+1)*Math.cos(t)**(d-3),0,Math.PI/2),d*(d-2)*A);
 }
 for(const q of [.2,.4,.6,.8,.9])for(let s=2;s<=7;s++){
  let a=0,b=0;for(let n=1;n<=2000;n++)a+=q**(n*(s-1))/((1-q**n)/(1-q))**s;
  for(let j=0;j<=2000;j++){let c=1;for(let k=1;k<s;k++)c*= (j+k)/k;let v=q**(s+j-1);b+=c*v/(1-v)}
  check("I328 q-zeta Lambert",a,(1-q)**s*b)
 }
 function lp(Q){let s=0;for(let n=1;n<=2000;n++)s+=Math.log1p(-(Q**n));return s}
 for(const u of [.025,.05,.1,.2,.5,1,2]){
  const Q=Math.exp(-2*Math.PI*u),p=lp(Q),r=lp(Q**3),v=lp(Q**9);
  const left=Math.exp(2*(3*p-r)+Math.log(Q)+3*v-r);
  function etaLog(t){return -Math.PI*t/12+lp(Math.exp(-2*Math.PI*t))}
  check("I329 eta quotient",left,Math.exp(6*etaLog(u)+3*etaLog(9*u)-3*etaLog(3*u)));
  check("I329 eta inversion",etaLog(u),-.5*Math.log(u)+etaLog(1/u));
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,isolated:ledger.filter(x=>x.status==="未核实原式，隔离").map(x=>x.id),cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
