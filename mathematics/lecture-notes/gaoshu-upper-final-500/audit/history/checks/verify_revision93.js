'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(const r of [-.4,-.3,-.2,0,.2,.3,.4])for(const e of [1e-6,1e-8]){const D=2-6*r*r;const f=x=>e-x*x*(D-4*r*x-x*x);function side(s){let l=0,h=2*Math.sqrt(e/D);for(let i=0;i<60;i++){let m=(l+h)/2;if(f(s*m)>0)l=m;else h=m}return s*(l+h)/2}const u=side(-1),v=side(1);t(Math.abs((u+v)/(2*e)-2*r/D**2)<.0002,"042 drift")}
for(const a of [0,.5,2])for(const b of [.5,1,2])for(const c of [.5,1,2])for(const sig of [-1,1]){const X=1000,x=sig*X;const dr=b*b/(Math.hypot(x-a,b)+X-sig*a),ds=c*c/(Math.hypot(x+a,c)+X+sig*a);t(Math.abs(X*X*((dr+ds)/2-(b*b+c*c)/(4*X))-sig*a*(b*b-c*c)/4)<.015,"043 next")}
for(const L of [100,1000,10000,100000]){let u=L;for(let i=0;i<20;i++)u=L+Math.log1p(u);t(Math.abs(L*(u-L-Math.log(L))/Math.log(L)-1)<.25,"044 correction")}
for(const p of [.001,.002,.004,.008,.01]){const x=6*p/(7-5*p+Math.sqrt((7-5*p)**2+24*p*p));const val=p*Math.log(x/p)+Math.log1p(-x/3)-Math.log1p(2*x)-p*(Math.log(3/7)-1);t(Math.abs(val/p**2-5/14)<.02,"045 second")}
for(const a of [.1,.5,.8,1,1.5,2,3]){const f=x=>x*x*(Math.log(x)-a),x=Math.min(Math.E,Math.max(1,Math.exp(a-.5))),max=Math.max(f(1),f(Math.E));for(let k=0;k<=100;k++){const z=1+(Math.E-1)*k/100;t(f(z)>=f(x)-1e-12&&f(z)<=max+1e-12,"046 extrema")}}
for(const eta of [-1,1])for(const A of [10,20,40,80,160]){const c=1/6-eta,d=c/2-1/120-eta*(2*c-1/6),v=1/A+c/A**3+d/A**5;t(Math.abs(d-(eta===1?169/120:329/120))<1e-12,"047 coeff");t(Math.abs((A+eta*v)*Math.sin(v)-1)<20/A**6+1e-14,"047 residual")}return n}
console.log('通过：'+tests());
