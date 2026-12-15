'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(const x of [-100,-50,-20,20,50,100]){const z=1/x;const F=(Math.log1p(-Math.SQRT2*z+z*z)-Math.log1p(Math.SQRT2*z+z*z))/(2*Math.SQRT2);t(Math.abs((F+z)/z**3-1/3)<.002,"060 tail")}
for(const x of [.5,1,2,3,5])for(const a of [1e-4,1e-5,1e-6]){const B=Math.log(2*x/Math.sqrt(1+x*x)),w=Math.sqrt(1-a)/Math.sqrt(1+a/x**2),F=Math.atanh(w)/Math.sqrt(1-a),L=Math.log(1/a);t(Math.abs((F-L/2-B-a*L/4)/a-(B/2+(1/x**2-1)/4))<.004,"061 next")}
for(const v of [.1,.2,.4,.6,.8])for(const N of [100,200,500,1000]){let s=0;for(let k=0;k<300;k++)s+=k*k*N/(N+k)*v**k*(1-v);t(Math.abs(s-v*(1+v)/(1-v)**2)<.2*(1+v*(1+v)/(1-v)**2),"062 second")}
for(const lam of [-5,-3,-1,0,1,3,5])for(const L of [100,200,500]){const s=L*L*(1/(2*(2+lam/L))-.25+lam/(8*L));t(Math.abs(s-lam*lam/16)<.06,"063 second")}
for(let m=2;m<=12;m++)for(const x of [2,3,5,10]){let s=0;const N=10000;for(let k=0;k<N;k++){const v=(k+.5)/N;s+=v**(4*m-2)/(1+(v/x)**(2*m))/N}const target=1/(4*m-1);t(s<=target+1e-6&&s>=target-x**(-2*m)/(6*m-1)-1e-6,"064 rigorous bound")}
for(const k of [5,10,20,30,50]){const b=(k+.5)*Math.PI;let l=0,h=2/b;for(let j=0;j<60;j++){const d=(l+h)/2;if(d+1/Math.tan(d)>b)l=d;else h=d}const d=(l+h)/2,peak=Math.atan(1/Math.hypot(1,b-d));t(Math.abs(b**5*(peak-1/b-1/(6*b**3))-29/120)<.006,"065 fifth")}
return n}
console.log('通过：'+tests());
