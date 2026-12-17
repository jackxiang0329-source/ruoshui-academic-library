'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(let k=2;k<=40;k++){let f=1;for(let j=1;j<=k;j++)f*=k/j;const left1=(k-1)*f/k,right1=f,left2=(k-1)*(k-2)*f/k**2,right2=(k-1)*f/k;t(Math.abs((right2-left2)/(right1-left1)-2*(k-1)/k)<1e-12,"007 jump")}
for(const initial of [.1,1,3]){let v=initial;for(let k=0;k<100;k++){const u=2*v/(1+Math.sqrt(1+4*v));t(u>0&&u<v&&Math.abs(u+u*u-v)<1e-12,"008 inverse");v=u}}
for(const x of [-.02,-.01,-.005,.005,.01,.02]){let s=0;for(let j=5;j<=20;j++)s+=(-1)**(j-1)*x**(j-5)/j;t(Math.abs(s-.2)<.006,"009 residual")}
let A=0;for(let N=1;N<=3000;N++){const s=Math.sqrt(N),u=s-Math.floor(s);A+=Math.floor(s);const B=(A-2*s**3/3+N/2)/s,D=s*(B-5/6-u+u*u),P=u**3/3-u*u/2-5*u/6;t(Math.abs(D-P)<1e-8,"010 exact")}
for(const h of [.4,.6,.7,.8,.9]){const c=Math.cos(2*Math.PI/h)-1;function p(x){let z=2*Math.PI*x/h,v=1,s=1;for(let k=1;k<=45;k++){v*=-z*z/((2*k-1)*2*k);s+=v}return s-1-c*x}const Q=x=>p(x)-p(0)-x*(p(1)-p(0));for(let j=0;j<=20;j++){const x=(1-h)*j/20;t(Q(x+h)-Q(x)>-c*h/2,"011 polynomial counterexample")}}
for(const x of [.01,.02,.04,.08,.1]){let s=0,f=1;for(let j=1;j<=8;j++){for(let k=2*j;k<=2*j+1;k++)f*=k;if(j>=3)s+=(-1)**(j+1)*2*j*x**(2*j-6)/f}t(Math.abs(s-1/840)<.00001,"012 fourth")}
return n}
console.log('通过：'+tests());
