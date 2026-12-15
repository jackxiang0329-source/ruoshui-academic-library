function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const det=A=>A.length===0?1n:A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const rat=(a,b=1n)=>{if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(x,y)=>rat(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);
 const mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
 const eq=(x,y)=>x[0]*y[1]===y[0]*x[1];
 // I502 coefficients of the divided difference, independent homogeneous generating product.
 for(let n=2;n<=6;n++)for(let seed=0;seed<16;seed++){
  const c=Array.from({length:n},(_,i)=>BigInt((i+1)*(i+seed+1)-seed*3));
  let h=Array(13).fill(0n);h[0]=1n;
  for(let x of c)for(let k=1;k<=12;k++)h[k]+=x*h[k-1];
  for(let k=0;k<=12;k++){
   let s=rat(0n);
   for(let i=0;i<n;i++)s=add(s,rat(c[i]**BigInt(k),c.reduce((d,x,j)=>i===j?d:d*(c[i]-x),1n)));
   ck("I502 divided difference coefficients",eq(s,rat(k<n-1?0n:h[k-n+1])));
  }
 }
 // I513 exact Hilbert determinants: use common factorial denominator.
 for(let n=1;n<=7;n++){
  const D=fact(2*n-1), A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>D/BigInt(i+j+1)));
  let num=1n,den=1n;for(let j=0;j<n;j++)num*=fact(j)**4n;for(let j=0;j<2*n;j++)den*=fact(j);
  ck("I513 Hilbert determinant",det(A)*den===num*D**BigInt(n));
 }
 // I519 Pfaffian recursively, compared with product; augmented odd case via last column 1.
 function pf(A){if(!A.length)return rat(1n);let s=rat(0n);for(let j=1;j<A.length;j++){const I=Array.from({length:A.length},(_,i)=>i).filter(i=>i!==0&&i!==j);s=add(s,mul(mul(rat(j%2?1n:-1n),A[0][j]),pf(I.map(i=>I.map(k=>A[i][k])))))}return s}
 for(let n=1;n<=7;n++)for(let seed=1;seed<=24;seed++){
  const x=Array.from({length:n},(_,i)=>BigInt(1+i*(i+seed+1)));
  let prod=rat(1n);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)prod=mul(prod,rat(x[j]-x[i],x[j]+x[i]));
  const N=n+n%2;const A=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?rat(0n):j===n?rat(1n):i===n?rat(-1n):rat(x[j]-x[i],x[j]+x[i])));
  ck("I519 Schur Pfaffian",eq(pf(A),prod));
 }
 // I515/I516 finite empirical laws: direct pair distances and exact staircase area.
 for(let a=1;a<=10;a++)for(let b=1;b<=10;b++){
  const X=Array.from({length:a},(_,i)=>(i*i+3*b)%13-6),Y=Array.from({length:b},(_,i)=>(i*i+5*a)%17-8);
  const dist=(P,Q)=>P.reduce((s,x)=>s+Q.reduce((u,y)=>u+BigInt(Math.abs(x-y)),0n),0n);
  let D=2n*dist(X,Y)*BigInt(a*b)-dist(X,X)*BigInt(b*b)-dist(Y,Y)*BigInt(a*a),S=0n;
  for(let t=-8;t<=8;t++){let v=BigInt(X.filter(x=>x<=t).length*b-Y.filter(y=>y<=t).length*a);S+=2n*v*v}
  ck("I516 discrete energy distance",D===S);
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
