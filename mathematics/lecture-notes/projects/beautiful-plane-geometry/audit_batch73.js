// 第73轮：五点与五切线、对合、帕斯卡逆构造、线束生成的整数齐次回归。
function audit(){
 let n=0;const ck=x=>{if(!x)throw Error("断言 "+(n+1));n++};
 const v=(...a)=>a.map(BigInt),dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0n),nz=a=>a.some(x=>x!==0n);
 const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const same=(a,b)=>nz(a)&&nz(b)&&!nz(cross(a,b));
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,k)=>j!==k))),0n);
 const mat=(M,x)=>M.map(r=>dot(r,x));
 const cofactor=(A,i,j)=>( (i+j)%2?-1n:1n)*det(A.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j)));
 const adj=A=>A.map((r,i)=>r.map((_,j)=>cofactor(A,j,i)));
 function* combos(a,k,i=0,s=[]){if(k===0){yield s;return}for(let j=i;j<=a.length-k;j++)yield* combos(a,k-1,j+1,[...s,a[j]])}
 const mon=([x,y,z])=>[x*x,y*y,z*z,x*y,x*z,y*z];
 const recover=P=>{const M=P.map(mon);return Array.from({length:6},(_,j)=>(j%2?-1n:1n)*det(M.map(r=>r.filter((_,k)=>k!==j))))};
 const form=([a,b,c,d,e,f])=>[[2n*a,d,e],[d,2n*b,f],[e,f,2n*c]];
 const Q=[[0n,0n,1n],[0n,-2n,0n],[1n,0n,0n]];
 const ps=[v(1,-3),v(1,-2),v(1,-1),v(1,0),v(1,1),v(1,2),v(1,3),v(0,1)].map(([u,w])=>[u*u,u*w,w*w]);
 let five=0,six=0,pencils=0,sections=0;
 for(const P of combos(ps,5)){
  five++;
  for(const T of combos(P,3))ck(det(T)!==0n);
  const r=recover(P),M=form(r);ck(nz(r));ck(det(M)!==0n);ck(r[0]===0n&&r[2]===0n&&r[3]===0n&&r[5]===0n&&r[1]===-r[4]);
  const L=P.map(x=>mat(Q,x));const dual=form(recover(L));ck(det(dual)!==0n);
  for(let i=0;i<5;i++){ck(dot(mon(P[i]),r)===0n);ck(dot(L[i],mat(dual,L[i]))===0n);ck(same(mat(dual,L[i]),P[i]));ck(same(mat(adj(dual),P[i]),L[i]));}
 }
 for(const P of combos(ps,6)){
  for(let shift=0;shift<6;shift++){
   six++;const [A,B,C,D,E,F]=P.map((_,i)=>P[(i+shift)%6]);
   const g=cross(E,F),X=cross(cross(A,B),cross(D,E)),Y=cross(cross(B,C),g),Z=cross(cross(X,Y),cross(C,D));
   ck(nz(X)&&nz(Y)&&nz(Z));ck(same(cross(cross(A,Z),g),F));
   const [a,b,c,d,e,f]=[A,B,C,D,E,F].map(x=>mat(Q,x));
   const G=cross(e,f),U=cross(cross(a,b),cross(d,e)),V=cross(cross(b,c),G),W=cross(cross(U,V),cross(c,d));
   ck(nz(U)&&nz(V)&&nz(W));ck(same(cross(cross(a,W),G),f));
  }
 }
 for(let m=-3n;m<=3n;m++)for(let k=-4n;k<=4n;k++){
  if([m+k,m-k].some(x=>x===1n||x===-1n))continue;
  sections++;
  const A=2n*m*k,B=m*m+k*k-1n,C=A,D=B*B-A*C;
  ck(D!==0n);ck(D===((m+k)**2n-1n)*((m-k)**2n-1n));
  const J=x=>[-B*x[0]-C*x[1],A*x[0]+B*x[1]];
  const F=([s,t])=>s*s-t*t,H=([s,t])=>(m*s+k*t)**2n-t*t;
  for(const s of [v(-2,1),v(-1,1),v(0,1),v(1,1),v(2,1),v(1,0)]){
   const t=J(s),u=J(t);ck(nz(t));ck(u.every((x,i)=>x===D*s[i]));ck(F(s)*H(t)===F(t)*H(s));ck(A*s[0]*t[0]+B*(s[0]*t[1]+s[1]*t[0])+C*s[1]*t[1]===0n);
  }
 }
 for(let a=-2n;a<=2n;a++)for(let b=-2n;b<=2n;b++)for(let c=-2n;c<=2n;c++)for(let d=-2n;d<=2n;d++){
  if(a*d-b*c===0n)continue;pencils++;
  const M=[[0n,c,d],[c,0n,-a],[d,-a,-2n*b]];
  ck(det(M)===-2n*c*(a*d-b*c));
  for(const [u,w] of [v(1,0),v(0,1),v(1,1),v(2,1),v(-1,2)]){
   const U=a*u+b*w,W=c*u+d*w,X=[w*U,u*W,w*W];
   if(c===0n&&w===0n){ck(!nz(X));continue}
   ck(nz(X));ck(dot(X,mat(M,X))===0n);
   ck(dot(v(0,-w,u),X)===0n&&dot([-W,0n,U],X)===0n);
   if(c===0n)ck(d*X[0]-a*X[1]-b*X[2]===0n);
   if(w!==0n&&W!==0n)ck(X[2]!==0n);
  }
 }
 return {assertions:n,five,six,sections,pencils};
}
console.log(audit());
