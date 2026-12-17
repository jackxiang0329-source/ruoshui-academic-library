"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<90;i++){let m=(l+r)/2,fm=f(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
for(const theta of [.2,.6,1,2,3]){let a=2*Math.cos(theta);for(let n=1;n<=8;n++){let h=2**(1-n);near(a,2*Math.cos(theta*h),1e-13,"half angle");let z=theta*h;if(z<=.4)near(4*Math.sin(z/2)**2,z*z-z**4/12+z**6/360,z**8/19000+2e-15,"Taylor residual plus roundoff");a=Math.sqrt(2+a)}}
for(const r of [.5,1,2])for(const p of [1,2,4,6])for(const q of [-1,0,1]){let x=.08,L=-Math.log(x),v=x**(-r),exact=x**(p-1)*L**q*((p-q/L)*Math.sin(v)-r*v*Math.cos(v));let f=z=>z**p*(-Math.log(z))**q*Math.sin(z**(-r)),h=x**(r+1)*1e-6;near((f(x+h)-f(x-h))/(2*h),exact,2e-6,"oscillatory first derivative")}
for(const b of [1.01,1.2,2,4,10,100]){let A=2/(1+Math.sqrt(b))**2,B=b*A,E=(Math.sqrt(b)-1)**2/(Math.sqrt(b)+1)**2,g=t=>A*t+B/t-1;near(g(1),E,1e-13,"left alternation");near(g(Math.sqrt(b)),-E,1e-13,"middle alternation");near(g(b),E,1e-13,"right alternation");for(let j=0;j<=40;j++)ok(Math.abs(g(1+(b-1)*j/40))<=E+1e-12,"relative norm")}
function F(m,u){let s=0;for(let j=0;j<=m;j++)s+=u**(2*j+1)/(2*j+1);return ((u**(2*m+2)-1)*Math.atanh(u)+s)/(2*m+2)}
function C(m){let s=0;for(let j=0;j<=m;j++)s+=1/(2*j+1);return s/(2*m+2)}
for(let m=0;m<=6;m++){for(const u of [.1,.4,.7,.9])near(F(m,u),simpson(t=>t**(2*m+1)*Math.atanh(t),0,u),1e-9,"normalized primitive");for(const x of [50,100,200]){let u=x/Math.hypot(1,x);near(x*x*(C(m)-F(m,u))-.5*Math.log(x),(1+Math.log(4))/4,20*Math.log(x)/(x*x),"tail finite part")}}
for(let k=1;k<=40;k++){let b=(k+.5)*Math.PI,t=bisect(x=>x*Math.cos(x)-Math.sin(x),k*Math.PI,b),z=Math.atan(1/Math.hypot(1,t));near(t*Math.cos(t)-Math.sin(t),0,3e-12,"lobe root");near(z,Math.abs(Math.atan(Math.sin(t)/t)),1e-13,"lobe peak");if(k>=5)near(b**3*(z-1/b),1/6,5/b**2,"lobe correction");if(k<=5){let D=x=>(x*Math.cos(x)-Math.sin(x))/(x*x+Math.sin(x)**2);near(simpson(x=>Math.abs(D(x)),k*Math.PI,t)+simpson(x=>Math.abs(D(x)),t,(k+1)*Math.PI),2*z,1e-10,"lobe variation")}}
let u0=bisect(u=>u*Math.tanh(u)-1,.1,3),H=u=>Math.cosh(u)/u,J=u=>2*Math.PI*(u+Math.sinh(u)*Math.cosh(u))/(u*u);
for(const f of [1.001,1.01,1.1,2,5,20]){let rho=f*H(u0),lo=bisect(u=>H(u)-rho,1e-6,u0),hi=bisect(u=>H(u)-rho,u0,30);near(H(lo),rho,1e-10,"small branch");near(H(hi),rho,1e-10,"large branch");ok(J(hi)>J(lo),"area ordering");for(const u of [lo,hi]){near(J(u),2*Math.PI/(u*u)*simpson(t=>Math.cosh(t)**2,-u,u),2e-9,"surface area");near(J(u)/(2*Math.PI*H(u)**2),u/Math.cosh(u)**2+Math.tanh(u),1e-12,"area ratio")}}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
