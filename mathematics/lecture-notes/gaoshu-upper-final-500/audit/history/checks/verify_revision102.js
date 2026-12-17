'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};function integ(f,l,h,N=30000){let s=0;for(let k=0;k<N;k++)s+=f(l+(h-l)*(k+.5)/N);return s*(h-l)/N}
for(const eps of [.001,.002,.005,.01,.02]){const w=1+eps/2,j=Math.floor(w/eps-.5),s=eps/w*(Math.PI/2+j*Math.PI),lower=Math.sin(s/2)/w,upper=1/w;t(s<=Math.PI+1e-12&&Math.PI-s<Math.PI*eps/w+1e-12,"096 sample");t((upper-1)/eps>=-.5&&Math.abs((lower-1)/eps+.5)<.1,"096 correction")}
const h=.5,A=integ(s=>(h*h-s*s)*s*s*Math.cosh(s),-h,h)/integ(s=>(h*h-s*s)*Math.cosh(s),-h,h);
t(A>0&&A<h*h,"097 strict");const f=x=>x*(1-x)*((x-.5)**2-A);
for(let j=1;j<=19;j++){const x=j/20,Y=u=>integ(v=>Math.sinh(u-v)*f(v),0,u);t(Math.abs(Y(x)-Y(1-x))<1e-9,"097 reflection")}
for(let k=1;k<=20;k++){const E=j=>integ(u=>(1-u*u)**(j-1),-1,1);t(Math.abs(E(k+1)/E(k)-2*k/(2*k+1))<1e-8,"098 recurrence")}
for(const R of [2,3,4,5]){const v=integ(u=>32*u**3/(1+Math.exp(-2*R)*u*u)**4,0,1);t(v<=8&&v>=8/(1+Math.exp(-2*R))**4-1e-8,"098 tail")}
for(const A of [.01,.02,.05,.1]){const k=Math.sin(A/2),T=4*integ(s=>1/Math.sqrt(1-k*k*Math.sin(s)**2),0,Math.PI/2);t(Math.abs((T-2*Math.PI)/A**2-Math.PI/8)<.001,"099 small")}
for(let j=0;j<=40;j++){const x=j/40,G=v=>Math.min(x,v)*(1-Math.max(x,v));const val=integ(G,0,1);t(Math.abs(val-x*(1-x)/2)<1e-9,"100 Green mass");t(val<=.125+1e-9,"100 sharp bound")}
return n}
console.log('通过：'+tests());
