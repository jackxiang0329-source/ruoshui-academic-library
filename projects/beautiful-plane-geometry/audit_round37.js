function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const z=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(z)||z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const dot=(u,v)=>u[0]*v[0]+u[1]*v[1],mul=(u,k)=>u.map(x=>x*k),add=(u,v)=>u.map((x,i)=>x+v[i]),sub=(u,v)=>u.map((x,i)=>x-v[i]),len=u=>Math.hypot(...u),unit=u=>mul(u,1/len(u));
 for(let i=1;i<=240;i++){
  const b=.55+(i%19)*.21,a=b+(i%17)*.19,A=a*a,B=b*b,c=Math.sqrt(A-B);
  const Q=u=>[u[0]/A,u[1]/B],boundary=u=>dot(u,Q(u));
  for(const t of [.12,.7,1.4,2.1,3.7,5.4]){
   let X=[a*Math.cos(t),b*Math.sin(t)];
   const N=unit(Q(X)),W=[-N[1],N[0]],ang=.15+(i%11)*.23;
   let v=add(mul(N,-Math.sin(ang)),mul(W,Math.cos(ang)));
   const J=Math.abs(dot(v,Q(X))),eta=A*B*J*J;
   if(!(J>0&&J<=1/b+1e-12))throw Error("J range");
   for(let j=0;j<5;j++){
    const l=-2*dot(v,Q(X))/dot(v,Q(v)),Y=add(X,mul(v,l)),n=[-v[1],v[0]],h=dot(n,X);
    check(boundary(Y),1);check(Math.abs(dot(v,Q(Y))),J);
    check(l*dot(v,Q(v))/2,J);check((c*n[0]-h)*(-c*n[0]-h),B-eta);
    check(A*n[0]*n[0]+B*n[1]*n[1]-h*h,eta);
    const N2=unit(Q(Y)),w=sub(v,mul(N2,2*dot(v,N2)));
    check(len(w),1);check(Math.abs(dot(w,Q(Y))),J);
    if(Math.abs(dot(v,N2))+1e-10<b*J)throw Error("angle bound");
    X=Y;v=w;
   }
  }
  const eta=A*B/(A+B),a0=A/Math.sqrt(A+B),b0=B/Math.sqrt(A+B),T=[a**3/(A+B),b**3/(A+B)];
  check(a0*a0,A-eta);check(b0*b0,B-eta);
  check(T[0]/a+T[1]/b,1);check(T[0]**2/(a0*a0)+T[1]**2/(b0*b0),1);
  check(T[0]/(a0*a0),1/a);check(T[1]/(b0*b0),1/b);
  const P=[[a,0],[0,b],[-a,0],[0,-b]];
  for(let j=0;j<4;j++){
   const X=P[j],v=unit(sub(X,P[(j+3)%4])),w=unit(sub(P[(j+1)%4],X)),N=unit(Q(X));
   const refl=sub(v,mul(N,2*dot(v,N)));
   check(refl[0],w[0]);check(refl[1],w[1]);check(Math.abs(dot(v,Q(X))),1/Math.sqrt(A+B));
  }
 }
 check((64/25)/4+(27/25)/3,1);check((64/25)**2/(3.2**2)+(27/25)**2/(1.8**2),1);
 return {count,max};
}
console.log(audit());
