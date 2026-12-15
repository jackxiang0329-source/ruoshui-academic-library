function audit(){
 const C={}; function ck(k,v){if(!v)throw Error(k);C[k]=(C[k]||0)+1}
 const fact=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v};
 const bin=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const sgn=k=>k%2?-1n:1n;
 // Coefficients of 2^n P_n from Rodrigues, all integral.
 const P=n=>Array.from({length:n+1},(_,j)=>{const k=(j+n)/2;return Number.isInteger(k)?sgn(n-k)*bin(n,k)*bin(2*k,n):0n});
 const L=n=>Array.from({length:n+1},(_,k)=>sgn(k)*bin(n,k)*fact(n)/fact(k));
 const H=n=>Array.from({length:n+1},(_,j)=>{const k=(n-j)/2;return Number.isInteger(k)?sgn(k)*fact(n)*2n**BigInt(j)/(fact(k)*fact(j)):0n});
 const mul=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);a.forEach((u,i)=>b.forEach((v,j)=>c[i+j]+=u*v));return c};
 for(let m=0;m<=8;m++)for(let n=0;n<=8;n++){
  let c=mul(P(m),P(n)),den=fact(m+n+1),v=c.reduce((s,z,j)=>s+(j%2?0n:2n*z*(den/BigInt(j+1))),0n);
  ck("I40 Legendre",v*BigInt(2*n+1)===(m===n?2n*2n**BigInt(m+n)*den:0n));
  ck("I43 Laguerre",mul(L(m),L(n)).reduce((s,z,j)=>s+z*fact(j),0n)===(m===n?fact(n)**2n:0n));
  c=mul(H(m),H(n));const D=4n**BigInt(Math.floor((m+n)/2));v=c.reduce((s,z,j)=>s+(j%2?0n:z*fact(j)/fact(j/2)*(D/4n**BigInt(j/2))),0n);
  ck("I44 Hermite",v===(m===n?2n**BigInt(n)*fact(n)*D:0n));
  // coefficient of x^(r+1)/(r+1)! from convolution of exact Laguerre expansions
  for(let r=0;r<=m+n;r++){let t=0n;for(let k=0;k<=r;k++)t+=bin(m,k)*bin(n,r-k);ck("I45 convolution",sgn(r)*t===sgn(r+1)*(bin(m+n,r+1)-bin(m+n+1,r+1)))}
 }
 // I58: determinant expansion over discrete uniform counting measure, 2x2
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
  const f=[1n,BigInt(a),2n],g=[BigInt(b),1n,-1n],u=[1n,0n,1n],v=[0n,2n,1n];
  let x=0n;for(let i=0;i<3;i++)for(let j=0;j<3;j++)x+=(f[i]*g[j]-f[j]*g[i])*(u[i]*v[j]-u[j]*v[i]);
  const dot=(p,q)=>p.reduce((s,z,i)=>s+z*q[i],0n);
  ck("I58 Andreief",x===2n*(dot(f,u)*dot(g,v)-dot(f,v)*dot(g,u)));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
