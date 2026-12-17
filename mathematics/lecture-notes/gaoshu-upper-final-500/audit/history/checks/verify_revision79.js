"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,n=1600){let h=(r-l)/n,s=fn(l)+fn(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
function bis(fn,l,r){let fl=fn(l);if(fn(r)*fl>0)throw Error("unbracketed root");for(let i=0;i<75;i++){let m=(l+r)/2;if(fn(m)*fl>0)l=m;else r=m}return(l+r)/2}
for(let m=2;m<=6;m++)for(let shift of [-2,0,1.5]){let a=Array.from({length:m+1},(_,i)=>shift+i*.7+i*i*.1),c=a.map((v,i)=>1/a.reduce((p,w,j)=>j===i?p:p*(v-w),1)),S=a.reduce((p,v)=>p+v,0),S2=a.reduce((p,v)=>p+v*v,0);
for(let k=0;k<=m+2;k++){let z=a.reduce((p,v,j)=>p+c[j]*v**k,0);near(z,k<m?0:k===m?1:k===m+1?S:(S*S+S2)/2,1e-8,"moment")}
let fac=Array.from({length:m},(_,i)=>i+1).reduce((a,b)=>a*b,1);for(let x of [-3,-1,-.5,.5,1,3]){let z=fac*a.reduce((p,v,j)=>p+c[j]*Math.exp(v*x),0)/x**m;ok(z>Math.min(Math.exp(a[0]*x),Math.exp(a[m]*x))&&z<Math.max(Math.exp(a[0]*x),Math.exp(a[m]*x)),"exponential bounds")}}
for(let x of [.002,.005,.01,.02,.05,.1,.3,1,2,3,5,10]){let N=1+x*x;let upper=bis(y=>y-Math.log(y)-N,1,N+Math.log(N)+2);let lower=bis(v=>Math.log(v)-Math.exp(-N)*v,1,Math.exp(N)<Math.E?Math.exp(N):Math.E);let y=Math.exp(-N)*lower;
near(upper-Math.log(upper),N,1e-10,"upper equation");near(y-Math.log(y),N,1e-10,"lower equation");
if(x<=.02){near((upper-1-Math.SQRT2*x)/x**2,2/3,.02,"upper curvature");near((y-1+Math.SQRT2*x)/x**2,2/3,.02,"lower curvature")}
if(x>=3){near(N*(upper-N-Math.log(N))/Math.log(N),1,.25,"upper scale");if(N<20)near(Math.expm1(y)*Math.exp(N),1,.01,"lower scale")}}
for(let lambda of [.25,.5,1,2,3,4,5]){let a=lambda/2,C=1+lambda**2/12,goal=Math.exp(-a*a/2)*(2*a-a*C*C+2*C*a**3/3)+simp(u=>Math.exp(-u*u/2)*(-(u**4)/4+u**6/18),-a,a);
for(let n of [400,1600,6400,25600]){let h=1/Math.sqrt(n),z=lambda*h,x=(n+1)*z/Math.expm1(z),l=(x-n)*h,b=(Math.exp(z)*x-n)*h;near(x-n+a/h,C,.1,"center");let M=simp(u=>Math.exp(n*Math.log1p(h*u)-u/h),l,b);let leading=simp(u=>Math.exp(-u*u/2),-a,a);near(n*(M-leading),goal,.08,"window correction");
for(let factor of [.5,.9,1.1,2])ok(((n+1)*z-Math.expm1(z)*factor*x)*(1-factor)>0,"derivative sign")}}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
