'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};function integ(f,l,h,N=20000){let s=0;for(let k=0;k<N;k++)s+=f(l+(h-l)*(k+.5)/N);return s*(h-l)/N}
let u=1.2;for(let k=0;k<12;k++)u-=(u*Math.tanh(u)-1)/(Math.tanh(u)+u/Math.cosh(u)**2);const H=x=>Math.cosh(x)/x,rho=H(u);for(const ep of [.0001,.00001,.000001]){function bis(l,h,sign){for(let k=0;k<60;k++){const m=(l+h)/2;if(sign*(H(m)-rho-ep)>0)h=m;else l=m}return(l+h)/2}const l=bis(.1,u,-1),r=bis(u,4,1);t(Math.abs((r-l)/Math.sqrt(ep)-2*Math.sqrt(2/rho))<.001,"084 splitting")}
for(const a of [100,1000,10000,100000]){const B=Math.log(a),eps=1/(a-1),phi=z=>2*z/(1+z+Math.hypot(1,z));const val=(1+eps)*Math.exp(-eps*B)*integ(v=>Math.exp(eps*v)*phi(Math.exp(v)),-35,B,100000);t(Math.abs(a/(B*B)*(val-B-1+Math.log(2))+.5)<.7,"085 log correction")}
for(const d of [.00001,.00005,.0001,.0002,.0005]){const s=.5*Math.log1p(Math.E**2*(-Math.expm1(-2*d)));t(Math.abs((s-Math.E**2*d)/(d*d)+Math.E**2+Math.E**4)<.5,"086 second")}
for(const d of [.2,.5,1,2])for(const z of [.001,.002,.005]){const ep=d*z;const v=integ(w=>2*Math.asin(Math.sqrt(w/(2*d))),0,ep,100000);const target=Math.sqrt(2/d)/(30*d);t(Math.abs((v-(2/3)*Math.sqrt(2/d)*ep**1.5)/ep**2.5-target)<.01*(1+target),"087 next")}
for(let j=0;j<=40;j++){const d=j/40,r=(Math.sqrt(1+8*d)-1)/2,P=x=>x**5/5-2*d*x**3/3+d*d*x,Q=x=>x**3/3-d*x*x+d*d*x;const value=P(r)-Q(r)-Q(d)+Q(1)-P(1)+P(Math.sqrt(d));const num=integ(x=>{const A=d-x*x,B=x-d;return A<0?B*B-A*A:B<0?A*A-B*B:Math.max(A*A,B*B)},0,1);t(Math.abs(value-num)<1e-8,"088 volume")}
for(const q of [1.1,1.5,2,3,4])for(const P of [20,40,80]){const b=(2*q-2)/(2*q-1);const I=integ(v=>v**(2*q-2)*(1+(v/P)**2)**(-q),0,1,100000);const R=(1+P**(-2))**(1-q)/((2*q-1)*I)**b;t(Math.abs(P*P*(R-1)+(q-1)/(2*q+1))<.04,"089 correction")}
return n}
console.log('通过：'+tests());
