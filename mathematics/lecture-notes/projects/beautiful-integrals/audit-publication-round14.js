function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const N=180,A=Array(N+1).fill(0n);A[0]=1n;
 for(let k=1;k<=N;k++)for(let j=N;j>=k;j--)A[j]-=A[j-k];
 const B=Array(N+1).fill(0n);for(let j=-20;j<=20;j++){let n=j*(3*j-1)/2;if(n<=N)B[n]+=j%2?-1n:1n}
 for(let n=0;n<=N;n++)ck("I462 pentagonal coefficients",A[n]===B[n]);
 // Jacobi in t=(1+x)/2: polynomial coefficients in t, exact beta moments.
 for(let a=0;a<=3;a++)for(let b=0;b<=3;b++){
  let P=[];for(let n=0;n<=7;n++){
   let v=Array(n+1).fill(0n);
   for(let j=0;j<=n;j++)for(let h=0;h<=n-j;h++)v[j+h]+=choose(n+a,j)*choose(n+b,n-j)*choose(n-j,h)*((n-j+h)%2?-1n:1n);
   P.push(v);
  }
  const D=fact(2*7+a+b+1);
  for(let m=0;m<=7;m++)for(let n=0;n<=7;n++){
   let s=0n;for(let i=0;i<=m;i++)for(let j=0;j<=n;j++)s+=P[m][i]*P[n][j]*fact(b+i+j)*fact(a)*(D/fact(a+b+i+j+1));
   const num=fact(n+a)*fact(n+b),den=BigInt(2*n+a+b+1)*fact(n)*fact(n+a+b);
   ck("I480 Jacobi orthogonality",s*den===(m===n?D*num:0n));
  }
 }
 // independent lattice walk recurrence.
 let walk=new Map([["0,0",1n]]);
 for(let t=0;t<=24;t++){
  ck("I491 square lattice returns",(walk.get("0,0")||0n)===(t%2?0n:choose(t,t/2)**2n));
  let next=new Map();for(const [key,v] of walk){let [x,y]=key.split(",").map(Number);for(let [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){let k=`${x+a},${y+b}`;next.set(k,(next.get(k)||0n)+v)}}walk=next;
 }
 // Exact B1 product integration over a common rational mesh.
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 for(let m=1;m<=18;m++)for(let n=1;n<=18;n++){
  let d=gcd(m,n),L=m*n/d,sum=0n;
  for(let i=0;i<L;i++){
   let a=BigInt(2*m*i-2*L*Math.floor(m*i/L)-L),b=BigInt(2*n*i-2*L*Math.floor(n*i/L)-L),u=BigInt(m),v=BigInt(n);
   // multiply integral on a mesh cell by 12 L^3.
   sum+=3n*a*b+3n*(a*v+b*u)+4n*u*v;
  }
  ck("I482 Bernoulli B1 correlation",sum*BigInt(m*n)===BigInt(d*d)*BigInt(L)**3n);
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
