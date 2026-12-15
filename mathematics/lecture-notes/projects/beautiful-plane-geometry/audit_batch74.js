// 第74轮：焦点准线、共轭直径、平行弦中点和梯形内切椭圆的精确整数回归。
function audit(){
 let n=0;const ck=b=>{if(!b)throw Error("断言 "+(n+1));n++};
 const v=(...a)=>a.map(BigInt),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
 const sgn=x=>x>0n?1:x<0n?-1:0;
 let focus=0,diameters=0,hyperbola=0,parabola=0,newton=0;
 for(const [E,D] of [v(1,3),v(1,2),v(1,1),v(2,1),v(3,2),v(3,1)])for(let d=1n;d<=4n;d++){
  for(let k=-4n;k<=4n;k++)for(const side of [1n,-1n]){
   const H=1n+k*k,C=1n-k*k,S=2n*k,den=D*H-side*E*C;
   if(den*side<=0n)continue;
   const R=side*E*d*H,x=d*den*H+R*C,y=R*S,z=den*H;
   ck(z!==0n);ck(D*D*((x-d*z)**2n+y*y)===E*E*x*x);ck(sgn(x*z)===Number(side));focus++;
  }
  for(const sign of [1n,-1n]){const x=d*D,y=sign*E*d,z=D;ck(D*D*((x-d*z)**2n+y*y)===E*E*x*x)}
 }
 for(let a=1n;a<=5n;a++)for(let b=1n;b<=a;b++)for(let t=-4n;t<=4n;t++){
  const H=1n+t*t,C=1n-t*t,S=2n*t,u=[a*C,b*S],w=[-a*S,b*C];
  const U=dot(u,u),V=dot(w,w),W=dot(u,w),cross=u[0]*w[1]-u[1]*w[0];
  ck(U+V===(a*a+b*b)*H*H);ck(cross===a*b*H*H);ck(U*V-W*W===cross*cross);
  ck((U-V)**2n+4n*W*W===(a*a-b*b)**2n*H**4n);
  ck((U+V)**2n-4n*cross*cross===(a*a-b*b)**2n*H**4n);
  ck(u[0]**2n+w[0]**2n===a*a*H*H);ck(u[1]**2n+w[1]**2n===b*b*H*H);ck(u[0]*u[1]+w[0]*w[1]===0n);
  diameters++;
 }
 for(let a=1n;a<=4n;a++)for(let b=1n;b<=3n;b++)for(let p=-3n;p<=3n;p++)for(let q=-3n;q<=3n;q++){
  if(p===0n&&q===0n)continue;
  const D=b*b*p*p-a*a*q*q;
  if(D===0n)continue;
  const wx=a*a*q,wy=b*b*p,W=b*b*wx*wx-a*a*wy*wy;
  ck(W===-a*a*b*b*D);ck(b*b*p*wx-a*a*q*wy===0n);
  for(let s=-3n;s<=3n;s++){
   const F=s*s*W-a*a*b*b;
   ck((F*D<0n)===(D>0n||s*s*(-D)>1n));
  }
  hyperbola++;
 }
 // Rational points on the two branches, exact horizontal/vertical chord midpoints.
 for(let a=1n;a<=4n;a++)for(let b=1n;b<=3n;b++)for(let k=1n;k<=5n;k++){
  const den=2n*k,x=a*(k*k+1n),y=b*(k*k-1n);
  for(const e of [-1n,1n])for(const f of [-1n,1n])ck(b*b*(e*x)**2n-a*a*(f*y)**2n===a*a*b*b*den*den);
  ck(x>=a*den);ck((x>a*den)===(y!==0n));
 }
 for(let a=1n;a<=4n;a++)for(let y=-4n;y<=4n;y++)for(let z=y+1n;z<=4n;z++){
  const px=y*y,py=4n*a*y,qx=z*z,qy=4n*a*z;
  const vx=qx-px,vy=qy-py,mx=px+qx,my=py+qy;
  ck(vy*my===16n*a*a*vx);ck(32n*a*a*mx>my*my);
  parabola++;
 }
 for(let D=1n;D<=16n;D++)for(let N=-D;N<=D;N++){
  if(4n*N<=-D||2n*N>=D)continue;
  const A=(N+D)**2n,B=-3n*N*D,C=D*D,det=A*C-B*B;
  ck(det===D*D*(D-2n*N)*(D+4n*N));ck(det>0n);ck(N+D>0n&&5n*D-4n*N>0n);
  for(const [u,w,k] of [v(0,1,1),v(0,-1,1),v(-1,0,1),v(4,3,5)]){
   const gap=k*D-u*N;ck(gap>0n);ck(u*u*A+2n*u*w*B+w*w*C===gap*gap);
  }
  newton++;
 }
 return {assertions:n,focus,diameters,hyperbola,parabola,newton};
}
console.log(audit());
