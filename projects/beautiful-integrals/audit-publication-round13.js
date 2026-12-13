function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
 const P=Array.from({length:9},(_,n)=>Array.from({length:Math.floor(n/2)+1},(_,k)=>[n-2*k,(k%2?-1n:1n)*choose(n,k)*choose(2*n-2*k,n)]));
 const D=fact(25);
 for(let l=0;l<=8;l++)for(let m=0;m<=8;m++)for(let n=0;n<=8;n++){
  let s=0n;for(let [i,a] of P[l])for(let [j,b] of P[m])for(let [k,c] of P[n])if((i+j+k)%2===0)s+=2n*a*b*c*(D/BigInt(i+j+k+1));
  const g=(l+m+n)/2;let num=0n,den=1n;
  if(Number.isInteger(g)&&g>=Math.max(l,m,n)){num=2n*fact(g)**2n*fact(2*g-2*l)*fact(2*g-2*m)*fact(2*g-2*n);den=fact(g-l)**2n*fact(g-m)**2n*fact(g-n)**2n*fact(2*g+1)}
  ck("I432 Gaunt integral",s*den===num*D*2n**BigInt(l+m+n));
 }
 for(let k=1;k<=5;k++)for(let seed=1;seed<=20;seed++){
  const gaps=Array.from({length:k+1},(_,j)=>BigInt(1+(seed*3+j*7)%11));let L=gaps.reduce((a,b)=>a+b,0n),a=gaps.slice(0,k).map((_,i)=>gaps.slice(0,i+1).reduce((a,b)=>a+b,0n));
  let M=a.map((x,i)=>a.map((y,j)=>(i<j?x:y)*(L-(i<j?y:x))));
  ck("I436 massless Green determinant",det(M)===gaps.reduce((a,b)=>a*b,1n)*L**BigInt(k-1));
 }
 for(let n=2;n<=20;n++)for(let p=0;p<=n;p++)for(let q=0;q<=n;q++){
  const N=BigInt(n),P=BigInt(p),Q=BigInt(q),a=P*Q;
  // denominator N²(N²-1), sum four classes then subtract mean square.
  const num=a*2n*N*(N-1n)+a*(P+Q-2n)*N*(N-1n)+a*(P-1n)*(Q-1n)*N*N-a*a*(N*N-1n);
  ck("I460 projection variance",num===a*(N-P)*(N-Q));
 }
 for(let p of [3n,5n,7n,11n])for(let j=0;j<=40;j++){
  let S=k=>k<0?0n:((p**BigInt(k+1)-1n)/(p-1n))**2n;
  ck("I446 local Euler coefficients",S(j)-(1n+p+p*p)*S(j-1)+(p+p*p+p*p*p)*S(j-2)-p**3n*S(j-3)===(j===0?1n:j===1?p:0n));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
