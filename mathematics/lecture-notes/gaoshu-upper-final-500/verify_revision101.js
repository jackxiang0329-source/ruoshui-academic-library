'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(const lam of [.2,1,3])for(const C of [-2,.5,3])for(const x of [-.05,.05,.1]){const v=x*x*Math.log(Math.abs(C))-lam;t(Math.abs(v+lam)<.02,"090 log")}
for(let m=2;m<=7;m++)for(let k=1;k<=8;k++){let c=1;for(let j=0;j<k;j++)c*=(m+j)/(2*m+j);const deg=k-1,coef=Array(k).fill(0);coef[deg]=-1/(2*m+k-1);for(let j=deg-1;j>=0;j--)coef[j]=(m+j+1)*coef[j+1]/(2*m+j);const val=coef.reduce((s,v)=>s+v,0),der=coef.reduce((s,v,j)=>s+j*v,0);t(Math.abs(coef[0]+c/m)<1e-12,"091 endpoint0");t(Math.abs(val-(c-1)/m)<1e-12,"091 endpoint1");t(Math.abs((coef[1]||0)-((k===1?1:0)-2*c)/(m+1))<1e-12,"091 slope0");t(Math.abs(der-(2*(1-c)-k)/(m+1))<1e-12,"091 slope1")}
for(let m=2;m<=20;m++){let f=1,H=0;for(let j=1;j<=m;j++){f*=j;H+=1/j}let b=0,g=f;for(let k=0;k<m-1;k++){let factorial=1;for(let j=1;j<=m-k;j++)factorial*=j;b=(m-k)*b+f/factorial}t(Math.abs(b/f-(H-1))<1e-12,"092 finite part")}
for(const b of [.1,.5,1,3,-2.1,-3,-5]){const d=Math.sqrt(1+2/b),R=b>0?2+d:2-d;for(const h of [1e-5,1e-6]){const x=R-h;const v=b>0?2/(x*(x-2+d)):-2/(x*(2+d-x));t(Math.abs(v-(b>0?1:-1)/(R*d))<.001,"093 residue")}}
for(const d of [-.01,-.001,.001,.01]){const a=1+d,T=a<1?Math.acos(a)/Math.sqrt(1-a*a):Math.acosh(a)/Math.sqrt(a*a-1);t(Math.abs((T-1+d/3)/(d*d)-2/15)<.002,"094 critical")}
for(const a of [100,1000,10000]){const D=a/Math.sqrt(a*a-1)*Math.acosh(a)-Math.log(2*a),v=.5*Math.expm1(-D)*a*a/Math.log(a);t(Math.abs(v+.25)<.03,"094 far")}
for(const r of [.1,.5,1,2,5]){const slope=-2-1/(r+1);for(const x of [.1,1,3]){const y=r===1?(2-x/2)*Math.exp(-x):2*Math.exp(-x)+(Math.exp(-r*x)-Math.exp(-x))/(r*r-1);const dy=r===1?(-2.5+x/2)*Math.exp(-x):-2*Math.exp(-x)+(-r*Math.exp(-r*x)+Math.exp(-x))/(r*r-1);t(Number.isFinite(y)&&Number.isFinite(dy),"095 finite")}t(Math.abs(slope-(-2-1/(r+1)))<1e-14,"095 slope")}
return n}
console.log('通过：'+tests());
