'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
const fact=k=>{let f=1;for(let j=1;j<=k;j++)f*=j;return f};
let coef=[1];for(let k=1;k<=4;k++)coef.push((k===1?.25:k===2?1/24:0)+coef[k-1]/4);for(let k=0;k<=3;k++)t(Math.abs(coef[k]-1/fact(k+1))<1e-14,"019 match");t(Math.abs(24*(coef[4]-1/120)-.05)<1e-14,"019 jump");
for(const d of [-2,0,3])for(const K of [.5,1,4])for(const x of [.125,.25,.5,1]){const H=z=>Math.sin(2*Math.PI*Math.log2(z))+d*z/4+K*z*z/12;const G=z=>H(z)-d*z/4;t(Math.abs((H(2*x)-H(x)-d*x/4)*4*x*x-K*x**4)<1e-12,"020 sharp residual");t(Math.abs(G(x)-Math.sin(2*Math.PI*Math.log2(x))-K*x*x/12)<1e-12,"020 sharp error")}
for(let m=2;m<=30;m++){let a=[1,0,0],H=0,K=0;for(let j=1;j<=m;j++){a=[a[0],a[1]+a[0]/j,a[2]+a[1]/j];H+=1/j;K+=1/(j*j)}t(Math.abs(2*a[2]-H*H+K)<1e-12,"021 m");t(Math.abs(2*a[1]-2*H)<1e-12,"021 m+1");t(Math.abs(2*(a[0]-a[1])-(2-2*H))<1e-12,"021 m+2")}
function integ(f,N=20000){let s=0;for(let k=0;k<N;k++)s+=f((k+.5)/N)/N;return s}
for(const x of [.001,.002,.005,.01,.02]){const A=integ(u=>u*((1+x)/(1+u*x))**2),B=integ(u=>u*u*((1+x)/(1+u*x))**3);t(B<A,"022 ordering");t(Math.abs((A-.5)/x-1/3)<.01,"022 A derivative");t(Math.abs((B-1/3)/x-1/4)<.01,"022 B derivative")}
for(const x of [1e-5,1e-8,1e-12,1e-16,1e-20]){const l=Math.log(x),z=x*l,v=(Math.expm1(z)+x*(2*l+1)+Math.expm1(z)*x*(l+1)**2)/(x*l);t(Math.abs(v-3)<.1,"023 log correction")}
const tc=[0,1,-1,2,-5],mul=(a,b)=>Array.from({length:5},(_,k)=>a.slice(0,k+1).reduce((s,v,j)=>s+v*(b[k-j]||0),0));let exp=[1,0,0,0,0],power=[1,0,0,0,0];for(let k=1;k<=4;k++){power=mul(power,tc);for(let j=0;j<=4;j++)exp[j]+=2**k/fact(k)*power[j]}t(Math.abs(exp[3]*6-8)<1e-12,"024 third");t(Math.abs(exp[4]*24+80)<1e-12,"024 fourth");
return n}
console.log('通过：'+tests());
