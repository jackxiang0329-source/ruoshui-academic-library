// 第77轮：平行四边形三角形等号、最小覆盖圆证书、施泰纳椭圆稳定性精确回归。
function audit(){
 let n=0,triangles=0,equality=0,cover=0,inner=0,outer=0;
 const ck=x=>{if(!x)throw Error("断言失败 "+(n+1));n++};
 const abs=x=>x<0n?-x:x, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n), norm=a=>dot(a,a);
 for(const D of [2n,4n,6n,8n]){
  const pts=[];for(let x=0n;x<=D;x++)for(let y=0n;y<=D;y++)pts.push([x,y]);
  for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)for(let k=j+1;k<pts.length;k++){
   const P=[pts[i],pts[j],pts[k]], [a,b,c]=P;
   const area=abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]));
   ck(area<=D*D);
   let edge=false;
   for(let u=0;u<3;u++)for(let v=u+1;v<3;v++){
    const w=3-u-v;
    for(const axis of [0,1])for(const h of [0n,D]){
     if(P[u][axis]===h&&P[v][axis]===h&&abs(P[u][1-axis]-P[v][1-axis])===D&&P[w][axis]===D-h)edge=true;
    }
   }
   ck((area===D*D)===edge);triangles++;if(edge)equality++;
  }
 }
 // Weighted contact sets on the radius-5 circle; weights sum to 16.
 for(const [P,w] of [[[[5n,0n],[-5n,0n]],[8n,8n]],[[[5n,0n],[-3n,4n],[-3n,-4n]],[6n,5n,5n]]]){
  ck(w.reduce((a,b)=>a+b,0n)===16n);for(let j=0;j<2;j++)ck(P.reduce((s,x,i)=>s+w[i]*x[j],0n)===0n);
  for(let x=-12n;x<=12n;x++)for(let y=-12n;y<=12n;y++){
   const c=[x,y],d=P.map(a=>norm(a.map((z,i)=>z-c[i])));
   const sum=d.reduce((s,z,i)=>s+w[i]*z,0n);
   ck(sum===16n*(25n+norm(c)));ck(d.reduce((a,b)=>a>b?a:b)>=25n+norm(c));cover++;
  }
 }
 // Inner ellipse normalized semiaxes: lambda=L/D, mu=M/D, sum<=2.
 for(let D=1n;D<=20n;D++)for(let L=1n;L<=D;L++)for(let M=L;M<=2n*D-L;M++){
  const delta=D*D-L*M;
  ck(delta>=0n);ck((D-L)**2n<=delta);ck((M-D)**2n<=delta);
  ck(4n*L*M<=(4n*D*D-(M-L)**2n));inner++;
 }
 // Outer ellipse normalized inverse semiaxes U/D,V/D; q in scaled coordinates.
 for(let D=1n;D<=12n;D++)for(let U=1n;U<=2n*D;U++)for(let V=1n;V<=2n*D;V++)for(let x=-D;x<=D;x++){
  if(U*U+V*V+2n*x*x>2n*D*D)continue;
  ck(U*V<=D*D);ck(x*x<=D*D-U*V);ck((U-V)**2n+2n*x*x<=2n*(D*D-U*V));outer++;
 }
 return {assertions:n,triangles,equality,cover,inner,outer};
}
console.log(audit());
