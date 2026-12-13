function audit(){
 const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d],scale=([a,b],n)=>[a*n,b*n],dot=([a,b],[c,d])=>a*c+b*d,cross=([a,b],[c,d])=>a*d-b*c,norm=a=>dot(a,a);
 let checks=0,triangles=0,scalene=0,parameters=0,vertexCases=0,infiniteCases=0;
 const ok=(x)=>{if(!x)throw Error("assertion "+checks);checks++;};
 // All integers below are BigInt: squared norms use exact arithmetic.
 for(let bx=-3;bx<=3;bx++)for(let by=-3;by<=3;by++)for(let cx=-3;cx<=3;cx++)for(let cy=-3;cy<=3;cy++){
  const B=[BigInt(bx),BigInt(by)],C=[BigInt(cx),BigInt(cy)],A=[0n,0n],d=cross(B,C);if(d<=0n)continue;
  const x=norm(sub(B,C)),y=norm(C),z=norm(B),S=x+y+z,T=x*y+y*z+z*x,xyz=x*y*z;
  triangles++;
  // Multiply all position vectors by 2d, so circumcenter is integral.
  const den=2n*d,O=[z*C[1]-y*B[1],y*B[0]-z*C[0]];
  const V=[A,B,C].map(a=>sub(scale(a,den),O)),R2=norm(V[0]);
  ok(norm(V[1])===R2&&norm(V[2])===R2);
  const weighted=(w)=>V.reduce((a,v,i)=>add(a,scale(v,w[i])),[0n,0n]);
  const K=weighted([x,y,z]),P=weighted([x*z,x*y,y*z]),Q=weighted([x*y,y*z,z*x]);
  const k2=norm(K),p2=norm(P);
  ok(k2===R2*S*S-3n*xyz*den*den);
  ok(p2===R2*T*T-xyz*T*den*den);
  ok(norm(Q)===p2);
  ok(dot(P,K)*T===p2*S&&dot(Q,K)*T===p2*S);
  ok(k2*T*T-p2*S*S===xyz*T*den*den*(S*S-3n*T));
  ok(cross(add(P,Q),K)===0n);
  ok(norm(sub(P,Q))*k2*T*T===4n*p2*(k2*T*T-p2*S*S));
  ok(k2===R2*(S*S-12n*d*d));
  ok(4n*T-S*S===4n*d*d);
  if(new Set([x,y,z]).size!==3||[x,y,z].some(a=>S===2n*a))continue;
  scalene++;
  const L=[S-2n*x,S-2n*y,S-2n*z];
  ok(L[0]+L[1]+L[2]===S);
  ok(L[0]*L[1]+L[1]*L[2]+L[2]*L[0]===4n*d*d);
  // q=t/(2 Delta), encoded by numerator m, denominator n.
  function verify(m,n){
   parameters++;
   const l=L.map(a=>n+m*a),h=[l[1]*l[2],l[2]*l[0],l[0]*l[1]];
   ok(h.some(a=>a!==0n));
   for(let j=0;j<3;j++){let k=(j+1)%3,r=(j+2)%3;ok(l[k]*h[k]===l[r]*h[r]);ok(l[k]!==0n||l[r]!==0n);}
   const sum=h.reduce((a,b)=>a+b,0n);
   ok(sum===3n*n*n+2n*m*n*S+4n*d*d*m*m);
   const zeros=l.filter(a=>a===0n).length;
   if(zeros){vertexCases++;ok(zeros===1&&h.filter(a=>a!==0n).length===1);}
   if(sum===0n){infiniteCases++;ok(!zeros);}
  }
  for(let m=-5;m<=5;m++)for(let n=1;n<=4;n++)verify(BigInt(m),BigInt(n));
  L.forEach(a=>verify(-1n,a));
  verify(1n,0n);
 }
 return {checks,triangles,scalene,parameters,vertexCases,infiniteCases};
}
console.log(JSON.stringify(audit()));
