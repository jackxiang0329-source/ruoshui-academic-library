function audit(){
 const J=a=>[-a[1],a[0]], add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]), mul=(a,k)=>a.map(v=>v*k), dot=(a,b)=>a[0]*b[0]+a[1]*b[1], cross=(a,b)=>a[0]*b[1]-a[1]*b[0];
 const center=(a,b)=>mul(sub(add(a,b),J(sub(b,a))),.5);
 let count=0,max=0;
 const check=(a,b,scale=1)=>{const r=Math.abs(a-b)/Math.max(1,scale);if(r>1e-10)throw Error("residual "+r);max=Math.max(max,r);count++;};
 function test(A,B,C){
  const X=center(B,C),Y=center(C,A),Z=center(A,B);
  const u=sub(B,A),v=sub(C,A),a=sub(C,B),d=cross(u,v);
  for(const [P,Q,U,V] of [[A,X,Z,Y],[B,Y,X,Z],[C,Z,Y,X]]){
   const e=sub(Q,P),f=sub(V,U),g=J(e),scale=Math.max(dot(e,e),dot(f,f));
   check(f[0],g[0],Math.sqrt(scale));check(f[1],g[1],Math.sqrt(scale));check(dot(e,f),0,scale);check(dot(e,e),dot(f,f),scale);
  }
  const area=cross(sub(X,Z),sub(Y,Z)),expected=d+(dot(a,a)+dot(u,u)+dot(v,v))/4;
  check(area,expected,expected);if(!(area>0))throw Error("orientation");
  const e=sub(X,A),f=sub(Y,B),t=cross(sub(B,A),f)/cross(e,f),H=add(A,mul(e,t));
  check(cross(sub(H,C),sub(Z,C)),0,expected);
  return H;
 }
 for(let k=1;k<=200;k++){const A=[k%7-3,k%11-5],B=add(A,[.2+k%13,.1*(k%9)]),C=add(A,[-3+k%8,2+k%17]);test(A,B,C);}
 const H=test([0,0],[4,0],[1,3]);check(H[0],32/23);check(H[1],24/23);
 return {count,max};
}
console.log(audit());
