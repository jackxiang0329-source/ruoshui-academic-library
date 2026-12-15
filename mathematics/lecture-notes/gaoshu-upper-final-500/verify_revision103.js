'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(const c of [.1,.5,1,3,5])for(const n of [15,18,20]){const N=2**n,v=-Math.expm1(N*Math.log1p(-c/N))/(2-c/N);t(Math.abs(v-(1-Math.exp(-c))/2)<.0002,"001 moving")}
const coeff=[1];for(let j=1;j<=3;j++){let v=0;for(let k=0;k<j;k++)v+=coeff[k]*coeff[j-1-k];coeff.push(v/(2*j+1))}t(Math.abs(coeff[3]-17/315)<1e-14,"002 ODE coefficients");
for(const N of [100,200,500,1000]){let sum=0,K=30000;for(let j=0;j<K;j++){const x=(j+.5)*60/K,ex=Math.expm1(N*Math.log1p(-x/(N*N)));sum+=Math.exp(-x/2)*Math.expm1(N*Math.log1p(ex/2)+x/2)*60/K*N}t(Math.abs(sum-2)<.08,"003 next")}
for(const n of [100,200,500,1000]){const L=n+n*n*(Math.log1p(1/n)-Math.log1p(2/n));t(Math.abs(n*Math.expm1(L-1.5)+7/3)<.08,"004 next")}
for(const lam of [.2,.5,1,2]){let y=1.3**2,alpha=.5+lam,cs=[];const N=200000;for(let k=1;k<=N;k++){if([1000,2000,10000,N].includes(k))cs.push(y-2*k-alpha*Math.log(k));y+=2+(1+2*lam)/y+2*lam/y**2+lam*lam/y**3}for(let j=0;j<3;j++){let k=[1000,2000,10000][j];const approx=k*(cs[j]-cs[3])/Math.log(k);t(Math.abs(approx-alpha*alpha/2)<.45*(1+alpha*alpha/2),"005 tail")}}
for(const x of [.02,.03,.04,.05,.06]){const v=Math.sin(x)**2,L=-v/4-v*v/6-v**3/8-v**4/10;const a=Math.expm1(L);t(Math.abs((a+x*x/4)/x**4+5/96)<.001,"006 next")}
return n}
console.log('通过：'+tests());
