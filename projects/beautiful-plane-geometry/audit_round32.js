function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const r=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(r>1e-9)throw Error("residual "+r);count++;max=Math.max(max,r);};
 for(let i=1;i<=240;i++){
  const r=.25+(i%19)*.3,R=r+.2+(i%17)*.4,q=R-r,m=(R+r)/(4*R*r),sig=q/(4*R*r);
  const circle=n=>{const D=R*r+n*n*q*q;return {x:R*r*(R+r)/D,h:2*n*R*r*q/D,rho:R*r*q/D};};
  for(const n of [0,1,2,3,7,21,100]){
   const c=circle(n),v=circle(n+1),D=m*m+4*n*n*sig*sig-sig*sig;
   check(c.x,m/D);check(c.h,2*n*sig/D);check(c.rho,sig/D);check(c.h,2*n*c.rho);
   check(Math.hypot(c.x-R,c.h),R-c.rho);check(Math.hypot(c.x-r,c.h),r+c.rho);
   check(Math.hypot(c.x-v.x,c.h-v.h),c.rho+v.rho);
   check(Math.hypot(c.x-R,c.h)+Math.hypot(c.x-r,c.h),R+r);
   if(n>0&&!(c.h>c.rho))throw Error("height");
  }
  const c=circle(1000000);check(1e12*c.rho,R*r/q);check(1e6*c.h,2*R*r/q);
  for(const d of [0,q*.4,q]){
   const a=(R+r)/2,b=Math.sqrt(a*a-d*d/4);
   for(let j=0;j<16;j++){
    const t=2*Math.PI*j/16,x=d/2+a*Math.cos(t),y=b*Math.sin(t),op=Math.hypot(x,y),cp=Math.hypot(x-d,y),rho=R-op;
    check(op+cp,R+r);check(cp,r+rho);
    if(rho<(q-d)/2-1e-9||rho>(q+d)/2+1e-9)throw Error("radius range");
    if(rho<=1e-10&&!(d===q&&j===0))throw Error("unexpected zero");
   }
  }
  const a=r,b=R-r,t=a*b/(a+b),h=2*Math.sqrt(a*t);
  check(Math.hypot(a-t,h),a+t);check(Math.hypot(a-b-t,h),a+b-t);
  if(!(h>t))throw Error("twin height");
 }
 const P=[1,Math.sqrt(21)/2],T=[1.6,2*Math.sqrt(21)/2.5],U=[1.6,Math.sqrt(21)/5];
 check(Math.hypot(...P),2.5);check(Math.hypot(P[0]-2,P[1]),2.5);
 check(Math.hypot(...T),4);check(Math.hypot(T[0]-P[0],T[1]-P[1]),1.5);
 check(Math.hypot(U[0]-2,U[1]),1);check(Math.hypot(U[0]-P[0],U[1]-P[1]),1.5);
 return {count,max};
}
console.log(audit());
