import { readFileSync } from 'node:fs';
function audit(main,ledger){
 const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]), sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
 if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<193||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("结构检查失败");
 const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("环境不匹配 "+x[2]);}if(stack.length)throw Error("环境未闭合");
 let maxerr=0;const groups={};
 function check(group,a,b,tol=1e-9){const e=Math.abs(a-b)/Math.max(1,Math.abs(b));if(!Number.isFinite(e)||e>tol)throw Error(group+" failed "+a+" != "+b+" err="+e);maxerr=Math.max(maxerr,e);groups[group]=(groups[group]||0)+1}
 function simpson(f,a,b,n=8192){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return (b-a)*s/(3*n)}
 function K(k){return simpson(t=>1/Math.sqrt(1-(k*Math.sin(t))**2),0,Math.PI/2)}
 function E(k){return simpson(t=>Math.sqrt(1-(k*Math.sin(t))**2),0,Math.PI/2)}
 function agm(a,b){for(let i=0;i<40;i++){[a,b]=[(a+b)/2,Math.sqrt(a*b)];if(Math.abs(a-b)<=1e-15*Math.max(a,b))break}return(a+b)/2}
 for(let i=1;i<=19;i++){let k=i/20,kc=Math.sqrt(1-k*k),h=(1-kc)/(1+kc),kk=K(k),ee=E(k),kh=K(h),eh=E(h);
  check("I171 AGM",kk,Math.PI/(2*agm(1,kc)));
  check("I172 K导数",simpson(t=>k*Math.sin(t)**2/(1-(k*Math.sin(t))**2)**1.5,0,Math.PI/2),ee/(k*(1-k*k))-kk/k);
  check("I172 E导数",simpson(t=>-k*Math.sin(t)**2/Math.sqrt(1-(k*Math.sin(t))**2),0,Math.PI/2),(ee-kk)/k);
  check("I173 Legendre",kk*E(kc)+ee*K(kc)-kk*K(kc),Math.PI/2);
  check("I175 Landen K",kk,(1+h)*kh);
  check("I175 Landen E",ee,(2*eh-(1-h*h)*kh)/(1+h));
 }
 const gamQuarter=4*simpson(x=>Math.exp(-(x**4)),0,5);
 const k0=K(1/Math.sqrt(2));
 check("I174 自互补K",k0,gamQuarter**2/(4*Math.sqrt(Math.PI)));
 check("I174 自互补E",E(1/Math.sqrt(2)),k0/2+Math.PI/(4*k0));
 function heat(t,x){return Math.exp(-x*x/(4*t))/Math.sqrt(4*Math.PI*t)}
 for(const t of [.25,.5,1,2])for(const s of [.25,.5,1,2])for(const x of [-2,-1,0,1,2])check("I185 热核卷积",simpson(y=>heat(t,x-y)*heat(s,y),-30,30),heat(t+s,x));
 for(const a of [.25,.5,1,2])for(const lambda of [.25,.5,1,2,4]){
  const left=a/(2*Math.sqrt(Math.PI))*simpson(u=>Math.exp(-u/2-a*a*Math.exp(-u)/4-lambda*Math.exp(u)),-20,20);
  check("I188 从属公式",left,Math.exp(-a*Math.sqrt(lambda)));
  const res=simpson(u=>Math.exp(u/2-lambda*Math.exp(u)-a*a*Math.exp(-u)/4)/Math.sqrt(4*Math.PI),-20,20);
  check("I186 格林核",res,Math.exp(-a*Math.sqrt(lambda))/(2*Math.sqrt(lambda)));
 }
 for(const t of [.25,.5,1,2,4])for(const x of [-3,-1,0,1,3]){
  let a=0,b=0;for(let m=-40;m<=40;m++)a+=heat(t,x+2*Math.PI*m);
  for(let n=-40;n<=40;n++)b+=Math.exp(-t*n*n)*Math.cos(n*x)/(2*Math.PI);
  check("I191 圆周热核",a,b);
 }
 return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,pending:ledger.filter(x=>x.status==="待专项核验").length,cases:Object.values(groups).reduce((a,b)=>a+b,0),groups,maxerr};
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
