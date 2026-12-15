import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]),sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ids.length<427||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment "+x[2])}if(stack.length)throw Error("unclosed");
 let exact=0,maxerr=0;const groups={};function count(g){groups[g]=(groups[g]||0)+1}
 function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);count(g)}
 function simp(f,a,b,n=2048){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function bin(n,k){if(k<0||k>n)return 0n;let p=1n;for(let j=1;j<=k;j++)p=p*BigInt(n-j+1)/BigInt(j);return p}
 const N=100,tau=Array(N+1).fill(0n),sig=Array(N+1).fill(0n);tau[1]=1n;
 for(let d=1;d<=N;d++)for(let n=d;n<=N;n+=d)sig[n]+=BigInt(d);
 for(let n=2;n<=N;n++){let s=0n;for(let j=1;j<n;j++)s-=24n*sig[j]*tau[n-j];if(s%BigInt(n-1))throw Error("nonintegral");tau[n]=s/BigInt(n-1)}
 let p=Array(N+1).fill(0n);p[1]=1n;
 for(let m=1;m<N;m++){const q=Array(N+1).fill(0n);for(let n=1;n<=N;n++)for(let j=0;j<=24&&n+m*j<=N;j++)q[n+m*j]+=p[n]*bin(24,j)*(-1n)**BigInt(j);p=q}
 for(let n=1;n<=N;n++){if(p[n]!==tau[n])throw Error("I420 tau "+n);exact++;count("I420 exact tau product coefficients")}
 function airy(x,der=false){let h=x<0?.3:Math.max(.5,Math.sqrt(x)),end=Math.sqrt(36/h);
  return Math.exp(h*h*h/3-h*x)/Math.PI*simp(u=>{let ph=(h*h-x)*u-u*u*u/3;return Math.exp(-h*u*u)*(der?-h*Math.cos(ph)+u*Math.sin(ph):Math.cos(ph))},0,end,x<0?2048:512)}
 for(const [t,a,b] of [[1,0,0],[1,-.5,1],[1.5,1,-1],[2,0,.5],[2.5,-.5,-.5],[3,1,2]]){
  check("I415 Airy bilateral product",simp(x=>Math.exp(t*x)*airy(x+a)*airy(x+b),-40,24,2048),Math.exp(t*t*t/12-t*(a+b)/2-(a-b)**2/(4*t))/(2*Math.sqrt(Math.PI*t)))
 }
 for(const [x,y] of [[0,0],[0,1],[1,2],[-1,1],[-2,-1],[-1,-1],[2,2]]){
  const lhs=simp(u=>airy(x+u)*airy(y+u),0,18,1024),A=airy(x),B=airy(y),Ap=airy(x,true),Bp=airy(y,true);
  check("I416 Airy kernel",lhs,x===y?Ap*Ap-x*A*A:(A*Bp-Ap*B)/(x-y))
 }
 const A=airy(0),Ap=airy(0,true),M=[Ap*Ap,-A*Ap/3,A*A/5];
 for(let n=0;n<=10;n++){if(n>=3)M[n]=n*(n-1)*(n-2)/(2*(2*n+1))*M[n-3];check("I419 Airy square moments",simp(x=>x**n*airy(x)**2,0,20,4096),M[n])}
 function delta(y){let l=-2*Math.PI*y;for(let n=1;n<=100;n++)l+=24*Math.log1p(-Math.exp(-2*Math.PI*n*y));return Math.exp(l)}
 for(const y of [.4,.5,.7,1,1.5,2,3]){
  let f=0;for(let n=1;n<=N;n++)f+=Number(tau[n])*Math.exp(-2*Math.PI*n*y);
  check("I420 tau Fourier reconstruction",f,delta(y));
  check("I421 eta24 modular inversion",delta(y),y**(-12)*delta(1/y))
 }
 for(const y of [.4,.5,.75,1,1.5]){
  let rhs=0;for(let n=1;n<=N;n++)rhs+=Number(tau[n])**2*Math.exp(-4*Math.PI*n*y);
  const lhs=simp(x=>{let re=0,im=0;for(let n=1;n<=N;n++){const v=Number(tau[n])*Math.exp(-2*Math.PI*n*y);re+=v*Math.cos(2*Math.PI*n*x);im+=v*Math.sin(2*Math.PI*n*x)}return re*re+im*im},0,1,512);
  // scale by the magnitude of the Parseval value (rather than absolute error at small height).
  check("I422 Fourier square Parseval",lhs/rhs,1)
 }
 function gammaHalf(z){let p=Number.isInteger(z)?1:Math.sqrt(Math.PI);for(let j=Number.isInteger(z)?1:.5;j<z;j++)p*=j;return p}
 function zeta(s){let v=0;for(let n=1;n<=5000;n++)v+=n**(-s);return v}
 function Khalf(s,z){let a=1,b=1;for(let k=1;k<=s-1;k++){b*=(s-1+k)*(s-k)/(k*2*z);a+=b}return Math.sqrt(Math.PI/(2*z))*Math.exp(-z)*a}
 for(const x of [0,.2,.5])for(const y of [.8,1,1.5])for(const s of [4,5]){
  let direct=0;for(let m=-80;m<=80;m++)for(let n=-80;n<=80;n++)if(m||n)direct+=((m+n*x)**2+(n*y)**2)**(-s);
  let v=0;for(let n=1;n<=30;n++)for(let k=1;k<=30;k++)v+=(k/n)**(s-.5)*Khalf(s,2*Math.PI*k*n*y)*Math.cos(2*Math.PI*k*n*x);
  const rhs=2*zeta(2*s)+2*Math.sqrt(Math.PI)*gammaHalf(s-.5)/gammaHalf(s)*y**(1-2*s)*zeta(2*s-1)+8*Math.PI**s*y**(.5-s)/gammaHalf(s)*v;
  check("I423 direct lattice vs Bessel expansion",direct,rhs)
 }
 for(const x of [0,.2,.5])for(const y of [.5,1,2,3]){
  let a=-Math.PI*y/12,b=Math.PI*y/3;for(let n=1;n<=80;n++){const q=Math.exp(-2*Math.PI*n*y);a+=.5*Math.log1p(-2*q*Math.cos(2*Math.PI*n*x)+q*q);for(let k=1;k<=80;k++)b+=4*q**k*Math.cos(2*Math.PI*k*n*x)/k}
  check("I424 eta product logarithm vs Fourier sum",-4*a,b)
 }
 for(const L of [.5,1,2])for(const m of [.25,.5,1,2])for(const frac of [.2,.5,.8]){
  let a=L*frac;const G=x=>Math.sinh(m*Math.min(a,x))*Math.sinh(m*(L-Math.max(a,x)))/(m*Math.sinh(m*L));
  const g=G(a),coth=x=>1/Math.tanh(x);
  const lhs=simp(x=>G(x)**2,0,a)+simp(x=>G(x)**2,a,L);
  const rhs=g/(2*m)*(1/m+L*coth(m*L)-a*coth(m*a)-(L-a)*coth(m*(L-a)));
  check("I427 Green mass derivative",lhs,rhs);
  const d1=x=>Math.cosh(m*x)*Math.sinh(m*(L-a))/Math.sinh(m*L),d2=x=>-Math.sinh(m*a)*Math.cosh(m*(L-x))/Math.sinh(m*L);
  check("I425 Green extremal energy",simp(x=>d1(x)**2+m*m*G(x)**2,0,a)+simp(x=>d2(x)**2+m*m*G(x)**2,a,L),g)
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
function sourceAudit(src,index){
 const stripped=src.split("\n").map(l=>l.replace(/(?<!\\)%.*$/,"")).join("\n");
 let depth=0;for(let i=0;i<stripped.length;i++){if(stripped[i]==="\\"){i++;continue}if(stripped[i]==="{")depth++;if(stripped[i]==="}"&&--depth<0)throw Error("unmatched brace");}if(depth!==0)throw Error("unclosed brace");
 let math=null,line=1;for(let i=0;i<stripped.length;i++){const c=stripped[i];if(c==="\n")line++;if(c==="\\"){const n=stripped[i+1];if(n==="["||n==="("){if(math)throw Error("nested math line "+line);math=n}else if(n==="]"||n===")"){if(math!==(n==="]"?"[":"("))throw Error("math close line "+line);math=null}i++;continue}if(c==="$"){if(math==="$")math=null;else if(!math)math="$";else throw Error("dollar in math line "+line)}}if(math)throw Error("unclosed math");
 for(const x of src.matchAll(/\\Source\{([^\n]+)\}/g))if(/(^|[^\\])[_#&]/.test(x[1]))throw Error("source special character");
 const entries=[...src.matchAll(/\\IntEntry\{(I\d+)\}\{([^\n]+)\}/g)].map(x=>({id:x[1],title:x[2]}));if(index.entries.length!==entries.length||entries.some((e,i)=>e.id!==index.entries[i].id||e.title!==index.entries[i].title))throw Error("index mismatch");
 const ids=new Set(entries.map(e=>e.id)),pairs=new Set();for(const r of index.relations){const key=[r.id,r.related].sort().join(":");if(!ids.has(r.id)||!ids.has(r.related)||r.id===r.related||pairs.has(key))throw Error("invalid relation");pairs.add(key)}
 return {braceBalance:depth,mathDelimiters:"balanced",sourceSpecialCharacters:"no unescaped underscore/hash/ampersand in single-line source tags",indexEntries:entries.length,indexRelations:pairs.size,limitation:"lexical subset check for this manuscript, not a TeX parser or compiler"};
}
const index=JSON.parse(readFileSync(new URL('dedup-index.json',import.meta.url),'utf8'));
console.log(JSON.stringify({...audit(main,ledger),sourceAudit:sourceAudit(main,index)},null,2));
