// 精确整数穷举：托勒密不等式的共线及重合点等号分类。
let count=0;
for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let c=-4;c<=4;c++)for(let d=-4;d<=4;d++){
 const dist=(x,y)=>Math.abs(x-y);
 const lhs=dist(a,c)*dist(b,d),rhs=dist(a,b)*dist(c,d)+dist(a,d)*dist(b,c);
 const adjacent=a===b||b===c||c===d||d===a;
 const distinct=new Set([a,b,c,d]).size===4;
 const alternating=distinct&&((Math.min(a,c)<Math.min(b,d)&&Math.min(b,d)<Math.max(a,c)&&Math.max(a,c)<Math.max(b,d))||(Math.min(b,d)<Math.min(a,c)&&Math.min(a,c)<Math.max(b,d)&&Math.max(b,d)<Math.max(a,c)));
 if(lhs>rhs||(lhs===rhs)!==(adjacent||alternating))throw Error(`counterexample ${[a,b,c,d]}`);
 count++;
}
console.log(`round119: ${count} exact collinear quadruples passed`);
