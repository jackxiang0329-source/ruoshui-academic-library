function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
 // I361: compare coefficients from Catalan and Narayana polynomials.
 for(let n=1;n<=35;n++)for(let k=0;k<n;k++){
  let s=0n;for(let j=0;j<=Math.floor((n-1)/2);j++)s+=choose(n-1,2*j)*choose(2*j,j)/BigInt(j+1)*choose(n-1-2*j,k-j);
  ck("I361 Narayana coefficients",BigInt(n)*s===choose(n,k)*choose(n,k+1));
 }
 // I368: determinant independently evaluated by cofactor expansion.
 for(let L=1;L<=5;L++)for(let seed=1;seed<=20;seed++){
  const t=Array.from({length:L+1},(_,j)=>BigInt(1+(seed*3+j*7)%13));
  const Q=Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>t[L]+(i===j?t[i]:0n)));
  ck("I368 banana polynomial",det(Q)===t.reduce((s,_,i)=>s+t.reduce((v,x,j)=>i===j?v:v*x,1n),0n));
 }
 // I380 finite Cauchy weighted zeta sum, exact common denominator.
 for(let N=1;N<=20;N++)for(let a=1;a<=4;a++){
  const D=fact(N)**BigInt(2*a);let left=0n,right=0n;
  for(let n=1;n<=N;n++){right+=BigInt(2*n-1)*D/BigInt(n)**BigInt(2*a);for(let m=1;m<=N;m++)left+=D/BigInt(Math.max(n,m))**BigInt(2*a)}
  ck("I380 finite Cauchy sum",left===right);
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
