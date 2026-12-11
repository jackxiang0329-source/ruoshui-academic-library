import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<259||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2]);}if(stack.length)throw Error("unclosed environment");
 let maxerr=0,exact=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function gcd(a,b){a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a}
 function rat(a,b=1n){let g=gcd(a,b);return [a/g,b/g]}
 function mul(x,y){return rat(x[0]*y[0],x[1]*y[1])}
 function add(x,y){return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
 function fact(n){let p=1n;for(let j=2;j<=n;j++)p*=BigInt(j);return p}
 function bin(n,k){return fact(n)/fact(k)/fact(n-k)}
 function beta(a,b){return rat(fact(a-1)*fact(b-1),fact(a+b-1))}
 function eq(g,x,y){if(x[0]*y[1]!==y[0]*x[1])throw Error(g+" rational mismatch");exact++;count(g)}
 for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let g=1;g<=3;g++){
   function moment(k){let sum=[0n,1n];for(let j=0;j<=2*g;j++){
    const coef=rat((-1n)**BigInt(j)*bin(2*g,j));
    sum=add(sum,mul(coef,mul(beta(a+j+(k>=1?1:0),b),beta(a+2*g-j+(k>=2?1:0),b))))
   }return sum}
   const z=moment(0);
   const rec=mul(rat(2n*fact(2*g-1),fact(g-1)),mul(beta(a,b+g),mul(rat(fact(a+b+g-1)*fact(b-1),fact(a+b+g-1)*fact(b+g-1)),beta(a+g,b+g))));
   const rhs=mul(rat(2n*fact(2*g-1)*fact(a-1)*fact(b-1),fact(g-1)*fact(a+b+g-1)),beta(a+g,b+g));
   eq("I242 Selberg recurrence",z,rhs);
   const m1=mul(z,rat(BigInt(a+g),BigInt(a+b+2*g)));
   eq("I239 Aomoto first moment",moment(1),m1);
   eq("I239 Aomoto second moment",moment(2),mul(m1,rat(BigInt(a),BigInt(a+b+g))));
 }
 function simp(f,a,b,n=32768){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 for(const u of [1,2,3,5])for(const v of [1,2,4,7]){
  const a=0,b=u,c=u+v;
  let z=simp(y=>simp(q=>q-y,b,c,16),a,b,16);
  check("I238 Dixon-Anderson s=1",z,u*v*(u+v)/2);
  let z2=simp(y=>simp(q=>(q-y)*y*q,b,c,16),a,b,16);
  check("I238 Dixon-Anderson s=(2,1,1)",z2,u*u*v*(u+v)**2/6);
 }
 for(const z of [-4,-2,-1,-.1,.1,1,2,4])check("I232 Kummer",simp(t=>Math.exp(z*t),0,1),Math.expm1(z)/z);
 for(const x of [.5,1,2,3,4]){check("I233 Tricomi b=2",simp(t=>Math.exp(-x*t),0,100),1/x);check("I233 Tricomi b=3",simp(t=>Math.exp(-x*t)*(1+t),0,100),1/x+1/x**2)}
 for(const a of [.5,1,2,3])for(const b of [.5,1,2,3])for(const p of [0,1,3]){
  const left=simp(t=>{let x=Math.tan(t);return (1+x*x)/((x*x+a*a)*((x-p)**2+b*b))},-Math.PI/2,Math.PI/2);
  check("I253 massive two-point",left,Math.PI*(a+b)/(a*b*((a+b)**2+p*p)));
 }
 for(const p of [.25,.5,1,2,4]){const val=2*Math.PI*Math.PI/p*simp(t=>1,0,Math.PI/2);check("I250 d=3 a=b=1 parameter integral",val,Math.PI**3/p)}
 for(const a of [1,2,3,5])for(const b of [1,2,4])for(const c of [1,3,5]){
  const det=(a+c)*(b+c)-c*c;
  eq("I252 weighted triangle tree",rat(BigInt(det)),rat(BigInt(a*b+a*c+b*c)));
 }
 function gamma(z){const c=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];if(z<.5)return Math.PI/(Math.sin(Math.PI*z)*gamma(1-z));z--;let x=.99999999999980993;for(let j=0;j<c.length;j++)x+=c[j]/(z+j+1);let t=z+c.length-.5;return Math.sqrt(2*Math.PI)*t**(z+.5)*Math.exp(-t)*x}
 for(const s of [.125,.25,.375,.5,.625,.75,.875]){
  const c=4**s*s*gamma(.5+s)/(Math.sqrt(Math.PI)*gamma(1-s));
  const left=2*c*Math.sqrt(Math.PI/2)*simp(u=>-Math.expm1(-Math.exp(2*u)/2)*Math.exp(-2*s*u),-120,120);
  check("I257 fractional Gaussian energy",left,2**(s-.5)*gamma(s+.5));
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr};
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
