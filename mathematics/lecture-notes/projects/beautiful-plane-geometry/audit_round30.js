function audit(){
 let count=0,max=0;
 const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,k)=>a.map(v=>v*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],len=a=>Math.hypot(...a);
 const check=(a,b,scale=1)=>{const r=Math.abs(a-b)/Math.max(1,scale,Math.abs(a),Math.abs(b));if(r>1e-9)throw Error("residual "+r);max=Math.max(max,r);count++;};
 function test(a,b,c){
  const A=[0,0],B=[a+b,0],x=((a+c)**2+(a+b)**2-(b+c)**2)/(2*(a+b)),y=2*Math.sqrt((a+b+c)*a*b*c)/(a+b),C=[x,y];
  const I=mul(add(mul(B,c+a),mul(C,a+b)),1/(2*(a+b+c)));
  const U=add(A,mul(sub(B,A),a/(a+b))),V=add(B,mul(sub(C,B),b/(b+c))),W=add(C,mul(sub(A,C),c/(c+a)));
  const rho2=a*b*c/(a+b+c);
  for(const [P,Q,R,r] of [[U,A,B,a],[V,B,C,b],[W,C,A,c]]){
   check(dot(sub(I,P),sub(Q,P)),0,r*r+rho2);check(dot(sub(I,P),sub(R,P)),0,r*r+rho2);
   check(dot(sub(I,P),sub(I,P)),rho2);check(dot(sub(I,Q),sub(I,Q)),r*r+rho2);
  }
  check(len(sub(C,B)),b+c);check(len(sub(C,A)),a+c);
  return {A,B,C,I,U,V,W};
 }
 for(let k=1;k<=320;k++)test(.2+(k%23)*.41,.3+(k%17)*.72,.4+(k%31)*.29);
 const actual=test(1,2,3),expected={A:[0,0],B:[3,0],C:[0,4],I:[1,1],U:[1,0],V:[1.8,1.6],W:[0,1]};
 for(const key in expected)actual[key].forEach((v,i)=>check(v,expected[key][i]));
 for(let k=1;k<=150;k++){
  const a=.5+k%19,b=.6+k%13,R=a+b,ba=1/a,bb=1/b,bc=-1/R,br=ba+bb+bc,r=1/br;
  check(ba*bb+bb*bc+bc*ba,0,ba*bb);
  check((ba+bb+bc+br)**2,2*(ba*ba+bb*bb+bc*bc+br*br));
  check(a*b*r/(a+b+r),(a*b/R)**2);
 }
 return {count,max};
}
console.log(audit());
