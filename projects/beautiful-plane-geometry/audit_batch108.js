function audit(){
 let checks=0;const cases={orthic:0,quadrilateral:0,parabola:0,vecten:0,packing:0,pal:0};const ok=(p,m)=>{if(!p)throw Error(m+" "+checks);checks++};
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(k,a)=>[k*a[0],k*a[1]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],norm=a=>dot(a,a),J=a=>[-a[1],a[0]],zero=[0n,0n];
 for(let c=1n;c<=12n;c++)for(let x=-12n;x<=16n;x++)for(let y=1n;y<=12n;y++){
  const u=[c,0n],v=[x,y],w=sub(v,u),A=norm(w),B=norm(v),C=norm(u),L=A*B*C,ab=dot(u,v),bc=-dot(u,w),ca=dot(v,w);
  const D=add(mul(L,u),mul((-dot(u,w))*B*C,w)),E=mul(ab*A*C,v),F=mul(ab*A*B,u);
  ok(cross(sub(E,D),sub(F,D))===2n*ab*bc*ca*cross(u,v)*L,"195 signed orthic area");
  ok(norm(sub(E,F))===A*ab*ab*A*L,"194 EF squared"); // L²/(BC)=A*L
  ok(norm(sub(F,D))===B*bc*bc*B*L,"194 FD squared");
  ok(norm(sub(D,E))===C*ca*ca*C*L,"194 DE squared");
  ok((cross(sub(E,D),sub(F,D))===0n)===(ab*bc*ca===0n),"195 degeneration");
  cases.orthic++;
  const X=add(add(u,v),sub(J(u),J(v))),Y=add(v,J(v)),Z=sub(u,J(u)),S=A+B+C,T=cross(u,v);
  ok(norm(X)===norm(sub(Y,Z))&&dot(X,sub(Y,Z))===0n,"212 rotation");
  ok(4n*cross(sub(X,Z),sub(Y,Z))===16n*T+4n*S,"212 doubled centers area"); // cross doubled vectors = 4T+S
  ok(S*S>=12n*T*T,"212 sharp area lower bound");
  cases.vecten++;
 }
 for(let a=1n;a<=8n;a++)for(let b=1n;b<=8n;b++)for(let c=1n;c<=8n;c++)for(let d=1n;d<=8n;d++)for(let t=-4n;t<=4n;t++){
 const P=[a,0n],Q=[t*b,b],R=[-c,0n],S=[-t*d,-d],p2=norm(sub(P,R)),q2=norm(sub(Q,S));
 const defect=norm(sub(P,Q))+norm(sub(R,S))-norm(sub(Q,R))-norm(sub(S,P));
 const area2=cross(P,Q)+cross(Q,R)+cross(R,S)+cross(S,P);
 ok(4n*area2*area2+defect*defect===4n*p2*q2,"076 exact area");
 ok((defect===0n)===(t===0n),"076 equality");cases.quadrilateral++;
 }
 for(let k=-30n;k<=30n;k++)for(let l=1n;l<=30n;l++){
 if(k===0n)continue;
 // u=k/l, v=-l/k, common denominator h=k*l; coordinates scaled by h².
 const h=k*l,U=k*k,V=-l*l;
 const P=[U*U,2n*U*h],Q=[V*V,2n*V*h],F=[h*h,0n];
 ok(U*V===-h*h,"092 orthogonal");
 ok(cross(sub(P,F),sub(Q,F))===0n,"092 focal chord");
 ok(norm(sub(P,Q))===(U-V)**4n,"092 focal length");
 ok((U-V)**2n>=4n*h*h,"092 minimal length");cases.parabola++;
 }
 let seed=108;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
 for(let r=0;r<1000;r++){
 const n=2+r%18,p=[],set=new Set;while(p.length<n){const v=[BigInt(rnd()%31),BigInt(rnd()%29)],key=v.join(',');if(!set.has(key)){set.add(key);p.push(v)}}
 let lo=null,hi=0n;for(let i=0;i<n;i++)for(let j=0;j<i;j++){const d=norm(sub(p[i],p[j]));lo=lo===null||d<lo?d:lo;hi=d>hi?d:hi;}
 const z=BigInt(n-1)*lo-hi;
 ok(z<=0n||z*z<4n*lo*hi,"252 strict disk packing");cases.packing++;
 }
 const d=Math.sqrt(3),p=[[-1.5,-d/2],[.7,-1.1],[1.5,d/2],[.2,1.5],[-1.4,.4]];
 for(const [x,y] of p)for(let j=0;j<3;j++){let theta=(30+120*j)*Math.PI/180;ok(Math.abs(x*Math.cos(theta)+y*Math.sin(theta))<=d+1e-12,"245 inside hexagon");}
 for(let i=0;i<p.length;i++)for(let j=0;j<i;j++)ok(Math.hypot(p[i][0]-p[j][0],p[i][1]-p[j][1])<=2*d+1e-12,"245 diameter");
 ok(Math.abs(Math.hypot(p[0][0]-p[2][0],p[0][1]-p[2][1])-2*d)<1e-12,"245 diameter attained");cases.pal++;
 return {checks,...cases};
}
console.log(JSON.stringify(audit()));
