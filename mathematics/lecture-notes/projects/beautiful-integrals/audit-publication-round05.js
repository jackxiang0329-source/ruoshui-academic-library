function audit(){
 const C={};const ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 function Q(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sub=(a,b)=>add(a,Q(-b[0],b[1])),pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const fact=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z},bin=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k)),poch=(a,n)=>{let z=1n;for(let i=0;i<n;i++)z*=BigInt(a+i);return z};
 for(let n=0;n<=8;n++)for(let c=1;c<=5;c++)for(let b=1;b<=5;b++)for(let l=1;l<=3;l++){
  const a=c+n+l,d=1+a+b-c-n;
  let s=Q(0);for(let j=0;j<=n;j++)s=add(s,Q(poch(-n,j)*poch(a,j)*poch(b,j),fact(j)*poch(c,j)*poch(d,j)));
  const r=Q(poch(c-a,n)*poch(c-b,n),poch(c,n)*poch(c-a-b,n));
  ck("I122 Saalschutz finite sum",eq(s,r));
  for(let j=0;j<=n;j++)ck("I122 reflected rising factorial",poch(c-a,n-j)*poch(d-b,j)===(j%2?-1n:1n)*poch(c-a,n));
 }
 for(let a=0;a<=6;a++)for(let b=0;b<=6;b++)for(let c=0;c<=6;c++){
  let s=0n;for(let k=-Math.max(a,b,c);k<=Math.max(a,b,c);k++)s+=(k%2?-1n:1n)*bin(a+b,a+k)*bin(b+c,b+k)*bin(c+a,c+k);
  ck("I124 Dixon alternating sum",s===fact(a+b+c)/(fact(a)*fact(b)*fact(c)));
 }
 for(const q of [Q(1,2),Q(2,3),Q(3,4)])for(let n=0;n<=10;n++){
  let poly=[Q(1)];for(let j=0;j<n;j++){const r=Array(poly.length+1).fill(null).map(()=>Q(0));for(let k=0;k<poly.length;k++){r[k]=add(r[k],poly[k]);r[k+1]=add(r[k+1],mul(poly[k],pow(q,j)))}poly=r}
  const qfac=m=>{let v=Q(1);for(let j=1;j<=m;j++)v=mul(v,sub(Q(1),pow(q,j)));return v};
  let lhs=Q(0),rhs=Q(0);for(let k=0;k<=n;k++){const c=mul(pow(q,k*(k-1)/2),div(qfac(n),mul(qfac(k),qfac(n-k))));ck("I126 q-binomial coefficient",eq(poly[k],c));const moment=div(sub(Q(1),q),sub(Q(1),pow(q,k+1)));lhs=add(lhs,mul(poly[k],moment));rhs=add(rhs,mul(c,moment))}
  ck("I126 Jackson polynomial integral",eq(lhs,rhs));
 }
 // I109 coefficient identity after normalizing pi out by writing cubic coefficient C.
 for(let V=1;V<=5;V++)for(let A=1;A<=5;A++)for(let M=1;M<=5;M++)for(let c=1;c<=3;c++){
  const w=[BigInt(V),BigInt(A),BigInt(M),BigInt(c)],d=[w[1],2n*w[2],3n*w[3]],dd=[2n*w[2],6n*w[3]];
  const p=Array(5).fill(0n);for(let i=0;i<3;i++)for(let j=0;j<3;j++)p[i+j]+=2n*d[i]*d[j];for(let i=0;i<4;i++)for(let j=0;j<2;j++)p[i+j]-=3n*w[i]*dd[j];
  ck("I109 parallel body coefficient",p[4]===0n&&p[3]===0n&&p[2]===2n*w[2]**2n-6n*w[1]*w[3]);
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
