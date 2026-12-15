function audit(){
 let count=0,max=0;
 const check=(a,b,scale=1)=>{const r=Math.abs(a-b)/Math.max(1,scale,Math.abs(a),Math.abs(b));if(r>1e-8)throw Error("residual "+r);max=Math.max(max,r);count++;};
 for(let i=1;i<=240;i++){
  const r1=.2+(i%23)*.35,r2=.3+(i%19)*.4,k=.7+(i%7)*.2;
  const alpha=k*k/(2*r1),beta=k*k/(2*r2),m=(alpha-beta)/2,sigma=(alpha+beta)/2;
  const t0=Math.sqrt(alpha*beta)+.4*sigma;
  const circle=t=>{const q=t*t-alpha*beta;return {x:k*k*m/q,y:k*k*t/q,r:k*k*sigma/q};};
  for(const sign of [-1,1]){
   for(let n=0;n<5;n++){
    const t=sign*(t0+2*n*sigma),c=circle(t),next=circle(t+sign*2*sigma);
    check(Math.hypot(c.x-r1,c.y),c.r+r1);check(Math.hypot(c.x+r2,c.y),c.r+r2);
    check(Math.hypot(c.x-next.x,c.y-next.y),c.r+next.r);
    const q=c.x*c.x+c.y*c.y-c.r*c.r;
    check(k*k*c.x/q,m);check(k*k*c.y/q,t);check(k*k*c.r/q,sigma);
   }
  }
 }
 for(let i=1;i<=200;i++){
  const k=.1+(i%29)*.17;if(Math.abs(k-1)<1e-10)continue;
  const h=(1+k*k)/(k*k-1),r=2*k/Math.abs(1-k*k),v=(i%17)-8;
  check((h+1)*(h-1),r*r);check(h*h+v*v,r*r+1+v*v);
  const t=Math.sqrt(h*h-1),d=Math.hypot(h,v),R=Math.hypot(1,v);
  check(t,r);check(d*d,R*R+r*r);
 }
 const figure=[1,2,3].map(t=>({cy:t/(t*t-.25),rr:.5/(t*t-.25)}));
 for(let j=0;j<figure.length;j++){const a=figure[j];check(Math.hypot(1,a.cy),1+a.rr);if(j)check(figure[j-1].cy-a.cy,figure[j-1].rr+a.rr);}
 return {count,max};
}
console.log(audit());
