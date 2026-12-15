function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 // I309 central binomial coefficients, exact coefficient recurrence.
 for(let n=0;n<100;n++){const a=choose(2*n,n),b=choose(2*n+2,n+1);ck("I309 Picard-Fuchs coefficients",BigInt(n+1)**2n*b*b===4n*BigInt(2*n+1)**2n*a*a)}
 // I334 independent path matching expansion of the tridiagonal determinant.
 for(let n=1;n<=12;n++)for(let z=0;z<=20;z++){
  const a=BigInt(z+2);let p=1n,q=a;for(let j=2;j<=n;j++){const t=a*q-p;p=q;q=t}
  let sum=0n;for(let k=0;k<=Math.floor(n/2);k++)sum+=(k%2?-1n:1n)*choose(n-k,k)*a**BigInt(n-2*k);
  ck("I334 path determinant",q===sum);
  let alt=0n;for(let k=0;k<=n;k++)alt+=choose(n+k+1,2*k+1)*BigInt(z)**BigInt(k);
  ck("I334 positive coefficient expansion",q===alt);
 }
 // I302 probabilists' Hermite polynomials under exact Gaussian moments.
 function moment(n){return n%2?0n:fact(n)/(2n**BigInt(n/2)*fact(n/2))}
 const H=[[1n],[0n,1n]];for(let n=1;n<12;n++){let p=Array(n+2).fill(0n);for(let j=0;j<H[n].length;j++)p[j+1]+=H[n][j];for(let j=0;j<H[n-1].length;j++)p[j]-=BigInt(n)*H[n-1][j];H.push(p)}
 for(let n=0;n<H.length;n++)for(let m=0;m<H.length;m++){let s=0n;for(let i=0;i<H[n].length;i++)for(let j=0;j<H[m].length;j++)s+=H[n][i]*H[m][j]*moment(i+j);ck("I302 Hermite orthogonality",s===(n===m?fact(n):0n))}
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
