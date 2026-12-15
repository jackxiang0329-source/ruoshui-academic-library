// 第85轮：九点圆、西姆松线、垂心反射及范奥贝尔向量等式。
function audit(){
 let n=0,triangles=0,simson=0,quadrilaterals=0;const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,k)=>a.map(x=>x*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],norm=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0];
 const R=100n,pts=[];for(let t=-3n;t<=3n;t++){const d=1n+t*t;pts.push([R*(1n-t*t)/d,R*2n*t/d])}pts.push([-R,0n]);for(const x of pts)ck(norm(x)===R*R);
 function foot(P,A,B){const v=sub(B,A),d=norm(v);return [add(mul(A,d),mul(v,dot(sub(P,A),v))),d]}
 for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)for(let k=j+1;k<pts.length;k++){
  const A=pts[i],B=pts[j],C=pts[k],H=add(add(A,B),C);
  ck(dot(sub(H,A),sub(B,C))===0n);ck(dot(sub(H,B),sub(C,A))===0n);
  for(const [a,b,c] of [[A,B,C],[B,C,A],[C,A,B]]){
   const [F,d]=foot(a,b,c);ck(norm(sub(mul(F,2n),mul(H,d)))===R*R*d*d);
   ck(norm(sub(add(b,c),H))===R*R);ck(norm(a)===R*R);
   const [G,e]=foot(H,b,c);ck(norm(sub(mul(G,2n),mul(H,e)))===R*R*e*e);
  }triangles++;
  for(const P of [...pts,[0n,0n],[200n,0n],[17n,-23n]]){
   const [D,d]=foot(P,B,C),[E,e]=foot(P,C,A),[F,f]=foot(P,A,B);
   ck((cross(sub(mul(D,e),mul(E,d)),sub(mul(F,e),mul(E,f)))===0n)===(norm(P)===R*R));simson++;
  }
 }
 const grid=[];for(let x=-1n;x<=1n;x++)for(let y=-1n;y<=1n;y++)grid.push([x,y]);
 const cw=([x,y])=>[y,-x],ccw=([x,y])=>[-y,x],center=(a,b)=>add(add(a,b),cw(sub(b,a)));
 for(const A of grid)for(const B of grid)for(const C of grid)for(const D of grid){
  const U=center(A,B),V=center(B,C),W=center(C,D),T=center(D,A),q=sub(U,W),r=sub(V,T);
  ck(r.every((x,i)=>x===ccw(q)[i]));ck(norm(q)===norm(r));ck(dot(q,r)===0n);quadrilaterals++;
 }
 return {assertions:n,triangles,simson,quadrilaterals};
}
console.log(audit());
