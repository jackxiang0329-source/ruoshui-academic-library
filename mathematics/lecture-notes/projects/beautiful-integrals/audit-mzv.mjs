import { readFileSync } from 'node:fs';
function audit(main,ledger){
  const ids=[...main.matchAll(/\\IntEntry\{(I\d+)\}/g)].map(x=>x[1]);
  const sources=[...main.matchAll(/\\Source\{([^}]+)\}/g)];
  if(ledger.length!==500||new Set(ledger.map(x=>x.id)).size!==500||ledger.some(x=>x.status==="待审")||ids.length<170||ids.some((x,i)=>x!=="I"+String(i+1).padStart(2,"0"))||sources.length!==ids.length)throw Error("结构检查失败");
  const stack=[];for(const x of main.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])throw Error("环境不匹配 "+x[2]);}if(stack.length)throw Error("环境未闭合");
  const groups={};let maxerr=0;const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};
  const rat=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
  const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const sub=(x,y)=>add(x,[-y[0],y[1]]);
  const div=(x,d)=>rat(x[0],x[1]*d);
  const eq=(g,x,y)=>{if(x[0]*y[1]!==x[1]*y[0])throw Error(g+" 精确校验失败");groups[g]=(groups[g]||0)+1};
  const num=(g,x,y)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(y));if(!Number.isFinite(e)||e>1e-10)throw Error(g+" 数值校验失败");groups[g]=(groups[g]||0)+1;maxerr=Math.max(maxerr,e)};
  const C=(n,k)=>{let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v};
  for(let w=3;w<=10;w++)for(let n=2;n<=12;n++)for(let m=1;m<n;m++){
    let a=[0n,1n];for(let j=2;j<w;j++)a=add(a,rat(1n,BigInt(n)**BigInt(j)*BigInt(m)**BigInt(w-j)));
    let b=div(sub(rat(1n,BigInt(n)*BigInt(m)**BigInt(w-2)),rat(1n,BigInt(n)**BigInt(w-1))),BigInt(n-m));
    eq("I157 有限几何和",a,b)
  }
  for(let p=2;p<=9;p++)for(let q=2;q<=9;q++){
    let a=0n;for(let i=0;i<p;i++)a+=C(q-1+i,i);for(let j=0;j<q;j++)a+=C(p-1+j,j);
    eq("I159 交错路径计数",rat(a),rat(C(p+q,p)))
  }
  for(let p=1;p<=5;p++)for(let q=1;q<=5;q++)for(let x=1;x<=4;x++)for(let y=1;y<=4;y++){
    const X=BigInt(x),Y=BigInt(y),Z=X+Y;
    let a=[0n,1n];for(let i=0;i<p;i++)a=add(a,rat(C(q-1+i,i),Z**BigInt(q+i)*X**BigInt(p-i)));
    for(let j=0;j<q;j++)a=add(a,rat(C(p-1+j,j),Z**BigInt(p+j)*Y**BigInt(q-j)));
    eq("I166 部分分式",a,rat(1n,X**BigInt(p)*Y**BigInt(q)))
  }
  function li(s,x){let a=0,term=x;for(let n=1;n<=2000;n++){a+=term/n**s;term*=x;if(Math.abs(term)<1e-17)break}return a}
  for(let j=1;j<=19;j++){let x=j/20;num("I149 反射",li(2,x)+li(2,1-x),Math.PI**2/6-Math.log(x)*Math.log1p(-x))}
  for(let j=1;j<=9;j++){let x=j/20;num("I150 Landen",li(2,-x/(1-x))+li(2,x),-.5*Math.log1p(-x)**2)}
  for(let s=1;s<=8;s++)for(let j=1;j<=9;j++){let x=j/10;num("I152 二阶单位根",li(s,x)+li(s,-x),2**(1-s)*li(s,x*x))}
  return {sections:ids.length,proofs:(main.match(/\\begin\{proof\}/g)||[]).length,sources:sources.length,cases:Object.values(groups).reduce((x,y)=>x+y,0),groups,maxerr}
}
const main=readFileSync(new URL('main.tex',import.meta.url),'utf8');
const ledger=JSON.parse(readFileSync(new URL('audit-ledger.json',import.meta.url),'utf8'));
console.log(JSON.stringify(audit(main,ledger),null,2));
