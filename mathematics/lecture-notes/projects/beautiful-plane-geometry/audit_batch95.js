function audit(){
 let checks=0,triangles=0,exradiusTriples=0,scalene=0,isosceles=0,equilateral=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++};
 for(let x=1n;x<=32n;x++)for(let y=1n;y<=32n;y++)for(let z=1n;z<=32n;z++){
  triangles++;const s=x+y+z,P=x*y*z,Q=(x+y)*(y+z)*(z+x),a=y+z,b=z+x,c=x+y;
  const disc=(x-y)**2n*(y-z)**2n*(z-x)**2n,B=Q-8n*P,N=16n*P*s**3n-2n*Q*Q-40n*Q*P+16n*P*P;
  ok(B>=0n);ok((B===0n)===(x===y&&y===z));
  ok(64n*P*s**3n*disc===4n*Q*B**3n-N*N);
  ok((disc===0n)===(x===y||y===z||z===x));
  if(x===y&&y===z)equilateral++;else if(!disc)isosceles++;else scalene++;
  ok(B===z*(x-y)**2n+x*(y-z)**2n+y*(z-x)**2n);
  ok(s**3n>=27n*P);ok((s**3n===27n*P)===(x===y&&y===z));
  const det=([a,b,c],[d,e,f],[g,h,i])=>a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);
  ok(det([0n,z,y],[z,0n,x],[y,x,0n])===2n*P);
  ok(det([0n,y,z],[x,0n,z],[x,y,0n])===2n*P);
  ok(a+b+c===2n*s);
 }
 for(let A=1n;A<=25n;A++)for(let B=1n;B<=25n;B++)for(let C=1n;C<=25n;C++){
  exradiusTriples++;const S=A*B+B*C+C*A,P=A*B*C;
  const x=B*C,y=C*A,z=A*B;
  ok(x+y+z===S);ok(x*y*z===P*P);
  ok((x+y)*(y+z)*(z+x)===P*(S*(A+B+C)-P));
  ok(S*(A+B+C)-P>=8n*P);
  ok((S*(A+B+C)===9n*P)===(A===B&&B===C));
 }
 return {checks,triangles,scalene,isosceles,equilateral,exradiusTriples};
}
console.log(JSON.stringify(audit()));
