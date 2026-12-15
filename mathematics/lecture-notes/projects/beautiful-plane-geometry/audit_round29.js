function audit(){
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,k)=>a.map(x=>k*x),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],len=a=>Math.hypot(...a),dist=(a,b)=>len(sub(a,b));
 const point=t=>[3*Math.cos(t),3*Math.sin(t)];
 const ic=(a,b,c)=>{const w=[dist(b,c),dist(c,a),dist(a,b)];return mul(add(add(mul(a,w[0]),mul(b,w[1])),mul(c,w[2])),1/(w[0]+w[1]+w[2]));};
 const r=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/(dist(a,b)+dist(b,c)+dist(c,a));
 let count=0,max=0;
 const check=(a,b,tol=1e-10)=>{let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(e>tol)throw Error("residual "+e);max=Math.max(max,e);count++;};
 const on=(a,b,c)=>check(cross(sub(a,b),sub(c,b)),0);
 function test(t){
  const [A,B,C,D]=t.map(point),[a,b,c,d]=t;
  const [M,N,K,L]=[(a+b)/2,(b+c)/2,(c+d)/2,(d+a+2*Math.PI)/2].map(point);
  const P=ic(A,B,C),Q=ic(A,B,D),R=ic(A,C,D),S=ic(B,C,D);
  for(const [U,V,E,F] of [[P,Q,M,K],[R,S,K,M],[Q,R,L,N],[S,P,N,L]]){
   if(dist(U,V)<1e-10)throw Error("degenerate side");
   check(dist(U,E),dist(V,E));check(dot(sub(V,U),sub(F,E)),0);on(mul(add(U,V),.5),E,F);
  }
  check(dot(sub(Q,P),sub(R,Q)),0);check(dot(sub(K,M),sub(L,N)),0);
  check(dist(P,Q),dist(R,S));check(dist(Q,R),dist(S,P));
  const expected=3*(Math.cos((b-a)/2)+Math.cos((c-b)/2)+Math.cos((d-c)/2)+Math.cos((a+2*Math.PI-d)/2)-2);
  check(r(A,B,C)+r(A,C,D),expected);check(r(A,B,D)+r(B,C,D),expected);
  return [P,Q,R,S];
 }
 for(let k=1;k<=240;k++){const gaps=[1+k%17,1+(k*7)%23,1+(k*11)%29,1+(k*13)%31],sum=gaps.reduce((a,b)=>a+b);let t=[k*.027];for(let i=0;i<3;i++)t.push(t[i]+2*Math.PI*gaps[i]/sum);test(t);}
 const actual=test([15,105,205,310].map(a=>a*Math.PI/180));
 const figure=[[-.192862931,1.046853134],[1.700118353,.310712973],[1.185771580,-1.011927558],[-.707209703,-.275787396]];
 actual.forEach((a,i)=>a.forEach((v,j)=>check(v,figure[i][j],1e-9)));
 return {count,max};
}
console.log(audit());
