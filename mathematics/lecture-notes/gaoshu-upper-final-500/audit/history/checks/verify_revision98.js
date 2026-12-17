'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};function integ(f,l,h,N=20000){let s=0;for(let k=0;k<N;k++)s+=f(l+(h-l)*(k+.5)/N);return s*(h-l)/N}
for(const s of [-5,-2,-1,-.1,.1,1,2,5]){const J=z=>integ(x=>(1+x)**z/(1+x*x),0,1);const v=J(s);t(Math.abs(v-2**s*J(-s))<1e-7,"072 dual");t(v>Math.PI*2**(s/2)/4&&v<Math.PI*(1+2**s)/8,"072 bounds")}
for(const d of [.0001,.0002,.001,.002,.005]){const u=.5-d,eps=d/2-d*d+2*d**3/3;const val=(u*u*d*d+2*u*d**3/3+d**4/6)/eps**2;t(Math.abs(val-1)<.02,"073 saturation")}
let z3=0;for(let k=1;k<100000;k++)z3+=1/k**3;
for(const N of [10,20,50,100]){const b=integ(u=>(Math.exp(-u/N)-1+u/N)/(1+Math.exp(u)),0,40)*N*N;t(Math.abs(b-3*z3/4)<1/N+.001,"074 second")}
for(let N=2;N<=100;N++){const alpha=Math.SQRT2/4,f=x=>Math.abs(x-alpha)+Math.abs(x-2*alpha);const exact=(alpha**2+(1-alpha)**2+(2*alpha)**2+(1-2*alpha)**2)/2;let M=0;for(let k=1;k<=N;k++)M+=f((k-.5)/N)/N;const v=N*alpha%1,w=2*v%1;t(Math.abs(N*N*(M-exact)+Math.min(v,1-v)**2+Math.min(w,1-w)**2)<1e-9,"075 midpoint")}
for(const r of [.5,1,2,3])for(const p of [.5,1,1+r/2]){const beta=(.5-p)/r-1;for(const k of [10,20]){const T=k*Math.PI,w=x=>x**beta*(1+x**(-1/r))**(-.5)/r;const val=w(T)*T**(-beta);t(Math.abs(val-1/r)<.3/r,"076 weight")}}
for(const q of [-1.5,-2,-3])for(const L of [20,30,50]){const val=integ(u=>Math.exp(-2*u)*((Math.log(Math.E+Math.exp(L-u))/L)**q),0,30);t(Math.abs(L*(val-.5)+q/4)<.3,"077 peak correction")}
return n}
console.log('通过：'+tests());
