// 第86轮：共线共圆与边界条件精确回归。
function audit(){
 let n=0,droz=0,johnson=0,monge=0,newton=0;
 const ck=x=>{if(!x)throw Error("断言失败 "+(n+1));n++};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,k)=>a.map(x=>x*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],norm=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0];
 // 三角形顶点取 A=(0,0), B=(b,0), C=(c,h)，以 h 为齐次分母。
 for(let b=1n;b<=8n;b++)for(let c=-4n;c<=8n;c++)for(let h=1n;h<=6n;h++){
  const H=[c*h,c*(b-c)],P=[[0n,0n],[b*h,0n],[c*h,h*h]].map(x=>sub(x,H));
  const k=dot(P[0],P[1]);ck(k===dot(P[1],P[2])&&k===dot(P[2],P[0]));
  for(let a=1n;a<=4n;a++)for(let z=-4n;z<=4n;z++){
   const V=P.map(x=>[dot(x,[a,z]),dot(x,[-z,a])]);if(!k||V.some(x=>!x[0]||!x[1]))continue;
   // 中点齐次坐标，与共同非零尺度 k/2 无关。
   const M=V.map(([x,y])=>[y,x,x*y]);const det=(A,B,C)=>A[0]*(B[1]*C[2]-B[2]*C[1])-A[1]*(B[0]*C[2]-B[2]*C[0])+A[2]*(B[0]*C[1]-B[1]*C[0]);
   ck(det(...M)===0n);for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)ck(M[i].slice(0,2).some((x,t)=>x*M[j][2]!==M[j][t]*M[i][2]));droz++;
  }
 }
 const pts=[];for(let t=-3n;t<=3n;t++){const d=1n+t*t;pts.push([100n*(1n-t*t)/d,200n*t/d])}pts.push([-100n,0n]);
 for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)for(let k=j+1;k<pts.length;k++){
  const [u,v,w]=[pts[i],pts[j],pts[k]],X=add(u,v),Y=add(v,w),Z=add(w,u),Q=add(add(u,v),w);
  if([X,Y,Z].some(x=>norm(x)===0n))continue;
  for(const [x,a,b] of [[X,u,v],[Y,v,w],[Z,w,u]]){ck(norm(sub(x,a))===10000n);ck(norm(sub(x,b))===10000n);ck(norm(sub(x,Q))===10000n)}
  ck(norm(sub(add(add(X,Y),Z),mul(Q,2n)))===0n);
  ck(dot(sub(X,[0n,0n]),sub(Y,Z))===0n);
  ck(dot(sub(Y,[0n,0n]),sub(X,Z))===0n);
  johnson++;
 }
 for(let a=-6n;a<=6n;a++)for(let b=-6n;b<=6n;b++)for(let c=-6n;c<=6n;c++){if(!a||!b||!c)continue;
  const A=[-b,a,0n],B=[0n,-c,b],C=[c,0n,-a],f=x=>a*x[0]+b*x[1]+c*x[2];
  ck([A,B,C].every(x=>f(x)===0n));ck((a===b&&b===c)===[A,B,C].every(x=>x.reduce((s,t)=>s+t,0n)===0n));monge++;
 }
 for(let u=-10n;u<=10n;u++)for(let v=-10n;v<=10n;v++){
  if(!u||!v||u===1n||v===1n||u===v)continue;
  const d=v-u,P=u*(v-1n),Q=v*(1n-u);
  ck(P+Q===d);ck(v*P+u*Q===u*v*d);
  ck((P-d)*(1n-v)-(Q-v*d)*(u-1n)===0n);
  ck(P!==d||Q!==v*d);ck(P!==u*d||Q!==d);newton++;
 }
 return {assertions:n,droz,johnson,monge,newton};
}
console.log(audit());
