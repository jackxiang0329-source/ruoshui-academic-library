function audit(){
 const dot=([a,b],[c,d])=>a*c+b*d,sub=([a,b],[c,d])=>[a-c,b-d],norm=a=>dot(a,a),sign=x=>x>0n?1:x<0n?-1:0;
 let checks=0,triangles=0,right=0,obtuse=0,heron=0,pedoe=0,weighted=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++};
 for(let b=1n;b<=10n;b++)for(let x=-10n;x<=10n;x++)for(let y=1n;y<=10n;y++){
  triangles++;const a2=(x-b)**2n+y*y,b2=x*x+y*y,c2=b*b;
  const O=[b*y,b2-b*x],H=[2n*y*x,2n*b*x-2n*x*x],R2=norm(O),OH2=norm(sub(O,H));
  const cosprod=(b2+c2-a2)*(c2+a2-b2)*(a2+b2-c2);
  ok((R2-OH2)*a2*b2*c2===R2*cosprod);ok(sign(R2-OH2)===sign(cosprod));
  if(cosprod===0n)right++;if(cosprod<0n)obtuse++;
 }
 for(let x=1n;x<=24n;x++)for(let y=1n;y<=24n;y++)for(let z=1n;z<=24n;z++){
  heron++;const a=y+z,b=z+x,c=x+y,s=x+y+z,q=x*y+y*z+z*x,rr=x*y*z;
  ok(a*b+b*c+c*a===s*s+q);ok(a*b*c===s*q-rr);
  ok(a**3n+b**3n+c**3n===2n*s**3n-6n*rr-3n*a*b*c);
  const D=4n*a*b*c;
  const half=[a,b,c].reduce((acc,v,i)=>{const w=[a,b,c][(i+1)%3],t=[a,b,c][(i+2)%3];return acc+(v*v-(w-t)**2n)*v;},0n);
  ok(half===D-8n*rr);
 }
 for(let c=1n;c<=4n;c++)for(let d=1n;d<=4n;d++)for(let u=-3n;u<=3n;u++)for(let w=-3n;w<=3n;w++)for(let v=1n;v<=4n;v++)for(let t=1n;t<=4n;t++){
  pedoe++;const a2=(u-c)**2n+v*v,b2=u*u+v*v,c2=c*c,A2=(w-d)**2n+t*t,B2=w*w+t*t,C2=d*d;
  const L=a2*(B2+C2-A2)+b2*(C2+A2-B2)+c2*(A2+B2-C2),D=(c*w-d*u)**2n+(c*t-d*v)**2n;
  ok(L-4n*c*d*v*t===2n*D);ok((L===4n*c*d*v*t)===(c*w===d*u&&c*t===d*v));
 }
 for(let a=1n;a<=5n;a++)for(let b=1n;b<=5n;b++)for(let c=1n;c<=5n;c++)for(let w1=1n;w1<=4n;w1++)for(let w2=1n;w2<=4n;w2++)for(let w3=1n;w3<=4n;w3++){
  weighted++;const W=w1*w2*w3,S=a*a*w2*w3+b*b*w1*w3+c*c*w1*w2,side=[a,b,c],w=[w1,w2,w3],k=[a*w2*w3,b*w1*w3,c*w1*w2];
  ok(dot([a,b],[k[0],k[1]])+c*k[2]===S);
  const d=[c*k[0]+c*2n,c*k[1]-c*3n,c*k[2]-2n*a+3n*b];
  ok(side.reduce((q,v,i)=>q+v*d[i],0n)===S*c);
  const sq=(v)=>v.reduce((q,x,i)=>q+w[i]*x*x,0n);ok(sq(d)-S*W*c*c===sq(d.map((x,i)=>x-c*k[i])));
 }
 return {checks,triangles,right,obtuse,heron,pedoe,weighted};
}
console.log(JSON.stringify(audit()));
