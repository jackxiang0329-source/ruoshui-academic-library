function audit(){
 const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
 // Exact reciprocity from integer-scaled sawtooth products.
 function ded(h,k){let s=0n;for(let j=1;j<k;j++)s+=BigInt(2*j-k)*BigInt(2*(h*j%k)-k);return s}
 for(let h=1;h<=30;h++)for(let k=1;k<=30;k++)if(gcd(BigInt(h),BigInt(k))===1n){
  const H=BigInt(h),K=BigInt(k);
  ck("I572 Dedekind reciprocity",3n*(ded(h,k)*H*H+ded(k,h)*K*K)===H*K*(H*H+K*K+1n-3n*H*K));
 }
 // Hermite coefficients, independently integrate products using Gaussian monomial moments.
 const H=[[1n],[0n,2n]];
 for(let n=1;n<8;n++){let v=Array(n+2).fill(0n);for(let i=0;i<H[n].length;i++)v[i+1]+=2n*H[n][i];for(let i=0;i<H[n-1].length;i++)v[i]-=2n*BigInt(n)*H[n-1][i];H.push(v)}
 const D=4n**12n;
 for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)for(let c=0;c<=8;c++){
  let s=0n;for(let i=0;i<=a;i++)for(let j=0;j<=b;j++)for(let k=0;k<=c;k++){let l=i+j+k;if(l%2===0){let r=l/2;s+=H[a][i]*H[b][j]*H[c][k]*fact(2*r)/fact(r)*(D/4n**BigInt(r))}}
  let i=(a+b-c)/2,j=(a+c-b)/2,k=(b+c-a)/2;let v=0n;
  if([i,j,k].every(x=>Number.isInteger(x)&&x>=0))v=2n**BigInt(i+j+k)*fact(a)*fact(b)*fact(c)/(fact(i)*fact(j)*fact(k));
  ck("I573 Hermite triple moments",s===D*v);
 }
 // I575 direct finite polynomial integration with a common exact denominator.
 for(let m=0;m<=8;m++)for(let n=0;n<=8;n++)for(let s of [1n,2n,3n,5n]){
  let a=0n,b=0n;
  for(let i=0;i<=m;i++)for(let j=0;j<=n;j++)a+=( (i+j)%2?-1n:1n)*choose(m,i)*choose(n,j)*choose(i+j,i)*s**BigInt(m+n-i-j);
  for(let j=0;j<=Math.min(m,n);j++)b+=choose(m,j)*choose(n,j)*(s-1n)**BigInt(m+n-2*j);
  ck("I575 Laguerre overlap",a===b);
 }
 // I560 ratio of beta product and binomial consecutive moments, clear denominators.
 for(let m=2;m<=12;m++)for(let n=0;n<30;n++){
  let num=BigInt(m)**BigInt(m),den=BigInt(m-1)**BigInt(m-1);
  for(let j=1;j<m;j++){num*=BigInt(m*n+j)*BigInt(m-1);den*=BigInt((m-1)*n+j+1)*BigInt(m)}
  const a=choose(m*n,n),b=choose(m*(n+1),n+1);
  ck("I560 Fuss-Catalan moment ratio",num*a*BigInt((m-1)*(n+1)+1)===den*b*BigInt((m-1)*n+1));
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
