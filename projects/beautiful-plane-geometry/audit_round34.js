function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const z=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const cross=(u,v)=>u[0]*v[1]-u[1]*v[0];
 for(let i=1;i<=240;i++){
  const u=-3+(i%17)*.25,v=u+.2+(i%13)*.31,L=v-u,m=(u+v)/2;
  const area=(x,y,z)=>Math.abs(cross([y-x,y*y-x*x],[z-x,z*z-x*x]))/2;
  const T=area(u,m,v);
  check(T,L**3/8);check(area(u,(u+m)/2,m),T/8);check(area(m,(m+v)/2,v),T/8);
  for(let N=1;N<=6;N++){const sum=T*(1-4**(-N))/(1-.25),rem=4*T/3-sum;check(rem,4*T/3*4**(-N));if(rem>L**3/4*4**(-N)+1e-9)throw Error("exhaustion bound");}
  const a=.5+(i%21)*.3,b=a*(.2+(i%9)*.075),c=Math.sqrt(a*a-b*b),e=c/a,D=a*a/c-c,p=e*D;
  check(p,b*b/a);check(2*p/(1-e*e),2*a);
  for(const t of [.1,.4,.9,1.3,1.57,2.2,2.8]){
   const C=Math.cos(t),S=Math.sin(t),r=p/(1+e*C),q=p/(1-e*C),x=c+r*C,y=r*S,X=c-q*C,Y=-q*S;
   check(x*x/(a*a)+y*y/(b*b),1);check(X*X/(a*a)+Y*Y/(b*b),1);
   check(1/r+1/q,2/p);check(r+q,2*p/(1-e*e*C*C));
   const P=2*a,R=P/(1+C),Q=P/(1-C);
   check(R,2*a-R*C);check(Q,2*a+Q*C);check(1/R+1/Q,2/P);
  }
  const x=(i%19-9)*.4,y=(i%23-11)*.3,dist=Math.hypot(x-a,y),h=Math.abs(x+a),z=dist*dist-h*h;
  check(z,y*y-4*a*x);
  if(z>1e-10){for(const sign of [-1,1]){const t=(y+sign*Math.sqrt(z))/(2*a);check(a*t*t-y*t+x,0);check(Math.hypot(x+a,y-2*a*t),dist);}}
 }
 const P=[1.6,3*Math.sqrt(3)/5],Q=[0,-Math.sqrt(3)];
 check(P[0]**2/4+P[1]**2/3,1);check(Q[0]**2/4+Q[1]**2/3,1);
 check(cross([P[0]-1,P[1]],[Q[0]-1,Q[1]]),0);
 check(Math.hypot(P[0]-1,P[1]),.5*(4-P[0]));check(Math.hypot(Q[0]-1,Q[1]),.5*(4-Q[0]));
 return {count,max};
}
console.log(audit());
