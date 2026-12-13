"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function pow(x,n){return x**B(n)}function choose(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*B(n-i+1)/B(i);return a}
for(let a=-3;a<=3;a++)for(let m=0;m<=8;m++)for(let k=0;k<=m;k++)for(let e=1;e<=3;e++){let diff=0n;for(let l=0;l<=k;l++)diff+=B((-1)**(k-l))*choose(k,l)*pow(B(a+l*e),m);let expansion=0n;for(let h=k;h<=m;h++){let s=0n;for(let l=0;l<=k;l++)s+=B((-1)**(k-l))*choose(k,l)*pow(B(l),h);expansion+=choose(m,h)*pow(B(a),m-h)*pow(B(e),h)*s}ck("I711 finite difference expansion",diff===expansion)}
for(let n=1;n<=12;n++)for(let s=1;s<=16;s++){let h=B(n*(s+n-1)),d=B(s+2*n-2);ck("I740 fixed trace sign",d*(d+2n)>h);ck("I740 covariance numerator",h*(d+1n)**2n-(h+1n)*d*(d+2n)===h-d*(d+2n))}
for(let u=0;u<=8;u++)for(let v=1;v<=9;v++)for(let n=0;n<=12;n++){let sum=0n;for(let k=0;k<=n;k++)sum+=pow(-B(u),k)*pow(B(v),n-k);ck("I731 finite geometric identity",(B(v)+B(u))*sum+pow(-B(u),n+1)===pow(B(v),n+1))}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
