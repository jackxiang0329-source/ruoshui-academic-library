function audit(){
const C={},ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
const fact=n=>{let x=1n;for(let j=2;j<=n;j++)x*=BigInt(j);return x};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const rat=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
const eq=(x,y)=>x[0]*y[1]===y[0]*x[1];
// I581 monomial divided differences vs simplex moments (complete homogeneous).
for(let n=1;n<=6;n++)for(let seed=0;seed<12;seed++){
let x=Array.from({length:n+1},(_,i)=>BigInt(i*(i+seed+1)-seed));
let h=Array(13).fill(0n);h[0]=1n;for(let y of x)for(let k=1;k<=12;k++)h[k]+=y*h[k-1];
for(let k=0;k<=12;k++){let s=rat(0n);for(let i=0;i<=n;i++)s=add(s,rat(x[i]**BigInt(k),x.reduce((v,y,j)=>j===i?v:v*(x[i]-y),1n)));ck("I581 monomial simplex difference",eq(s,rat(k<n?0n:h[k-n])))}
}
// I592/593: finite convolution of uniform spectral coefficients, then second difference.
for(let N=1;N<=120;N++){
let a=k=>BigInt(Math.max(0,N-Math.abs(k))),c=k=>{let s=0n;for(let j=1-N;j<N;j++)s+=a(j)*a(k-j);return s};
let n=BigInt(N),c0=c(0),c1=c(1);
ck("I592 Fejer mass",3n*c0===n*(2n*n*n+1n));
ck("I593 Jackson chord moment",(2n*c0-2n*c1)*(2n*n*n+1n)===6n*c0);
}
// I598/599: uniform measure on finite integer supports, monic orthogonal polynomial from exact linear equations; test orthogonality of polynomial remainder.
function solve(A,b){let n=b.length,M=A.map((r,i)=>r.map(x=>rat(x)).concat([rat(b[i])]));for(let j=0;j<n;j++){let k=M.findIndex((r,i)=>i>=j&&r[j][0]!==0n);if(k<0)throw Error("singular");[M[k],M[j]]=[M[j],M[k]];let v=M[j][j];M[j]=M[j].map(x=>mul(x,rat(v[1],v[0])));for(let i=0;i<n;i++)if(i!==j){let w=M[i][j];M[i]=M[i].map((x,l)=>add(x,mul(rat(-w[0],w[1]),M[j][l])))}}return M.map(r=>r[n])}
for(let n=1;n<=6;n++)for(let seed=1;seed<=10;seed++){
let x=Array.from({length:n+3},(_,i)=>BigInt(i+seed-5)),mom=k=>x.reduce((s,y)=>s+y**BigInt(k),0n);
let P=solve(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>mom(i+j))),Array.from({length:n},(_,i)=>-mom(n+i))).concat([rat(1n)]);
for(let k=0;k<n;k++){let s=rat(0n);for(let i=0;i<=n;i++)s=add(s,mul(P[i],rat(mom(k+i))));ck("I598 orthogonal quotient",eq(s,rat(0n)))}
let H=rat(0n),E=rat(0n);for(let i=0;i<=n;i++){E=add(E,mul(P[i],rat(mom(n+i))));for(let j=0;j<=n;j++)H=add(H,mul(mul(P[i],P[j]),rat(mom(i+j))))}ck("I599 monic error norm",eq(H,E)&&H[0]>0n)
}
// I619 Poisson moments from falling factorial partition recursion vs direct Touchard polynomial coefficients.
let S=[[1n]];for(let n=1;n<=18;n++)S.push(Array.from({length:n+1},(_,k)=>(S[n-1][k-1]||0n)+BigInt(k)*(S[n-1][k]||0n)));
let B=[[1n]];for(let n=1;n<=18;n++){let a=Array(n+1).fill(0n);for(let j=0;j<n;j++){let bin=fact(n-1)/(fact(j)*fact(n-1-j));for(let k=0;k<B[j].length;k++)a[k+1]+=bin*B[j][k]}B.push(a);for(let k=0;k<=n;k++)ck("I619 Poisson partition coefficients",a[k]===S[n][k])}
return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)}
}
console.log(JSON.stringify(audit()));
