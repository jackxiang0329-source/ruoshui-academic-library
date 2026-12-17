"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<100;i++){let m=(l+r)/2,fm=f(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
for(const n of [10,100,1000])for(const r of [0,.125,.25,.4,.5,.7,.75,.95]){let u=n+r,x=1/u,a=x*Math.floor(u)*Math.sin(2*Math.PI*r),b=(a-Math.sin(2*Math.PI*r))/x;near(a,(1-r*x)*Math.sin(2*Math.PI*r),1e-12,"phase A");near(b,-r*Math.sin(2*Math.PI*r),1e-11,"phase B")}
let h=r=>-r*Math.sin(2*Math.PI*r),dh=r=>-Math.sin(2*Math.PI*r)-2*Math.PI*r*Math.cos(2*Math.PI*r);
let r1=bisect(dh,.25,.5),r2=bisect(dh,.75,1);near(dh(r1),0,1e-12,"minimum stationary");near(dh(r2),0,1e-12,"maximum stationary");
for(let i=0;i<=100;i++)ok(h(i/100)>=h(r1)-1e-12&&h(i/100)<=h(r2)+1e-12,"range grid");
for(const l of [.05,.25,.5,.9,.99,.999]){const G=x=>Math.asin(2*Math.sqrt(l)*x/(1+x*x))/(2*Math.sqrt(l)),c=G(1),F=x=>x<-1?-2*c-G(x):x>1?2*c-G(x):G(x),f=x=>Math.abs(1-x*x)/((1+x*x)*Math.sqrt((1+x*x)**2-4*l*x*x));const E=Math.PI/2-2*c;
for(const x of [-4,-2,-1,-.3,0,.6,1,3,8]){let I=x>=0?(x<=1?simpson(f,0,x):simpson(f,0,1)+simpson(f,1,x)):-(x>=-1?simpson(f,x,0):simpson(f,x,-1)+simpson(f,-1,0));near(F(x),I,2e-7,"piecewise primitive");ok(Math.abs(F(x)-Math.atan(x))<=E+1e-12,"uniform bound")}}
for(const d of [1e-3,1e-5,1e-7]){let E=(Math.asin(Math.sqrt(d))-Math.PI/2*(1-Math.sqrt(1-d)))/Math.sqrt(1-d);near(E/Math.sqrt(d),1,Math.sqrt(d),"uniform asymptotic")}
const J=simpson(s=>{if(s===1)return 1;let t=s/(1-s);return t/(1+t**3)/(1-s)**2},0,1),I=simpson(s=>{if(s===1)return 0;let t=s/(1-s);return t**4/(1+t**3)**3/(1-s)**2},0,1);
near(J,2*Math.PI/(3*Math.sqrt(3)),1e-9,"rational J");near(I,J/9,1e-9,"rational I");
for(const a of [.25,1,2,3]){let A=simpson(s=>{if(s===1)return 0;let t=s/(1-s);return 4.5*a*a*t*t/(1+t**3)**2/(1-s)**2},0,1),V=18*Math.PI*a**3*I;near(A,1.5*a*a,1e-9,"area");near(V,4*Math.PI**2*a**3/(3*Math.sqrt(3)),1e-9,"volume");near(V/(2*Math.PI*A),4*Math.PI*a/(9*Math.sqrt(3)),1e-9,"centroid")}
function T(a){if(a===1)return 1;if(a<1){let w=Math.sqrt(1-a*a);return Math.acos(a)/w}let d=Math.sqrt(a*a-1);return Math.log(a+d)/d}
for(const a of [.1,.5,.9,.999,1,1.001,1.2,2,5,20]){let t=T(a),M=Math.exp(-a*t);near(t,simpson(s=>1/Math.sqrt(1+(a*a-1)*s*s),0,1),2e-7,"unified T");let y=x=>a===1?x*Math.exp(-x):a<1?Math.exp(-a*x)*Math.sin(Math.sqrt(1-a*a)*x)/Math.sqrt(1-a*a):Math.exp(-a*x)*Math.sinh(Math.sqrt(a*a-1)*x)/Math.sqrt(a*a-1);near(y(t),M,1e-12,"peak value");for(let i=0;i<=20;i++)ok(Math.abs(y(i*t/4))<=M+1e-12,"peak grid")}
for(const e of [-.001,-.0001,.0001,.001])near((T(1+e)-1)/e,-1/3,Math.abs(e),"critical derivative");
for(const a of [20,100,1000])near(a*Math.exp(-a*T(a)),.5,3*Math.log(a)/a**2,"strong damping");
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
