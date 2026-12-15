// 第76轮：共焦坐标、距离互换、台球多次碰撞及四周期的精确整数回归。
function audit(){
 let n=0;const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const reduce=a=>{const g=a.reduce(gcd,0n);if(!g)throw Error("零向量");return a.map(x=>x/g)};
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),norm=a=>dot(a,a);
 const same=(a,b)=>a.every((x,i)=>x*b[b.length-1]===b[i]*a[a.length-1]);
 let steps=0,orbits=0,focal=0,ivory=0,four=0,range=0;
 function walk(a,b,P,w,k,close=false){
  const A=a*a,B=b*b;P=reduce(P);w=reduce(w);
  const initial=P.slice(),w0=w.slice();
  const q=(P,w)=>B*P[0]*w[0]+A*P[1]*w[1];
  const invariant=(P,w)=>[q(P,w)**2n,P[2]**2n*norm(w)];
  const [num,den]=invariant(P,w);ck(num>0n);
  for(let i=0;i<k;i++){
   const [x,y,z]=P;ck(B*x*x+A*y*y===A*B*z*z);
   const d=q(P,w),e=B*w[0]*w[0]+A*w[1]*w[1];ck(d<0n&&e>0n);
   const Y=reduce([e*x-2n*d*w[0],e*y-2n*d*w[1],e*z]);
   ck(!same(P,Y));ck(B*Y[0]**2n+A*Y[1]**2n===A*B*Y[2]**2n);
   ck(q(Y,w)*z===-d*Y[2]);
   const N=[B*Y[0],A*Y[1]],N2=norm(N),s=dot(w,N);
   const W=w.map((x,j)=>N2*x-2n*s*N[j]);
   ck(norm(W)===N2*N2*norm(w));ck(dot(W,N)===-N2*s);
   const [nn,dd]=invariant(Y,W);ck(nn*den===num*dd);
   // caustic value via line normal, with all denominators cleared
   const v=[-w[1],w[0]],h=v[0]*x+v[1]*y;
   ck(A*B*((A*v[0]**2n+B*v[1]**2n)*z*z-h*h)===d*d);
   P=Y;w=reduce(W);steps++;
   if(close&&i<k-1)ck(!same(P,initial));
  }
  if(close){ck(same(P,initial));ck(w[0]*w0[1]===w[1]*w0[0]&&dot(w,w0)>0n);four++}
  orbits++;
 }
 for(const [a,b] of [[4n,3n],[12n,5n],[3n,3n]]){
  const A=a*a,B=b*b;
  for(let t=-2n;t<=2n;t++){
   const P=[a*(1n-t*t),2n*b*t,1n+t*t];
   for(const w of [[1n,2n],[-2n,1n],[0n,1n]]){
    const d=B*P[0]*w[0]+A*P[1]*w[1];if(d===0n)continue;
    walk(a,b,P,d<0n?w:w.map(x=>-x),5);
   }
  }
  walk(a,b,[a,0n,1n],[-a,b],4,true);
 }
 for(const [a,b,c] of [[4n,3n,5n],[12n,5n,13n],[3n,4n,5n]])walk(a,b,[a*a,b*b,c],[-1n,0n],4,true);
 // focal sum and difference from confocal squared parameters, no radical evaluation
 for(let A=3n;A<=10n;A++)for(let B=1n;B<A;B++)for(let l=-2n;l<B;l++)for(let m=B+1n;m<A;m++){
  const C=A-B,E=A-l,H=A-m,X=E*H,Y=(B-l)*(m-B);
  ck(X+Y===C*(A+B-l-m));
  ck(X+C*C+Y===C*(E+H));
  ck(E>H&&H>0n);focal++;
 }
 // converse of distance exchange for diagonal axes: test norm-shift identity on rational ellipse points
 for(let a=1n;a<=5n;a++)for(let b=1n;b<=5n;b++)for(let c=1n;c<=5n;c++)for(let d=1n;d<=5n;d++){
  const dx=c*c-a*a,dy=d*d-b*b;
  for(let t=-2n;t<=2n;t++){
   const L=1n+t*t,U=1n-t*t,V=2n*t;
   const diff=dx*U*U+dy*V*V;
   ck(diff-dx*L*L===(dy-dx)*V*V);
   if(dx===dy)ck(diff===dx*L*L);
  }
  ivory++;
 }
 // trace-one support: paired orthogonal normals, complementary squared support values
 for(let a=1n;a<=7n;a++)for(let b=1n;b<=7n;b++)for(let u=-3n;u<=3n;u++)for(let v=-3n;v<=3n;v++){
  if(!u&&!v)continue;
  const A=a*a,B=b*b,D=(A+B)*(u*u+v*v),h=A*u*u+B*v*v,k=A*v*v+B*u*u;
  ck(h>0n&&k>0n&&h<D&&k<D);ck(h+k===D);four++;
 }
 // possible caustic values at collision point: exact upper bound and direction realization
 for(let a=2n;a<=6n;a++)for(let b=1n;b<a;b++)for(let t=-3n;t<=3n;t++){
  const A=a*a,B=b*b,L=1n+t*t,C=1n-t*t,S=2n*t;
  const N=[b*C,a*S],M=norm(N);
  ck(M===B*C*C+A*S*S);ck(M>=B*L*L&&M<=A*L*L);
  ck(M-B*L*L===(A-B)*S*S);range++;
 }
 return {assertions:n,orbits,steps,focal,ivory,four,range};
}
console.log(audit());
