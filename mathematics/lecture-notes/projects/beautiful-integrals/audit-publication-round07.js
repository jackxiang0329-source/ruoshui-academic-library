function audit(){
 const C={};const ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
 const beta=(a,b)=>[fact(a-1)*fact(b-1),fact(a+b-1)];
 for(let a=2;a<=12;a++)for(let b=2;b<=12;b++){
  const [p,q]=beta(a,b),[r,s]=beta(a+1,b-1),[u,v]=beta(a-1,b+1);
  ck("I198 scalar direct moment",r*q*BigInt(b-1)===s*p*BigInt(a));
  ck("I198 scalar inverse moment",u*q*BigInt(a-1)===v*p*BigInt(b));
 }
 function det(A){if(!A.length)return 1n;if(A.length===1)return A[0][0];return A[0].reduce((s,v,j)=>s+(j%2?-1n:1n)*v*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n)}
 function subsets(n,k){const a=[];function rec(i,s){if(s.length===k){a.push(s);return}for(let j=i;j<=n-k+s.length;j++)rec(j+1,[...s,j])}rec(0,[]);return a}
 // Derivative of X=LL^T in the independent lower triangular coordinates.
 for(let d=1;d<=4;d++)for(let z=1;z<=5;z++){
  const ij=[];for(let i=0;i<d;i++)for(let j=0;j<=i;j++)ij.push([i,j]);
  const L=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>j>i?0n:BigInt(i===j?z+i:(i+j+z)%5-2)));
  const J=ij.map(([i,j])=>ij.map(([a,b])=>(i===a?L[j][b]:0n)+(j===a?L[i][b]:0n)));
  let target=2n**BigInt(d);for(let i=0;i<d;i++)target*=L[i][i]**BigInt(d-i);
  ck("I194 Cholesky Jacobian",det(J)===target);
 }
 // Discrete finite-rank Fredholm series: distinct sites give principal minors.
 for(let n=1;n<=5;n++)for(let r=1;r<=3;r++)for(let seed=1;seed<=5;seed++){
  const U=Array.from({length:n},(_,i)=>Array.from({length:r},(_,j)=>BigInt((i*3+j*2+seed)%7-3)));
  const V=Array.from({length:n},(_,i)=>Array.from({length:r},(_,j)=>BigInt((i*2+j*4+seed*2)%5-2)));
  const K=U.map(a=>V.map(b=>a.reduce((s,z,j)=>s+z*b[j],0n)));
  const M=Array.from({length:r},(_,i)=>Array.from({length:r},(_,j)=>V.reduce((s,v,k)=>s+v[i]*U[k][j],0n)));
  for(let k=0;k<=Math.max(n,r);k++){
   const pm=A=>subsets(A.length,k).reduce((s,ix)=>s+det(ix.map(i=>ix.map(j=>A[i][j]))),0n);
   ck("I219 Fredholm principal minors",pm(K)===pm(M));
  }
 }
 // I208: number of perfect matchings and variance-scaled univariate Gaussian moments.
 function pairs(n){if(!n)return 1n;let z=0n;for(let j=1;j<n;j++)z+=pairs(n-2);return z}
 for(let m=0;m<=6;m++)for(let v=1;v<=5;v++)ck("I208 Gaussian pairings",pairs(2*m)*BigInt(v)**BigInt(m)===fact(2*m)/(2n**BigInt(m)*fact(m))*BigInt(v)**BigInt(m));
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
