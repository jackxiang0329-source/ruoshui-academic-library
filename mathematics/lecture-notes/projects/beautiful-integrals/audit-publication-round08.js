function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const f=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>f(n)/(f(k)*f(n-k));
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
 // I252: enumerate actual spanning edge subsets, independently of determinant.
 for(let n=2;n<=5;n++)for(let seed=1;seed<=12;seed++){
  const edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j,BigInt(1+(i*7+j*3+seed)%11)]);
  const L=Array.from({length:n-1},()=>Array(n-1).fill(0n));
  for(const [i,j,w] of edges){if(i)L[i-1][i-1]+=w;if(j)L[j-1][j-1]+=w;if(i&&j){L[i-1][j-1]-=w;L[j-1][i-1]-=w}}
  let sum=0n;
  for(let mask=0;mask<2**edges.length;mask++){const ix=edges.filter((_,k)=>(mask>>k)&1);if(ix.length!==n-1)continue;let seen=new Set([0]);for(let z=0;z<n;z++)for(const [i,j] of ix){if(seen.has(i))seen.add(j);if(seen.has(j))seen.add(i)}if(seen.size===n)sum+=ix.reduce((s,e)=>s*e[2],1n)}
  ck("I252 spanning tree",sum===det(L));
 }
 // I260: direct Laurent polynomial convolution, including zero boundary exponents.
 for(let n=2;n<=3;n++)for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=(n===2?0:4);c++){
  const A=[a,b,c].slice(0,n);const zero=Array(n).fill(0);let P=new Map([[zero.join(","),1n]]);
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){const Q=new Map();for(const [key,val] of P)for(let k=0;k<=A[i];k++){const ex=key.split(",").map(Number);ex[i]+=k;ex[j]-=k;const s=ex.join(",");Q.set(s,(Q.get(s)||0n)+val*(k%2?-1n:1n)*choose(A[i],k))}P=Q}
  ck("I260 Laurent constant", (P.get(zero.join(","))||0n)===f(A.reduce((x,y)=>x+y,0))/A.reduce((x,y)=>x*f(y),1n));
 }
 // I239 n=2, gamma=1: integrate the explicitly expanded squared Vandermonde.
 const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
 for(let a=1;a<=10;a++)for(let b=1;b<=10;b++){
  const B=k=>[f(a+k-1)*f(b-1),f(a+b+k-1)];
  const M=(u,v)=>add(add(mul(B(u+2),B(v)),mul(B(u),B(v+2))),mul([-2n,1n],mul(B(u+1),B(v+1))));
  const Z=M(0,0),m1=M(1,0),m2=M(1,1);
  ck("I239 first moment",eq(mul(m1,[BigInt(a+b+2),1n]),mul(Z,[BigInt(a+1),1n])));
  ck("I239 second moment",eq(mul(m2,[BigInt(a+b+1),1n]),mul(m1,[BigInt(a),1n])));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
