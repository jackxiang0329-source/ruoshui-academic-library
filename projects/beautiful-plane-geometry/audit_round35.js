function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const z=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,k)=>a.map(x=>k*x),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],len=a=>Math.hypot(...a),unit=a=>mul(a,1/len(a)),dist=(a,b)=>len(sub(a,b));
 for(let i=1;i<=240;i++){
  const a=.5+(i%23)*.23,b=.4+(i%19)*.21;
  for(const t of [-1.4,-.7,0,.4,1.3]){
   const c=Math.hypot(a,b),F=[c,0],G=[-c,0],X=[a*Math.cosh(t),b*Math.sinh(t)];
   const u=unit(sub(X,F)),v=unit(sub(X,G)),n=unit([X[0]/(a*a),-X[1]/(b*b)]);
   const E=add(G,mul(v,2*a)),H=mul(add(F,E),.5);
   check(dist(X,E),dist(X,F));check(dist(G,E),2*a);check(dot(sub(X,H),sub(E,F)),0);
   check(len(H),a);check(dot(sub(X,H),n),0);
   const refl=sub(u,mul(n,2*dot(u,n)));check(refl[0],v[0]);check(refl[1],v[1]);
   const E2=sub(X,mul(u,dist(X,G))),K=mul(add(G,E2),.5);
   check(len(K),a);check(dot(sub(X,K),n),0);
  }
  const B=a*(.3+(i%9)*.07),C=Math.sqrt(a*a-B*B),F=[C,0],G=[-C,0];
  for(const t of [0,.4,1,2,3,4,5]){
   const X=[a*Math.cos(t),B*Math.sin(t)],u=unit(sub(X,F)),v=unit(sub(X,G)),n=unit([X[0]/(a*a),X[1]/(B*B)]);
   const E=add(G,mul(v,2*a)),H=mul(add(E,F),.5);
   check(dist(X,F),dist(X,E));check(dist(G,E),2*a);check(dot(sub(X,H),n),0);
   const refl=sub(u,mul(n,2*dot(u,n)));check(refl[0],-v[0]);check(refl[1],-v[1]);
   // normals from the focal unit vectors are orthogonal
   check(dot(add(u,v),sub(u,v)),0);
  }
 }
 const X=[3,2.5],F=[3,0],G=[-3,0],E=[9/13,20/13],H=[24/13,10/13];
 check(dist(G,E),4);check(dist(F,X),dist(E,X));check(H[1],1.5*H[0]-2);check(X[1],1.5*X[0]-2);check(len(H),2);
 return {count,max};
}
console.log(audit());
