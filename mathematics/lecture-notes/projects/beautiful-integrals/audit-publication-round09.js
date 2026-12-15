function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
 const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],eq=(a,b)=>a[0]*b[1]===b[0]*a[1],q=(a,b=1)=>[BigInt(a),BigInt(b)];
 // I287 exact finite Toeplitz determinants.
 for(let m=0;m<=7;m++)for(let n=0;n<=5;n++)for(let r=-m;r<=m;r++){
   const D=det(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>choose(2*m,m+r+i-j))));
   let a=1n,b=1n;for(let j=0;j<n;j++){a*=fact(j)*fact(2*m+j);b*=fact(m+r+j)*fact(m-r+j)}
   ck("I287 Toeplitz determinant",D*b===a);
 }
 // I270 bilinear covariance kernel versus weak-solution energy for monomial pairs.
 for(let a=0;a<=15;a++)for(let b=0;b<=15;b++){
  const kernel=add(add(q(1,(b+2)*(a+b+3)),q(1,(a+2)*(a+b+3))),q(-1,(a+2)*(b+2)));
  // v_a' = 1/[(a+1)(a+2)] - t^(a+1)/(a+1).
  const c=q(1,(a+1)*(a+2)),d=q(1,(b+1)*(b+2));
  const energy=add(add(mul(c,d),mul(q(-1,(b+1)*(b+2)),c)),add(mul(q(-1,(a+1)*(a+2)),d),q(1,(a+1)*(b+1)*(a+b+3))));
  ck("I270 Green energy",eq(kernel,energy));
 }
 // I277 exact finite Laurent constant of squared geometric sums.
 for(let n=1;n<=40;n++)for(let m=1;m<=40;m++){
  let count=0n;for(let i=0;i<n;i++)for(let j=0;j<m;j++)if(i===j)count++;
  ck("I277 geometric inner product",count===BigInt(Math.min(n,m)));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
