function audit(){
 let count=0,max=0;const check=(x,y)=>{const z=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(z)||z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,k)=>a.map(x=>x*k),norm=a=>Math.hypot(...a);
 const meet=(a,b,c,d)=>{const u=sub(b,a),v=sub(d,c);return add(a,mul(u,cross(sub(c,a),v)/cross(u,v)));};
 const tangentVertex=(p,q,r)=>{const a=add(p,q);return mul(a,r*r/(r*r+dot(p,q)));};
 const polygonArea=v=>Math.abs(v.reduce((z,p,i)=>z+cross(p,v[(i+1)%4]),0))/2;
 for(let i=1;i<=360;i++){
  const r=.5+(i%17)*.15,x=r*(.2+(i%23)*.14),y=r*(.3+(i%19)*.16),z=r*r/x,w=r*r/y,l=[x,y,z,w],g=l.map(t=>2*Math.atan(t/r));
  check(g.reduce((a,b)=>a+b,0),2*Math.PI);check(g[0]+g[2],Math.PI);check(g[1]+g[3],Math.PI);
  const E=[r,0];let angle=0;const P=[E];for(let j=1;j<=3;j++){angle+=g[j];P.push([r*Math.cos(angle),r*Math.sin(angle)]);}
  const V=P.map((q,j)=>tangentVertex(P[(j+3)%4],q,r));
  for(let j=0;j<4;j++){const a=V[j],b=V[(j+1)%4],q=P[j];check(norm(sub(a,q)),l[j]);check(norm(sub(b,q)),l[(j+1)%4]);check(dot(sub(a,q),q),0);check(dot(sub(b,q),q),0);}
  const a=x+y,b=y+z,c=z+w,d=w+x,s=x+y+z+w,K=polygonArea(V);
  check(a*c,r*r*(x+y)**2/(x*y));check(b*d,(x*y+r*r)**2/(x*y));check(a*b*c*d,r*r*s*s);check(K,r*s);check(K,Math.sqrt(a*b*c*d));
  const J=meet(V[0],V[2],V[1],V[3]),T=meet(P[0],P[2],P[1],P[3]);check(J[0],T[0]);check(J[1],T[1]);check(dot(sub(P[0],P[2]),sub(P[1],P[3])),0);
  const R=norm(sub(V[0],meet(mul(add(V[0],V[1]),.5),add(mul(add(V[0],V[1]),.5),[-(V[1][1]-V[0][1]),V[1][0]-V[0][0]]),mul(add(V[1],V[2]),.5),add(mul(add(V[1],V[2]),.5),[-(V[2][1]-V[1][1]),V[2][0]-V[1][0]]))));
  if(K<4*r*r-1e-9||K>2*R*R+1e-9)throw Error("area bounds");
  // General noncyclic tangential quadrilateral: all four consecutive normal gaps in (0,pi).
  const gaps=[Math.PI/2+.24*Math.sin(i),Math.PI/2+.29*Math.cos(i),Math.PI/2-.16*Math.sin(i),Math.PI/2-.08*Math.sin(i)-.29*Math.cos(i)];
  let t=0;const Q=[[r,0]];for(let j=0;j<3;j++){t+=gaps[j];Q.push([r*Math.cos(t),r*Math.sin(t)]);}
  const W=Q.map((q,j)=>tangentVertex(Q[(j+3)%4],q,r)),M=meet(W[0],W[2],W[1],W[3]),N=meet(Q[0],Q[2],Q[1],Q[3]);
  check(M[0],N[0]);check(M[1],N[1]);
 }
 const A=[0,2],B=[-1,0],C=[0,-.5],D=[1,0],I=[0,1/3],P=[[-2/3,2/3],[-1/3,-1/3],[1/3,-1/3],[2/3,2/3]],V=[A,B,C,D];
 for(let j=0;j<4;j++){check(norm(sub(P[j],I)),Math.sqrt(5)/3);check(dot(sub(P[j],I),sub(V[(j+1)%4],V[j])),0);}
 const T=meet(P[0],P[2],P[1],P[3]);check(T[0],0);check(T[1],0);check(dot(sub(P[0],P[2]),sub(P[1],P[3])),0);
 return {count,max};
}
console.log(audit());
