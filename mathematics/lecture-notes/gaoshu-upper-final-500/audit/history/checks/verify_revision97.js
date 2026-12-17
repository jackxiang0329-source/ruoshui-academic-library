'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};function integ(f,l,h,N=12000){let s=0;for(let k=0;k<N;k++)s+=f(l+(h-l)*(k+.5)/N);return s*(h-l)/N}
function choose(n,k){let x=1;for(let j=1;j<=k;j++)x*= (n-j+1)/j;return x}
for(let m=1;m<=5;m++)for(const a of [.5,1,2])for(const b of [.3,1]){let ans=0,fact=1;for(let j=1;j<m;j++)fact*=j;for(let j=0;j<=m;j++)ans+=(-1)**j*choose(m,j)*(a+b*j)**(m-1)*Math.log(a+b*j);ans*=(-1)**m/fact;const num=integ(x=>Math.exp(-a*x)*(-Math.expm1(-b*x)/x)**m,0,60,30000);t(Math.abs(num-ans)<.00001*(1+Math.abs(ans)),"066 moment")}
for(const a of [.1,.5,1,2,3,4]){const C=1+a*a/3,W=Math.exp(-a*a/2),J0=integ(u=>Math.exp(-u*u/2),-a,a);const val=W*(2*a-a*C*C+2*C*a**3/3)+integ(u=>Math.exp(-u*u/2)*(-(u**4)/4+u**6/18),-a,a);t(Math.abs(val-J0/12-W*(5*a/6-a**3/18))<.000002,"067 simplify")}
for(const c of [.1,.3,.7,1,2,3])for(const x of [10,20,40]){const d=(c-c*c)/2,e=(2*c**3-4*c*c+3*c)/4,h=c/x+d/x**3+e/x**5;const y=x+h;const delta=2*x*h+h*h-Math.log1p(h/x)+.5*(1/y**2-1/x**2)+.625*(1/y**4-1/x**4);t(Math.abs(delta-2*c)<(20*(1+c**4))/x**6,"068 expansion")}
for(const N of [10,20,50,100]){let s=0;for(let j=N+1;j<=100000;j++)s+=1/j**2;s+=1/100000-1/(2*100000**2);t(Math.abs(N*N*(s-1/N)+.5)<1/N,"069 tail")}
for(const N of [1,2,3,5,10]){let H=0,K=0;for(let j=1;j<=N;j++){H+=1/j;K+=1/j**3}const moment=integ(u=>N*Math.exp(-u)*(-Math.expm1(-u))**(N-1)*(H-u)**3,0,50,50000);t(Math.abs(moment+2*K)<.00002,"069 moment")}
for(const a of [.001,.002,.004,.008]){const i1=(-Math.log(a)+Math.PI*a/2)/(1+a*a);const corr=integ(v=>{const w=v/(1-v);return (-2/(1+w)**2+1/(1+w)**3)/(1+(a*w)**2)/(1-v)**2},0,1,30000);t(Math.abs((i1+corr+Math.log(a))/3+.5)<.02,"070 constant")}
for(const c of [.3,.5,1,2,4]){const value=integ(t=>Math.cos(t)**4,-Math.PI/2,Math.PI/2)/(2*c**5);t(Math.abs(value-3*Math.PI/(16*c**5))<1e-9,"071 integral")}
return n}
console.log('通过：'+tests());
