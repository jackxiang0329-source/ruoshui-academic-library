function audit(){
 const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d],scale=([a,b],k)=>[a*k,b*k],dot=([a,b],[c,d])=>a*c+b*d,norm=a=>dot(a,a),cross=([a,b],[c,d])=>a*d-b*c;
 let checks=0,nonacute=0,segments=0,finsler=0,fermat=0,boundary=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++};
 for(let bx=-4n;bx<=4n;bx++)for(let by=-4n;by<=4n;by++)for(let cx=-4n;cx<=4n;cx++)for(let cy=-4n;cy<=4n;cy++){
  const B=[bx,by],C=[cx,cy],d=cross(B,C);if(d<=0n||dot(B,C)>0n)continue;nonacute++;
  const e=sub(C,B),a2=norm(e),D=sub(scale(B,a2),scale(e,dot(B,e)));
  ok(dot(D,e)===0n);
  ok(dot(B,e)<0n&&dot(C,e)>0n);
  for(let i=0n;i<=5n;i++)for(let j=0n;j<=5n;j++){
   segments++;const Y=scale(C,i),Z=scale(B,j);
   ok(norm(sub(Y,Z))>=norm(add(Y,Z)));
   ok(norm(sub(Y,Z))-norm(add(Y,Z))===-4n*dot(Y,Z));
  }
 }
 for(let x=1n;x<=30n;x++)for(let y=1n;y<=30n;y++)for(let z=1n;z<=30n;z++){
  finsler++;const a=y+z,b=z+x,c=x+y,S=a*a+b*b+c*c,D=(a-b)**2n+(b-c)**2n+(c-a)**2n,q=x*y+y*z+z*x,H=(x+y+z)*x*y*z;
  ok(S-D===4n*q);
  ok(q*q-3n*H>=0n);
  ok((q*q===3n*H)===(x===y&&y===z));
  ok(2n*(q*q-3n*H)===(x*y-y*z)**2n+(y*z-z*x)**2n+(z*x-x*y)**2n);
 }
 // The Fermat point is at the origin and the three rays are 120 degrees apart.
 // Norm in Z[w], w^2+w+1=0; the oriented area is sqrt(3)/4 times the pair sum.
 for(let r=1n;r<=40n;r++)for(let s=1n;s<=40n;s++)for(let t=1n;t<=40n;t++){
  fermat++;const a2=s*s+t*t+s*t,b2=t*t+r*r+t*r,c2=r*r+s*s+r*s,pair=r*s+s*t+t*r;
  ok(a2+b2+c2+3n*pair===2n*(r+s+t)**2n);
  // The same identity at a 120 degree vertex (r=0).
  if(r===1n){boundary++;ok(s*s+t*t+s*t+t*t+s*s+3n*s*t===2n*(s+t)**2n);}
 }
 return {checks,nonacute,segments,finsler,fermat,boundary};
}
console.log(JSON.stringify(audit()));
