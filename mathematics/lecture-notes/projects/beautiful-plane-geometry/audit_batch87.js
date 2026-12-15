// 第87轮：根轴、射影共线与正极点平移精确回归。
function audit(){
 let n=0,pappus=0,desargues=0,parallel=0,radical=0,orthocircle=0;
 const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),nz=a=>a.some(x=>x!==0n);
 const vals=[-2n,-1n,0n,1n,2n];
 const triples=[];for(const a of vals)for(const b of vals)for(const c of vals)if(a!==b&&b!==c&&a!==c)triples.push([a,b,c]);
 for(const [a,b,c] of triples)for(const [d,e,f] of triples){
  const A=[1n,0n,a],B=[1n,0n,b],C=[1n,0n,c],U=[0n,1n,d],V=[0n,1n,e],W=[0n,1n,f];
  const meet=(x,y,z,t)=>cross(cross(x,y),cross(z,t));
  const X=meet(A,V,U,B),Y=meet(A,W,U,C),Z=meet(B,W,V,C),L=cross(X,Y);
  ck(nz(X)&&nz(Y)&&nz(Z));ck(nz(L)&&dot(L,Z)===0n);ck(nz(cross(X,Z))&&nz(cross(Y,Z)));pappus++;
 }
 for(const a of vals)for(const b of vals)for(const c of vals){if(!a||!b||!c||1n+a+b+c===0n)continue;
  const A=[1n,0n,0n],B=[0n,1n,0n],C=[0n,0n,1n],O=[1n,1n,1n],shift=(P,t)=>P.map((x,i)=>x+t*O[i]);
  const Ap=shift(A,a),Bp=shift(B,b),Cp=shift(C,c);
  const X=cross(cross(A,B),cross(Ap,Bp)),Y=cross(cross(B,C),cross(Bp,Cp)),Z=cross(cross(C,A),cross(Cp,Ap)),L=cross(X,Y);
  ck(nz(X)&&nz(Y)&&nz(Z));ck(nz(L)&&dot(L,Z)===0n);ck(nz(cross(X,Z))&&nz(cross(Y,Z)));desargues++;
 }
 // Horizontal parallel lines, exact orthopole in common denominator.
 for(let b=1n;b<=9n;b++)for(let c=-4n;c<=9n;c++)for(let h=1n;h<=6n;h++)for(let t=-4n;t<=4n;t++){
  const A=[0n,0n],B=[b,0n],C=[c,h],D=h,X=c*h,Y=c*(b-c)+h*t; // Q=(c, c(b-c)/h+t) ? solve A equation (c-b)c+h*y=ht.
  const P=[A,B,C], normals=[[c-b,h],[-c,-h],[b,0n]];
  for(let i=0;i<3;i++)ck(normals[i][0]*(X-D*P[i][0])+normals[i][1]*(Y-D*t)===0n);
  parallel++;
 }
 // Collinear centers: root-axis compatibility, including equal centers.
 for(let b=-3n;b<=3n;b++)for(let c=-3n;c<=3n;c++)for(let r=1n;r<=4n;r++)for(let s=1n;s<=4n;s++)for(let t=1n;t<=4n;t++){
  const A=2n*b,B=b*b+r*r-s*s,C=2n*c,D=c*c+r*r-t*t;
  const inconsistent=(!A&&!!B)||(!C&&!!D)||(A*D!==B*C);
  const possible=inconsistent?false:(!A&&!C?true:(A?C*B===D*A:A*D===B*C));
  ck(possible===!inconsistent);
  if(possible&&(A||C)){const [num,den]=A?[B,A]:[D,C];ck(A*num===B*den&&C*num===D*den);}
  radical++;
 }
 // 3-4-5 example and scaled general radii: inradius square is abc/(a+b+c).
 for(let a=1n;a<=12n;a++)for(let b=1n;b<=12n;b++)for(let c=1n;c<=12n;c++){
  const s=a+b+c,x=a+b,y=b+c,z=c+a;
  const k=2n*(x*x*y*y+y*y*z*z+z*z*x*x)-x**4n-y**4n-z**4n;
  ck(k===16n*s*a*b*c);orthocircle++;
 }
 return {assertions:n,pappus,desargues,parallel,radical,orthocircle};
}
console.log(audit());
