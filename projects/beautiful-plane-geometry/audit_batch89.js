function audit(){
 const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],scale=([a,b],n)=>[a*n,b*n],J=([a,b])=>[-b,a],dot=([a,b],[c,d])=>a*c+b*d,cross=([a,b],[c,d])=>a*d-b*c,norm=x=>dot(x,x),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let checks=0,bottema=0,bottemaCollapsed=0,thebault=0,thebaultCollapsed=0,spiral=0,tangent=0;
 const ok=(x)=>{if(!x)throw new Error('assertion '+checks);checks++};
 for(let x=-4;x<=4;x++)for(let y=-4;y<=4;y++)for(let z=-4;z<=4;z++)for(let w=-4;w<=4;w++){
  const b=[x,y],c=[z,w];if(cross(b,c)===0)continue;
  bottema++;
  for(const sign of [-1,1]){
   const u=scale(J(c),-sign),v=sub(b,scale(J(sub(b,c)),sign)),m=sub(b,scale(J(b),sign)),c0=add(b,scale(J(b),sign));
   ok(eq(add(u,v),m));
   ok(eq(sub(u,v),scale(J(sub(c0,scale(c,2))),sign)));
   ok(norm(sub(u,v))===norm(sub(c0,scale(c,2))));
   ok(eq(u,v)===eq(scale(c,2),c0));
   if(eq(u,v))bottemaCollapsed++;
  }
  if(cross(b,c)<0)continue;
  thebault++;
  const g=add(b,c),verts=[[0,0],b,g,c];
  for(const sign of [-1,1]){
   const centers=verts.map((a,i)=>{const q=verts[(i+1)%4];return sub(add(a,q),scale(J(sub(q,a)),sign))});
   const d=centers.map((a,i)=>sub(centers[(i+1)%4],a));
   ok(eq(d[1],scale(J(d[0]),sign)));
   ok(eq(d[2],scale(d[0],-1)));ok(eq(d[3],scale(d[1],-1)));
   ok(eq(add(centers[0],centers[2]),scale(g,2)));
   ok(eq(add(centers[1],centers[3]),scale(g,2)));
   ok(norm(d[0])===2*(norm(b)+norm(c))+4*sign*cross(b,c));
   ok((norm(d[0])===0)===(sign===-1&&eq(c,J(b))));
   if(norm(d[0])===0)thebaultCollapsed++;
  }
 }
 const vals=[-3,-2,-1,1,2,3];
 for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){
  if(!y)continue;const f=[x,y];
  for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals){
   if(a===b||c===d)continue;
   spiral++;const L1=[a*y,c*norm(f)-x*a],L2=[b*y,d*norm(f)-x*b];
   const N=sub(L1,L2),dir=J(N),num=dot(L1,dir),den=y*norm(dir),M=scale(dir,num);
   ok(norm(N)>0);
   ok((num===0)===(a*d===b*c));
   ok((cross(L1,L2)===0)===(a*d===b*c));
   if(!num)tangent++;
   ok(y*norm(M)===den*dot(L1,M));
   ok(y*norm(M)===den*dot(L2,M));
   const k=sub([b-a,0],scale(f,d-c)),rhs=scale(f,c*(b-a)-a*(d-c));
   ok(eq(mul(k,M),scale(rhs,den)));
   if(num)for(const endpoint of [[a,0],[b,0],scale(f,c),scale(f,d)])ok(!eq(M,scale(endpoint,den)));
  }
 }
 return {checks,bottema,bottemaCollapsed,thebault,thebaultCollapsed,spiral,tangent};
}
console.log(JSON.stringify(audit()));
