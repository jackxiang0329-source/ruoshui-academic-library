function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 // q-Dyson: directly multiply integer Laurent polynomials at q=1/2 or 1/3, clearing each factor's denominator.
 for(let base of [2n,3n])for(let a=0;a<=3;a++)for(let b=0;b<=3;b++)for(let c=0;c<=3;c++){
  const A=[a,b,c],zero="0,0,0";let P=new Map([[zero,1n]]),power=0;
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let dir of [0,1]){
   const num=dir?A[j]:A[i];for(let k=0;k<num;k++){
    const exp=k+dir, Q=new Map();power+=exp;
    const add=(key,v)=>Q.set(key,(Q.get(key)||0n)+v);
    for(const [key,v] of P){add(key,v*base**BigInt(exp));let e=key.split(",").map(Number);e[dir?j:i]++;e[dir?i:j]--;add(e.join(","),-v)}
    P=Q;
   }
  }
  const qfact=n=>{let num=1n,den=1n;for(let k=1;k<=n;k++){num*=base**BigInt(k)-1n;den*=base**BigInt(k)}return [num,den]};
  let [num,den]=qfact(a+b+c);for(let x of A){let [u,v]=qfact(x);num*=v;den*=u}
  ck("I382 q-Dyson constant term",(P.get(zero)||0n)*den===num*base**BigInt(power));
 }
 // Four-square representation count by direct ordered pair convolution.
 const N=300,r2=Array(N+1).fill(0n),R=Math.floor(Math.sqrt(N));
 for(let x=-R;x<=R;x++)for(let y=-R;y<=R;y++){let n=x*x+y*y;if(n<=N)r2[n]++}
 for(let n=1;n<=N;n++){let s=0n,d=0n;for(let i=0;i<=n;i++)s+=r2[i]*r2[n-i];for(let j=1;j<=n;j++)if(n%j===0&&j%4!==0)d+=BigInt(j);ck("I403 four squares",s===8n*d)}
 // Tau coefficients: finite product, independent logarithmic recurrence.
 const M=100;let P=Array(M).fill(0n);P[0]=1n;
 for(let m=1;m<M;m++){let Q=Array(M).fill(0n);for(let i=0;i<M;i++)for(let j=0;j<=24&&i+j*m<M;j++)Q[i+j*m]+=P[i]*(j%2?-1n:1n)*choose(24,j);P=Q}
 const sig=n=>{let s=0n;for(let j=1;j<=n;j++)if(n%j===0)s+=BigInt(j);return s};
 for(let n=2;n<=M;n++){let v=0n;for(let j=1;j<n;j++)v+=sig(j)*P[n-j-1];ck("I420 tau recurrence",BigInt(n-1)*P[n-1]===-24n*v)}
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
