// 第83轮：含孔皮克公式与格胞腔精确回归
function audit(){
 let n=0,regions=0,bases=0,hexagons=0,rectangles=0,comparisons=0;
 const ck=(x)=>{if(!x)throw Error("断言失败 "+(n+1));n++};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0];
 const points=[];for(let x=-3n;x<=3n;x++)for(let y=-3n;y<=3n;y++)if(x||y)points.push([x,y]);
 for(const u of points)for(const v of points){
  const det=cross(u,v),U=dot(u,u),V=dot(v,v),D=dot(u,v);if(det<=0n||U>V||D<0n||2n*D>U)continue;
  const W=U+V-2n*D,R=[[1n,0n],[0n,1n],[-1n,1n],[-1n,0n],[0n,-1n],[1n,-1n]];
  ck(U*V-D*D===det*det);
  const raw=[[U,V],[-U+2n*D,V],[-U,V-2n*D],[-U,-V],[U-2n*D,-V],[U,-V+2n*D]];
  const P=raw.filter((a,i)=>raw.findIndex(b=>a[0]===b[0]&&a[1]===b[1])===i);
  ck(P.length===(D===0n?4:6));ck(P.reduce((s,a,i)=>s+cross(a,P[(i+1)%P.length]),0n)===8n*det*det);
  for(const [a,b] of P){
   ck(a<=U&&a>=-U&&b<=V&&b>=-V&&b-a<=W&&a-b<=W);
   for(let m=-5n;m<=5n;m++)for(let k=-5n;k<=5n;k++)if(m||k){ck(m*a+k*b<=m*m*U+k*k*V+2n*m*k*D);comparisons++}
  }
  for(const [m,k] of R){
   const a=m*U+k*D,b=m*D+k*V;
   const vals=R.map(([i,j])=>i*i*U+j*j*V+2n*i*j*D-i*a-j*b);
   ck(vals.every(x=>x>=0n));
   if(D>0n)ck(vals.filter(x=>x===0n).length===1);
  }
  bases++;if(D===0n)rectangles++;else hexagons++;
 }
 function region(W,H,holes){
  const S=W*H-holes.reduce((s,[x,y,a,b])=>s+a*b,0),B=2*(W+H)+holes.reduce((s,[x,y,a,b])=>s+2*(a+b),0),h=holes.length;
  for(let k=1;k<=3;k++){
   let i=0,b=0;
   for(let x=0;x<=k*W;x++)for(let y=0;y<=k*H;y++){
    let state=x===0||y===0||x===k*W||y===k*H?1:2;
    for(const [X,Y,A,C] of holes){const l=k*X,r=k*(X+A),d=k*Y,t=k*(Y+C);if(l<x&&x<r&&d<y&&y<t){state=0;break}if(l<=x&&x<=r&&d<=y&&y<=t)state=1}
    if(state===1)b++;if(state===2)i++;
   }
   ck(b===k*B);ck(2*k*k*S===2*i+b-2+2*h);ck(2*(i+b)===2*S*k*k+B*k+2-2*h);regions++;
  }
 }
 for(let W=3;W<=9;W++)for(let H=3;H<=9;H++){region(W,H,[]);for(let a=1;a<=W-2;a++)for(let b=1;b<=H-2;b++)region(W,H,[[1,1,a,b]])}
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(let c=1;c<=4;c++)for(let d=1;d<=4;d++)region(a+c+3,Math.max(b,d)+2,[[1,1,a,b],[a+2,1,c,d]]);
 return {assertions:n,regions,bases,hexagons,rectangles,comparisons};
}
console.log(audit());
