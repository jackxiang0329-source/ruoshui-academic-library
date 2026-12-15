function audit(){
 let count=0,max=0;const check=(x,y)=>{const z=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(z)||z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sub=(a,b)=>a.map((x,i)=>x-b[i]),norm=a=>Math.hypot(...a);
 for(let i=1;i<=240;i++){
  const R=.5+(i%23)*.3,d=R*((i%19)/20),r=(R*R-d*d)/Math.sqrt(2*(R*R+d*d)),al=Math.asin(r/(R-d)),be=Math.asin(r/(R+d));
  check(al+be,Math.PI/2);check(1/(R-d)**2+1/(R+d)**2,1/(r*r));
  const B=[R-2*R*Math.cos(al)**2,2*R*Math.cos(al)*Math.sin(al)];
  check(norm(B),R);check(Math.sin(be),B[1]/Math.hypot(B[0]+R,B[1]));
  const q=.15+(i%17)*.07,t=.2+(i%13)*.09;
  const gaps=[q,t,Math.PI-q,Math.PI-t];
  let angle=0;const P=[[1,0]];for(let j=0;j<3;j++){angle+=gaps[j];P.push([Math.cos(angle),Math.sin(angle)]);}
  check(dot(sub(P[0],P[2]),sub(P[1],P[3])),0);
  check(Math.tan(q/2)*Math.tan((Math.PI-q)/2),1);
 }
 const A=[0,2],B=[-1,0],C=[0,-.5],D=[1,0],I=[0,1/3],P=[[-2/3,2/3],[-1/3,-1/3],[1/3,-1/3],[2/3,2/3]],V=[A,B,C,D];
 for(let j=0;j<4;j++){check(norm(sub(P[j],I)),Math.sqrt(5)/3);check(dot(sub(P[j],I),sub(V[(j+1)%4],V[j])),0);}
 check(dot(sub(P[0],P[2]),sub(P[1],P[3])),0);
 return {count,max};
}
console.log(audit());
