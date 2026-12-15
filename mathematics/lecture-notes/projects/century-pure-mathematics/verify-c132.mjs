// C132 局部密度的独立有限枚举；不是一般素数公式的证明。
function verify(p) {
  const q=p*p, mod=(n,m)=>((n%m)+m)%m, triples=new Map();
  // 每个射影线性因子取 x+ty 或 y；乘非零标量，建立三重型及其根。
  for(let t=0;t<=p;t++)for(let k=1;k<p;k++){
    const v=t===p?[0,0,0,k]:[k,3*k*t,3*k*t*t,k*t*t*t].map(x=>mod(x,p));
    triples.set(v.join(","),t===p?[1,0]:[mod(-t,p),1]);
  }
  let total=0,U=0,V=0,triple=0,tripleGood=0;
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    if(a%p===0&&b%p===0&&c%p===0&&d%p===0)continue;
    total++;
    const D=b*b*c*c-4*a*c*c*c-4*b*b*b*d-27*a*a*d*d+18*a*b*c*d;
    const valid=p===2?(mod(D,4)===1||[8,12].includes(mod(D,16))):mod(D,q)!==0;
    if(valid)V++;
    const root=triples.get([a%p,b%p,c%p,d%p].join(","));
    let good=false;
    if(root){triple++;const [x,y]=root;good=mod(a*x*x*x+b*x*x*y+c*x*y*y+d*y*y*y,q)!==0;if(good)tripleGood++;}
    if(valid||good)U++;
  }
  // 使用整数交叉相乘，不用浮点近似判定。
  const pass=total===p**8-p**4&&U*p*(p*p+1)===total*(p**3-1)&&V*(p*p+1)===total*(p*p-1)&&triple*(p*p+1)===total&&tripleGood*p===triple*(p-1);
  if(!pass)throw new Error("局部计数不一致 p="+p);
  return {p,total,U,V,triple,tripleGood,pass};
}
const results=[2,3,5].map(verify);
console.log(JSON.stringify(results,null,2));
