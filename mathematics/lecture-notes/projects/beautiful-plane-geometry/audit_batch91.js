function audit(){
 let checks=0,triangles=0,pencils=0,degenerate=0,right=0,feet=0,conjugates=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++};
 const dot=([a,b],[c,d])=>a*c+b*d,sub=([a,b],[c,d])=>[a-c,b-d],mul=([a,b],k)=>[a*k,b*k],add=([a,b],[c,d])=>[a+c,b+d],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 for(let b=1n;b<=5n;b++)for(let p=-4n;p<=6n;p++)for(let q=1n;q<=5n;q++){
  triangles++; if(p===0n||p===b||q*q===p*(b-p))right++;
  const W=p*p-q*q-b*p,A=[0n,0n],B=[b,0n],C=[p,q],V=[A,B,C];
  const alt=V.map((a,i)=>{const u=V[(i+1)%3],v=V[(i+2)%3],e=sub(v,u),d=dot(e,e);return [add(mul(u,d),mul(e,dot(sub(a,u),e))),d]});
  function circ([s,t],d){return q*(2n*s-b*d)*(s-p*d)+t*(2n*q*t+W*d);}
  function test(L,M){
   pencils++;
   const D=q*(4n*L*L+M*M),r=q*L*b,u=L*W+M*p*q,s=2n*L*r+M*u,t=M*r-2n*L*u;
   ok(L*(2n*s-b*D)+M*t===0n);
   ok(q*M*(s-p*D)-L*(2n*q*t+W*D)===0n);
   ok(circ([s,t],D)===0n);
   ok(!(2n*s===b*D&&t===0n&&s===p*D&&2n*q*t+W*D===0n));
   const F=q*(L*(s*s-t*t-b*s*D)+M*s*t)-(L*W+M*p*q)*t*D;
   const atFoot=alt.some(([num,d])=>eq(mul([s,t],d),mul(num,D)));
   ok((F===0n)===atFoot);
   if(F===0n)degenerate++;
  }
  for(let l=-4n;l<=4n;l++)for(let m=-4n;m<=4n;m++)if(l||m)test(l,m);
  for(const [num,d] of alt){feet++;ok(circ(num,d)===0n);const [s,t]=num;let L=t,M=b*d-2n*s;if(!L&&!M){L=q*(s-p*d);M=2n*q*t+W*d;}ok(L!==0n||M!==0n);test(L,M);}
 }
 for(let x=-3n;x<=3n;x++)for(let y=-3n;y<=3n;y++)for(let z=-3n;z<=3n;z++){
  if(!x||!y||!z)continue;
  for(let l=-2n;l<=2n;l++)for(let m=-2n;m<=2n;m++){
   if(!l&&!m)continue;const n=-(l*x+m*y);const line=[l*z,m*z,n];
   for(const weights of [[1n,1n,1n],[4n,9n,25n]]){
    conjugates++;const [a,b,c]=weights,[L,M,N]=line.map((v,i)=>v*weights[i]),X=a*y*z,Y=b*z*x,Z=c*x*y;
    ok(L*Y*Z+M*Z*X+N*X*Y===0n);
    ok((a*Y*Z)*y===(b*Z*X)*x&&(a*Y*Z)*z===(c*X*Y)*x);
    const zeros=line.filter(v=>v===0n).length;ok(zeros<=1);
    if(!L)ok(M*Z+N*Y===0n);
    if(!M)ok(L*Z+N*X===0n);
    if(!N)ok(L*Y+M*X===0n);
   }
  }
 }
 return {checks,triangles,pencils,degenerate,right,feet,conjugates};
}
console.log(JSON.stringify(audit()));
