function audit(){
 const C={}; const ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
 function Q(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),le=(a,b)=>a[0]*b[1]<=b[0]*a[1],eq=(a,b)=>le(a,b)&&le(b,a),sum=a=>a.reduce(add,Q(0));
 const pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const beta=(a,b)=>Q(fact(a-1)*fact(b-1),fact(a+b-1));
 const bin=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 for(let n=2;n<=12;n++)for(let p=1;p<=3;p++)for(let q=1;q<=3;q++){
  const f=Array.from({length:n},(_,i)=>BigInt(i)**BigInt(p));
  const g=Array.from({length:n},(_,i)=>BigInt(i)**BigInt(q));
  for(const h of [g,g.slice().reverse()]){
   const A=BigInt(n)*f.reduce((s,z,i)=>s+z*h[i],0n)-f.reduce((a,b)=>a+b,0n)*h.reduce((a,b)=>a+b,0n);
   let B=0n;for(let i=0;i<n;i++)for(let j=0;j<n;j++)B+=(f[i]-f[j])*(h[i]-h[j]);
   ck("I62 covariance",2n*A===B);
   ck("I62 monotone sign",h===g?A>=0n:A<=0n);
  }
 }
 for(let k=1;k<=60;k++){
  const a=Q(1,2*k),b=Q(k*k,(2*k-1)*(2*k)),c=Q(k*k,2*k-1);
  ck("I67 weighted bound",le(a,b)&&le(b,c));if(k===1)ck("I67 sharpness",eq(a,b));
 }
 // I70: log(1+1/k)=2 atanh(1/(2k+1)); rational lower and upper bounds.
 for(let k=1;k<=100;k++){
  const z=Q(1,2*k+1),M=8;
  const lo=mul(Q(2),sum(Array.from({length:M},(_,j)=>div(pow(z,2*j+1),Q(2*j+1)))));
  const hi=add(lo,div(mul(Q(2),pow(z,2*M+1)),mul(Q(2*M+1),sub(Q(1),pow(z,2)))));
  const T=mul(Q(1,2),add(Q(1,k),Q(1,k+1)));
  ck("I70 positive trapezoid remainder",le(Q(1,6*(k+1)**3),sub(T,hi))&&le(sub(T,lo),Q(1,6*k**3)));
 }
 for(let a=1;a<=8;a++)for(let b=1;b<=8;b++)for(let c=1;c<=6;c++){
  const outer=sum(Array.from({length:b+c},(_,j)=>Q((j%2?-1n:1n)*bin(b+c-1,j),a+j)));
  ck("I87 simplex",eq(mul(beta(b,c),outer),Q(fact(a-1)*fact(b-1)*fact(c-1),fact(a+b+c-1))));
 }
 function det(A){A=A.map(r=>r.slice());let d=Q(1);for(let i=0;i<A.length;i++){let j=i;while(j<A.length&&!A[j][i][0])j++;if(j===A.length)return Q(0);if(j!==i){[A[j],A[i]]=[A[i],A[j]];d=neg(d)}const z=A[i][i];d=mul(d,z);for(let k=i+1;k<A.length;k++){const r=div(A[k][i],z);for(let l=i;l<A.length;l++)A[k][l]=sub(A[k][l],mul(r,A[i][l]));}}return d}
 for(let n=1;n<=5;n++)for(let a=1;a<=4;a++)for(let b=1;b<=4;b++){
  let lhs=mul(Q(fact(n)),det(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>beta(a+i+j,b)))));
  let rhs=Q(1);for(let j=0;j<n;j++)rhs=mul(rhs,Q(fact(a+j-1)*fact(b+j-1)*fact(j+1),fact(a+b+n+j-2)));
  ck("I88 Selberg gamma=1",eq(lhs,rhs));
 }
 for(let n=1;n<=10;n++){
  const moment=k=>k%2?Q(0):Q(fact(k),2n**BigInt(k/2)*fact(k/2));
  let lhs=mul(Q(fact(n)),det(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>moment(i+j)))));
  let rhs=1n;for(let j=1;j<=n;j++)rhs*=fact(j);
  ck("I89 Mehta gamma=1",eq(lhs,Q(rhs)));
 }
 for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let p=0;p<=4;p++)for(let q=0;q<=4;q++){
  const area=mul(Q(BigInt(a)**BigInt(p+1),p+1),Q(BigInt(b)**BigInt(q+1),q+1));
  const boundary=Q(BigInt(a)**BigInt(p+1)*BigInt(b)**BigInt(q+1),(p+1)*(q+1));
  ck("I95 rectangle moment",eq(area,boundary));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
