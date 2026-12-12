function audit(){
 let count=0,max=0;
 const check=(x,y)=>{const z=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(z)||z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],sub=(a,b)=>a.map((x,i)=>x-b[i]),norm=a=>Math.hypot(...a),dist=(a,b)=>norm(sub(a,b));
 const area=p=>Math.abs(p.reduce((r,x,i)=>r+cross(x,p[(i+1)%4]),0))/2;
 const checkQuad=(p,cyclic)=>{const [a,b,c,d]=p.map((q,i)=>dist(q,p[(i+1)%4])),s=(a+b+c+d)/2,e=dist(p[0],p[2]),f=dist(p[1],p[3]),K=area(p);
  const u=sub(p[0],p[1]),v=sub(p[2],p[1]),w=sub(p[2],p[3]),t=sub(p[0],p[3]);
  const B=Math.acos(Math.max(-1,Math.min(1,dot(u,v)/(a*b)))),D=Math.acos(Math.max(-1,Math.min(1,dot(w,t)/(c*d))));
  const M=(s-a)*(s-b)*(s-c)*(s-d);
  check(16*K*K,4*e*e*f*f-(a*a+c*c-b*b-d*d)**2);
  check(K*K,M-a*b*c*d*Math.cos((B+D)/2)**2);
  if(cyclic){check(K*K,M);check(B+D,Math.PI);check(e*e,(a*c+b*d)*(a*d+b*c)/(a*b+c*d));check(2*K,(a*b+c*d)*Math.sin(B));}
  else if(K*K>M+1e-9)throw Error("maximum");
 };
 for(let i=1;i<=360;i++){
  const R=.7+(i%17)*.2;
  const angles=[.05,.45+(i%13)*.07,1.55+(i%9)*.08,3.9+(i%11)*.1];
  const P=angles.map(t=>[R*Math.cos(t),R*Math.sin(t)]);checkQuad(P,true);
  const short=[.2,.45+(i%13)*.025,.95+(i%9)*.04,1.6+(i%11)*.045];
  checkQuad(short.map(t=>[R*Math.cos(t),R*Math.sin(t)]),true);
  const q=[[0,0],[2+(i%13)*.09,0],[2.6+(i%11)*.06,1.1+(i%7)*.1],[-.3,1.4+(i%17)*.07]];checkQuad(q,false);
  const alpha=.2+(i%17)*.11,beta=.3+(i%13)*.15;
  const o=[0,alpha,alpha+beta,Math.PI+beta].map(t=>[R*Math.cos(t),R*Math.sin(t)]);
  check(dot(sub(o[0],o[2]),sub(o[1],o[3])),0);
  const l=o.map((q,j)=>dist(q,o[(j+1)%4]));
  check(l[0]**2+l[2]**2,4*R*R);check(l[1]**2+l[3]**2,4*R*R);
  checkQuad(o,true);
 }
 for(const t of [[15,100,190,285],[30,70,110,160]])checkQuad(t.map(v=>[1.55*Math.cos(v*Math.PI/180),1.55*Math.sin(v*Math.PI/180)]),true);
 return {count,max};
}
console.log(audit());
