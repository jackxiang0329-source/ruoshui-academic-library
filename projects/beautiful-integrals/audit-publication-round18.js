function audit(){
 const counts={},ck=(k,v)=>{if(!v)throw Error(k);counts[k]=(counts[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const C=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 let E=[1n];
 for(let n=2;n<=14;n++){
  for(let m=1;m<n;m++){let s=0n;for(let j=0;j<=m;j++)s+=(j%2?-1n:1n)*C(n,j)*BigInt(m-j)**BigInt(n-1);ck("I638 Eulerian spline nodes",s===E[m-1])}
  E=Array.from({length:n},(_,k)=>BigInt(k+1)*(E[k]||0n)+BigInt(n-k)*(E[k-1]||0n));
 }
 // I640: evaluate scaled centered spline at rational mesh x=a/12, exact moments.
 for(let n=3;n<=10;n++)for(let a=0;a<12;a++){
  const D=12n**BigInt(n-1)*fact(n-1);let s0=0n,s1=0n,s2=0n;
  for(let k=-n;k<=n;k++){let v=BigInt(a-12*k),b=0n;for(let j=0;j<=n;j++){let z=v+BigInt(6*n-12*j);if(z>0n)b+=(j%2?-1n:1n)*C(n,j)*z**BigInt(n-1)}s0+=b;s1+=b*v;s2+=b*v*v}
  ck("I640 partition of unity",s0===D);ck("I640 first moment",s1===0n);ck("I640 second moment",s2===12n*BigInt(n)*D);
 }
 // I648: direct integer matrix powers compared with closed walk formula.
 for(let n=1;n<=9;n++)for(let seed=1;seed<=4;seed++){
  const c=k=>Math.abs(k)>2?0n:BigInt((Math.abs(k)+seed)%5-2);
  const A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>c(i-j)));
  let P=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1n:0n));
  for(let r=1;r<=6;r++){
   P=P.map(row=>A[0].map((_,j)=>row.reduce((s,v,k)=>s+v*A[k][j],0n)));
   let tr=P.reduce((s,row,i)=>s+row[i],0n),sum=0n;
   function walk(i,s,lo,hi,v){if(i===r){if(s===0)sum+=BigInt(Math.max(0,n-hi+lo))*v;return}for(let k=-2;k<=2;k++)walk(i+1,s+k,Math.min(lo,s+k),Math.max(hi,s+k),v*c(k))}
   walk(0,0,0,0,1n);ck("I648 closed walk trace",tr===sum);
  }
 }
 // I651: exact determinant via independent fraction-free elimination, including critical case.
 function det(A){A=A.map(r=>r.slice());let prev=1n;for(let k=0;k<A.length-1;k++){let pivot=A[k][k];if(!pivot)throw Error("zero pivot");for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(A[i][j]*pivot-A[i][k]*A[k][j])/prev;for(let i=k+1;i<A.length;i++)A[i][k]=0n;prev=pivot}return A[A.length-1][A.length-1]}
 for(let b=1;b<=6;b++)for(let a=2*b;a<=2*b+5;a++){let u=1n,v=BigInt(a);for(let n=1;n<=10;n++){let A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?BigInt(a):Math.abs(i-j)===1?BigInt(b):0n));ck("I651 tridiagonal determinant",det(A)===v);if(a===2*b)ck("I651 critical determinant",v===BigInt(n+1)*BigInt(b)**BigInt(n));[u,v]=[v,BigInt(a)*v-BigInt(b*b)*u]}}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0)}
}
console.log(JSON.stringify(audit()));
