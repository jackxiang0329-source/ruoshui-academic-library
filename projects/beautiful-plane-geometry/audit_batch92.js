function audit(){
 const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d],scale=([a,b],k)=>[a*k,b*k],dot=([a,b],[c,d])=>a*c+b*d,norm=a=>dot(a,a),mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b],cross=([a,b],[c,d])=>a*d-b*c,eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let checks=0,schiffler=0,carnot=0,kosnita=0,lester=0,lesterSpecial=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++};
 for(let x=1n;x<=12n;x++)for(let y=1n;y<=12n;y++)for(let z=1n;z<=12n;z++){
  if(x===y&&y===z)continue;schiffler++;
  const a=y+z,b=z+x,c=x+y,p=x+y+z,S=[a*x*(p+y)*(p+z),b*y*(p+z)*(p+x),c*z*(p+x)*(p+y)];
  const lines=[[-(y-z)*(p+x),a*(p+y),-a*(p+z)],[-b*(p+x),-(z-x)*(p+y),b*(p+z)],[c*(p+x),-c*(p+y),-(x-y)*(p+z)]];
  const cross3=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d];
  lines.forEach(l=>ok(l.reduce((s,v,i)=>s+v*S[i],0n)===0n));
  ok(lines.some((l,i)=>cross3(l,lines[(i+1)%3]).some(v=>v!==0n)));
 }
 for(let b=1n;b<=5n;b++)for(let p=-3n;p<=5n;p++)for(let q=1n;q<=4n;q++){
  const A=[0n,0n],B=[b,0n],C=[p,q];
  for(let u=-3n;u<=3n;u++)for(let v=-3n;v<=3n;v++)for(let f=-2n;f<=2n;f++){
   carnot++;
   // D=B+u(C-B), E=C+v(A-C), F=A+f(B-A).
   const D=add(B,scale(sub(C,B),u)),E=add(C,scale(sub(A,C),v)),F=scale(B,f);
   const e=sub(C,B),g=sub(A,C),d=cross(e,g),r=dot(D,e),s=dot(E,g),P=[r*g[1]-s*e[1],e[0]*s-g[0]*r];
   const residual=norm(sub(D,B))-norm(sub(D,C))+norm(sub(E,C))-norm(sub(E,A))+norm(F)-norm(sub(F,B));
   ok(d*residual===2n*b*(d*F[0]-P[0]));
  }
 }
 // Circle points on radius 65: exact integer coordinates, distinct and not antipodal.
 const pts=[[65n,0n],[0n,65n],[-65n,0n],[0n,-65n],[39n,52n],[-39n,52n],[39n,-52n],[-39n,-52n],[25n,60n],[-25n,60n],[25n,-60n],[-25n,-60n]];
 for(const a of pts)for(const b of pts)for(const c of pts){
  if(eq(a,b)||eq(b,c)||eq(c,a)||[add(a,b),add(b,c),add(c,a)].some(v=>norm(v)===0n))continue;
  kosnita++;const d=add(b,c),den=norm(d),U=scale(d,4225n),N=add(add(a,b),c);
  const ua=sub(U,scale(a,den)),na=sub(N,scale(a,2n));
  ok((norm(ua)===0n)===(norm(na)===0n));
  if(norm(ua)&&norm(na))ok(cross(mul(ua,na),mul(sub(b,a),sub(c,a)))===0n);
 }
 for(let u=1n;u<=40n;u++)for(let v=-u+1n;v<u;v++){
  if(!v)continue;lester++;
  const d=u+v,F=-u*d,G=-v*d,O=u*v; // use denominator 2d for O,N,F,G.
  const vals=[2n*F,2n*G,2n*O,-O];
  const special=2n*v===-u;
  ok((new Set(vals).size===2)===special);
  if(special){lesterSpecial++;ok(vals[0]===vals[2]&&vals[1]===vals[3]);}
 }
 return {checks,schiffler,carnot,kosnita,lester,lesterSpecial};
}
console.log(JSON.stringify(audit()));
