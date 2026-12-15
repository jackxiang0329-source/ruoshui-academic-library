// 第78轮：等面积矩形、外平行体、四边形离散余项及周长估计的整数回归。
function audit(){
 let n=0,rectangles=0,offsets=0,quadrilaterals=0,bounds=0;
 const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++};
 // 等面积矩形的面积亏量，权重 j/N；清除全部分母。
 for(let a=1n;a<=12n;a++)for(let b=1n;b<=12n;b++)for(let N=2n;N<=12n;N++)for(let j=0n;j<=N;j++){
  const k=N-j,W=k*a+j*b,H=k*b+j*a;
  ck(W*H-a*b*N*N===j*k*(a-b)**2n);
  ck(W*H>=a*b*N*N);ck((W*H===a*b*N*N)===(a===b||j===0n||k===0n));rectangles++;
 }
 // 外平行体：按形式变量 P（代表 pi）的各项系数验证。
 for(let A=1n;A<=10n;A++)for(let L=1n;L<=12n;L++)for(let t=0n;t<=8n;t++)for(let s=0n;s<=5n;s++){
  const a0=A+L*t,a1=t*t,l0=L,l1=2n*t;
  ck(l0*l0===L*L);ck(2n*l0*l1-4n*a0===-4n*A);ck(l1*l1-4n*a1===0n);
  ck(a0+l0*s===A+L*(s+t));ck(a1+l1*s+s*s===(s+t)**2n);offsets++;
 }
 // 四边形的离散余项：高斯整数计算，不使用三角近似。
 const P=[];for(let x=-1n;x<=1n;x++)for(let y=-1n;y<=1n;y++)P.push([x,y]);
 const norm=([x,y])=>x*x+y*y;
 const sub=(a,b)=>a.map((x,i)=>x-b[i]);
 const rot=(a,j)=>{let [x,y]=a;for(let k=0;k<(j%4+4)%4;k++)[x,y]=[-y,x];return [x,y]};
 const sum=xs=>xs.reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],[0n,0n]);
 for(const a of P)for(const b of P)for(const c of P)for(const d of P){
  const Z=[a,b,c,d],E=Z.reduce((s,x,j)=>s+norm(sub(Z[(j+1)%4],x)),0n);
  const S2=Z.reduce((s,x,j)=>s+x[0]*Z[(j+1)%4][1]-x[1]*Z[(j+1)%4][0],0n);
  const gap=E-2n*S2,C0=sum(Z),C1=sum(Z.map((x,j)=>rot(x,-j)));
  const R=Z.reduce((s,x,j)=>s+norm(sub(sub(x.map(t=>4n*t),C0),rot(C1,j))),0n);
  ck(gap>=0n);ck(4n*gap===R);quadrilaterals++;
 }
 // 周长下界的代数比较：D²=M²+delta²，用勾股整数构型。
 for(let u=2n;u<=24n;u++)for(let v=1n;v<u;v++){
  const D=u*u+v*v;for(const [M,delta] of [[u*u-v*v,2n*u*v],[2n*u*v,u*u-v*v]]){
   ck(D*D===M*M+delta*delta);ck(2n*D*(D-M)>=delta*delta);ck((D-M)*(D+M)===delta*delta);bounds++;
  }
 }
 return {assertions:n,rectangles,offsets,quadrilaterals,bounds};
}
console.log(audit());
