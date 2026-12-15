import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]), sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<215||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("structure");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("environment mismatch "+x[2]);}if(stack.length)throw Error("unclosed environment");
 let maxerr=0;const groups={};let exact=0;function check(g,a,b,tol=1e-9){let e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(g+" "+a+" != "+b+" err "+e);maxerr=Math.max(maxerr,e);groups[g]=(groups[g]||0)+1}
 function simpson(f,a,b,n=16384){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return(b-a)*s/(3*n)}
 function fact(n){let z=1n;for(let k=2;k<=n;k++)z*=BigInt(k);return z}
 function det(M){let A=M.map(r=>r.slice()),d=1n;for(let k=0;k<A.length-1;k++){let p=A[k][k];if(!p)throw Error("pivot");for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(A[i][j]*p-A[i][k]*A[k][j])/d;d=p;}return A[A.length-1][A.length-1]}
 for(let n=1;n<=8;n++)for(let a=0;a<=8;a++){let D=det(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>fact(a+i+j))));let P=1n;for(let j=0;j<n;j++)P*=fact(j)*fact(a+j);if(D!==P)throw Error("Hankel");exact++;groups["I203 Laguerre Hankel"]=(groups["I203 Laguerre Hankel"]||0)+1}
 function gammaHalf(x){let n=2*x;if(n%1!==0||n<=0)throw Error("half integer required");let z=n%2?Math.sqrt(Math.PI):1;for(let k=n%2?1:2;k<n;k+=2)z*=k/2;return z}
 for(let k=0;k<=8;k++){let a=k+1.5;const v=gammaHalf(a)**2*simpson(r=>(1-r*r)**k,-1,1);check("I195 2阶矩阵Gamma",v,Math.sqrt(Math.PI)*gammaHalf(a)*gammaHalf(a-.5))}
 const dens=(x,m,s)=>Math.exp(-(x-m)*(x-m)/(2*s))/Math.sqrt(2*Math.PI*s);
 for(const a of [.5,1,2,4])for(const b of [.5,1,2,4])for(const m of [-2,0,2]){let s=(a+b)/2;check("I210 Hellinger",simpson(x=>Math.sqrt(dens(x,0,a)*dens(x,m,b)),-30,30),Math.pow(a*b,.25)/Math.sqrt(s)*Math.exp(-m*m/(8*s)))}
 for(let v=1;v<=12;v++){const c=gammaHalf((v+1)/2)/(Math.sqrt(v*Math.PI)*gammaHalf(v/2));check("I212 Student归一化",simpson(t=>c*Math.sqrt(v)*Math.cos(t)**(v-1),-Math.PI/2,Math.PI/2),1)}
 for(const s of [-3,-2,-1,0,2,4,6]){const zz=({"-3":1/120,"-2":0,"-1":-1/12,"0":-.5,"2":Math.PI**2/6,"4":Math.PI**4/90,"6":Math.PI**6/945})[s];
 check("I214 eta双曲核",2**(s-1)*simpson(x=>Math.cos(s*Math.atan(x))/(Math.pow(1+x*x,s/2)*Math.cosh(Math.PI*x/2)),0,60),(1-2**(1-s))*zz);
 check("I215 Abel-Plana",2**(s-1)/(s-1)-2**s*simpson(x=>Math.sin(s*Math.atan(x))/(Math.pow(1+x*x,s/2)*(Math.exp(Math.PI*x)+1)),0,40,65536),zz)}
 for(const alpha of [1,2]){let p=.5;const c=Math.PI/(2*gammaHalf(1+p)*Math.sin(Math.PI*p/2));const v=simpson(u=>-Math.expm1(-Math.exp(alpha*u))*Math.exp(-p*u),-70,70)/c;
 if(alpha===1)check("I213 Cauchy绝对矩",v,1/Math.cos(Math.PI*p/2));else {const gamma34=4*simpson(t=>t*t*Math.exp(-(t**4)),0,5);check("I213 Gaussian绝对矩",v,2**p*gamma34/Math.sqrt(Math.PI));}}
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),exact,groups,maxerr};
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
