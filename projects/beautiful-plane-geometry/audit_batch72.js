// 第72轮：齐次整数坐标的射影几何回归（Node.js BigInt，无第三坐标除法）。
function audit(){
  let n=0, cases=0;
  const ck=(b)=>{if(!b)throw Error("断言失败："+(n+1));n++};
  const v=(...a)=>a.map(BigInt);
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
  const nz=a=>a.some(x=>x!==0n);
  const same=(a,b)=>nz(a)&&nz(b)&&!nz(cross(a,b));
  const mat=(M,a)=>M.map(r=>dot(r,a));
  const conic=(u,w)=>[u*u,u*w,w*w];
  const chord=([u,w],[a,b])=>[w*b,-(u*b+w*a),u*a];
  const polarity=a=>[a[2],-2n*a[1],a[0]];
  function* perm(a){if(!a.length){yield [];return} for(let i=0;i<a.length;i++)for(const b of perm(a.filter((_,j)=>i!==j)))yield [a[i],...b]}
  function pascal(params){
    cases++;
    const P=params.map(a=>conic(...a));
    const L=params.map((a,i)=>chord(a,params[(i+1)%6]));
    for(let i=0;i<6;i++){ck(nz(L[i]));ck(dot(L[i],P[i])===0n);ck(dot(L[i],P[(i+1)%6])===0n)}
    const X=[0,1,2].map(i=>cross(L[i],L[i+3]));
    for(const a of X)ck(nz(a));
    ck(nz(cross(X[0],X[1])));ck(dot(cross(X[0],X[1]),X[2])===0n);
    const T=P.map(polarity), V=T.map((a,i)=>cross(a,T[(i+1)%6]));
    const D=[0,1,2].map(i=>cross(V[i],V[i+3]));
    if(params.every((a,i)=>params.every((b,j)=>i===j||a[0]*b[1]!==a[1]*b[0]))){
      for(const a of D)ck(nz(a));
      ck(nz(cross(D[0],D[1])));ck(dot(cross(D[0],D[1]),D[2])===0n);
    }
    return X;
  }
  for(const ps of [ [v(1,0),v(1,1),v(1,2),v(1,3),v(1,4),v(0,1)], [v(1,-3),v(1,-1),v(2,1),v(1,2),v(1,5),v(3,2)] ]) for(const a of perm(ps))pascal(a);
  const t=pascal([0,0,1,2,3,4].map(x=>v(1,x)));
  ck(same(t[0],v(5,6,0)));ck(same(t[1],v(1,2,2)));ck(same(t[2],v(1,-2,-8)));ck(same(cross(t[0],t[1]),v(6,-5,2)));
  const P=[v(5,0,5),v(3,4,5),v(-3,4,5),v(-5,0,5),v(-3,-4,5),v(3,-4,5)];
  const L=P.map((a,i)=>cross(a,P[(i+1)%6]));const X=[0,1,2].map(i=>cross(L[i],L[i+3]));
  for(const a of X)ck(nz(a)&&a[2]===0n);
  ck(same(cross(X[0],X[1]),v(0,0,1)));
  const T=P.map(a=>[a[0],a[1],-a[2]]);const V=T.map((a,i)=>cross(a,T[(i+1)%6]));const D=[0,1,2].map(i=>cross(V[i],V[i+3]));
  for(const a of D)ck(nz(a)&&dot(a,v(0,0,1))===0n);
  ck(same(cross(D[0],D[1]),v(0,0,1)));
  const A=[v(0,0,1),v(3,0,1),v(1,2,1)],B=A.map(a=>[a[0]+2n,a[1]+1n,1n]);
  for(let i=0;i<3;i++)ck(dot(cross(A[i],B[i]),v(2,1,0))===0n);
  const W=A.map((a,i)=>cross(cross(a,A[(i+1)%3]),cross(B[i],B[(i+1)%3])));
  for(const a of W)ck(nz(a)&&a[2]===0n);
  ck(same(cross(W[0],W[1]),v(0,0,1)));
  return {assertions:n,pascalCases:cases};
}
console.log(audit());
