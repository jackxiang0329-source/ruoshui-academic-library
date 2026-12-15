function audit(){
 let checks=0,directions=0,spurious=0,circularLimit=0;
 const ok=(x)=>{if(!x)throw Error("assertion "+checks);checks++};
 for(let b=1n;b<=16n;b++)for(let c=1n;c<=16n;c++)for(let u=-8n;u<=8n;u++)for(let v=-8n;v<=8n;v++){
  if(!u&&!v)continue;directions++;
  const b2=b*b,c2=c*c,a2=b2+c2,N=u*u+v*v,A=b2*v*v+a2*u*u,B=b2*u*u+a2*v*v;
  const discr=H=>H*u*u*v*v*c2*c2-A*(H*B-a2*b2*N*N);
  const Hplus=c2*u*u+b2*N,Hminus=c2*u*u-b2*N;
  ok(discr(Hplus)===0n);
  ok(Hplus-c2*u*u===b2*N);
  ok((Hminus>=0n)===(c2*u*u>=b2*N));
  if(Hminus>=0n){spurious++;ok(discr(Hminus)>0n);ok(Hminus-c2*u*u===-b2*N);if(c===b){circularLimit++;ok(v===0n&&Hminus===0n);}}
  if(c<b)ok(Hminus<0n);
 }
 return {checks,directions,spurious,circularLimit};
}
console.log(JSON.stringify(audit()));
