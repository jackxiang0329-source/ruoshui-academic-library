// 帕普斯面积定理精确整数回归
function audit(){
 let n=0,configs=0;const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++};
 const cross=(a,b)=>a[0]*b[1]-a[1]*b[0],add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,k)=>a.map(x=>x*k);
 const points=[];for(let x=-2n;x<=2n;x++)for(let y=-2n;y<=2n;y++)points.push([x,y]);
 for(const b of points)for(const c of points){
  const det=cross(b,c);if(det<=0n)continue;
  for(const u of points)for(const v of points){
   const A=-cross(b,u),B=cross(c,v);if(A<=0n||B<=0n)continue;
   // H=u+t b, t=cross(v-u,c)/det. Use common denominator det.
   const H=add(mul(u,det),mul(b,cross(sub(v,u),c)));
   ck(cross(b,sub(H,mul(u,det)))===0n);
   ck(cross(c,sub(H,mul(v,det)))===0n);
   ck(cross(sub(c,b),H)===(A+B)*det);
   // K intersection: -H is positive combination B*b + A*c, up to scaling.
   ck(H.every((x,i)=>-x===B*b[i]+A*c[i]));
   const K=add(mul(b,B),mul(c,A));
   ck(cross(sub(c,b),sub(K,mul(b,A+B)))===0n);
   ck(cross(K,H)===0n);
   configs++;
  }
 }
 return {assertions:n,configs};
}
console.log(audit());
