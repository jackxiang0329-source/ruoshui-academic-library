"use strict";
function runTests(){
let checks=0;
function ok(v,l){if(!v)throw Error(l);checks++}
function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<100;i++){let m=(l+r)/2,fm=f(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
function simpson(f,l,r,n=2000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
for(const s of [.2,.1,.05,.025,.0125]){let b=1-s*s/2,H=t=>(1-t)*Math.exp(t)-b,lo=bisect(H,-2,0),hi=bisect(H,0,1);near(H(lo),0,1e-13,"left root");near(H(hi),0,1e-13,"right root");near((hi-lo-2*s)/(s*s*s),11/36,.08*s,"tangent gap")}
for(const L of [10,30,100,300,600]){let u=bisect(x=>x-Math.log1p(x)-L,L,L+2*Math.log(L)+5);near(u-Math.log1p(u),L,1e-13,"escape equation");ok(Math.abs(u-L-Math.log(L))<2*Math.log(L)/L,"escape estimate")}
for(const p of [.001,.01,.1,.3,1,2,10,100,1000]){let x=bisect(t=>7*t-p*(3-t)*(1+2*t),0,3),d=5*p-7,rad=Math.sqrt(d*d+24*p*p),closed=d<0?6*p/(rad-d):(d+rad)/(4*p);near(x,closed,1e-12,"max root");near(7*x,p*(3-x)*(1+2*x),1e-11,"critical");let logG=t=>p*Math.log(t)+Math.log((3-t)/(1+2*t));ok(logG(x)>=logG(x/2)&&logG(x)>=logG((3+x)/2),"global test")}
for(const p of [1e-3,1e-4,1e-5]){let d=5*p-7,x=6*p/(Math.sqrt(d*d+24*p*p)-d),v=Math.log(x/p)+(Math.log1p(-x/3)-Math.log1p(2*x))/p;near(v,Math.log(3/7)-1,2*p,"small p")}
for(const p of [100,1000,10000]){let d=bisect(d=>p*d*(7-2*d)-7*(3-d),0,3),v=p*d/(7-2*d)*Math.exp(p*Math.log1p(-d/3));near(v,3/(7*Math.E),3/p,"large p")}
function A(u){return 2/Math.sqrt(3)*(Math.atan((2*u+1)/Math.sqrt(3))-Math.PI/6)}
function B(u){return .5*Math.log(1+u+u*u)-.5*A(u)}
function R(r,u){return r===0?A(u):r===1?B(u):u-A(u)-B(u)}
for(let m=2;m<=12;m++)for(const u of [.2,.7,1,1.5,2]){let q=Math.floor((m-2)/3),r=(m-2)%3,P=0;for(let j=0;j<q;j++){let k=3*j+r;P+=u**(k+2)/(k+2)-u**(k+1)/(k+1)}near(simpson(t=>t**(m-2)/(1+t+t*t),0,u),P+R(r,u),1e-8,"primitive")}
for(const u of [100,1000,10000])for(let r=0;r<3;r++){let L=r===0?0:r===1?Math.log(u):u-Math.log(u);near(R(r,u)-L,r===0?2*Math.PI/(3*Math.sqrt(3)):-Math.PI/(3*Math.sqrt(3)),3/u,"finite part")}
for(const l of [-1,-1/12,-.05,-.001,0,.001,.05,1/12,1]){let u=Math.max(-.5,Math.min(.5,Math.cbrt(1.5*l))),F=t=>1/32+t**4/6-l*t,m=Math.abs(l)<=1/12?1/32-.5*(1.5*Math.abs(l))**(4/3):1/24-Math.abs(l)/2;near(F(u),m,1e-13,"minimum");for(let i=0;i<=20;i++)ok(F(u)<=F(i/20-.5)+1e-13,"minimum grid");near(simpson(w=>(u-w)*w*w,-.5,u)+simpson(w=>(w-u)*w*w,u,.5)-l*u,m,1e-12,"loss integral")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
