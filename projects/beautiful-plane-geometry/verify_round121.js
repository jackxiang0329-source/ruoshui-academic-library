// 精确整数回归：闭矩形、线段、点的投影与残差；不替代一般证明。
let count=0;
const check=b=>{if(!b)throw Error('failed assertion '+count);count++};
const sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sq=a=>dot(a,a);
for(let w=0;w<=4;w++)for(let h=0;h<=4;h++){
 const P=x=>[Math.max(0,Math.min(w,x[0])),Math.max(0,Math.min(h,x[1]))];
 const pts=[];for(let i=-2;i<=6;i++)for(let j=-2;j<=6;j++)pts.push([i,j]);
 for(const x of pts){const p=P(x),r=sub(x,p);for(const z of [[0,0],[w,0],[w,h],[0,h]])check(dot(r,sub(z,p))<=0);
 for(const y of pts){const q=P(y),t=sub(y,q),d=sub(x,y),a=sub(p,q),b=sub(r,t);check(sq(a)<=dot(a,d));check(sq(a)+sq(b)<=sq(d));check(sq(b)<=sq(d));const delta=sq(t)-sq(r);check(delta<=2*dot(r,sub(y,x))+sq(d));check(delta>=2*dot(t,sub(y,x))-sq(d));}}
}
console.log(`round121: ${count} exact integer checks passed`);
