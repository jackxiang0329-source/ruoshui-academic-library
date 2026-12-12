function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const z=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 for(let i=1;i<=220;i++){
  const R=1+(i%19)*.25,j=R*((i%17)-8)/10,h=(i%7)*.2;
  for(const t of [-.95,-.6,0,.5,.95]){
   const x=h+t*Math.sqrt(R*R-j*j),y=(R+j)/2-(x-h)**2/(2*(R-j));
   if(!(y>0&&y<R))throw Error("parabola domain");
   check(Math.hypot(x-h,y-j),R-y);
   check((x-h)**2,2*(j-R)*y+R*R-j*j);
  }
  const d=.5+(i%11)*.4,ra=.3+(i%13)*.2,rb=.4+(i%17)*.17,delta=ra-rb;
  for(const rho of [.1,.5,2,5]){
   const u=ra+rho,v=rb+rho;
   if(Math.abs(delta)<d&&d<u+v){
    const x=(u*u-v*v)/(2*d),y=Math.sqrt(u*u-(x+d/2)**2);
    check(Math.hypot(x+d/2,y),u);check(Math.hypot(x-d/2,y),v);check(Math.hypot(x+d/2,y)-Math.hypot(x-d/2,y),delta);
   }
  }
  const a=.7+(i%23)*.18,b=a*(.2+(i%7)*.1),c=Math.sqrt(a*a-b*b);
  for(const t of [.1,.5,1,2,3,4,5]){
   const x=a*Math.cos(t),y=b*Math.sin(t);
   for(const sign of [-1,1])check(Math.hypot(x-sign*c,y),(c/a)*Math.abs(x-sign*a*a/c));
  }
  const B=.4+(i%19)*.17,C=Math.hypot(a,B);
  for(const t of [-2,-.7,0,.6,2]){
   const y=B*Math.sinh(t);
   for(const branch of [-1,1]){
    const x=branch*a*Math.cosh(t);
    for(const sign of [-1,1])check(Math.hypot(x-sign*C,y),(C/a)*Math.abs(x-sign*a*a/C));
   }
  }
 }
 check(Math.hypot(2,0)+1,3);check(Math.hypot(2,0),3-1);
 const x=7/8,y=Math.sqrt(495)/8;
 check(Math.hypot(x+2,y),4);check(Math.hypot(x-2,y),3);check(x,.5*Math.sqrt(1+y*y/3.75));
 check(Math.hypot(0,1.5),.5*3);
 for(const d of [1,2,3,4]){
  const ra=d+1,rb=1,rho=2,x=d/2+rb+rho;
  check(Math.abs(x+d/2),ra+rho);check(Math.abs(x-d/2),rb+rho);
 }
 return {count,max};
}
console.log(audit());
