"use strict";
const count=(()=>{
// Independent finite checks, not replacements for the proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<60;i++){const m=(l+r)/2;if(f(m)*fl>0)l=m;else r=m;}return (l+r)/2;}
const H=u=>2*u**3-2*u,c=4/(3*Math.sqrt(3)),u0=-1/Math.sqrt(3);
for(const lambda of [-.7,-.3,-.05,0,.05,.3,.7]){
 const roots=[bisect(u=>H(u)-lambda,-2,u0),bisect(u=>H(u)-lambda,u0,-u0),bisect(u=>H(u)-lambda,-u0,2)];
 const Q=u=>u**4-2*u*u-2*lambda*u;
 for(const u of roots){ok(close(H(u),lambda),"normal equation");for(const e of [.01,.1,1,2]){const t=Math.sqrt(e)*u,b=1/2+e,A=lambda*e**1.5;ok(close((t-A)**2+(t*t-b)**2,A*A+b*b+e*e*Q(u)),"distance scaling");}}
 ok(lambda===0?close(Q(roots[0]),Q(roots[2])):lambda>0?Q(roots[2])<Q(roots[0]):Q(roots[0])<Q(roots[2]),"nearest branch");
}
for(const d of [.01,.001,.0001,.00001]){
 const l=c-d,lo=bisect(u=>H(u)-l,-2,u0),hi=bisect(u=>H(u)-l,u0,-u0);
 ok(Math.abs((hi-lo)/Math.sqrt(d)-2/Math.sqrt(2*Math.sqrt(3)))<.1*Math.sqrt(d),"fold spacing");
}
const a=Math.SQRT2;
for(const x of [-2,-.8,0,.25,1.1,3])for(const C of [-3,0,2])for(const D of [-1,0,4]){
 const F=t=>t*t+C*t+D,dd=(f,h)=>f(x+2*h)-2*f(x+h)+f(x);
 ok(close(dd(F,1),2)&&close(dd(F,a),4),"quadratic differences");
}
for(const h of [1,a]){
 const f=x=>Math.sin(2*Math.PI*x/h),k=h===1?a:1;
 ok(close(f(.3+2*h)-2*f(.3+h)+f(.3),0),"single step counterexample");
 ok(Math.abs(f(.3+2*k)-2*f(.3+k)+f(.3))>1e-3,"other step nonzero");
}
// Explicit tail examples: y=1+c exp(-x), q=y''/y.
for(const c of [.1,.5,1,2])for(const x of [0,1,2,5,10]){
 const y=1+c*Math.exp(-x),q=c*Math.exp(-x)/y;
 ok(close(q*y,c*Math.exp(-x)),"positive tail solution");
 ok(y>1&&q>0,"strict tail");
}
// Compact support example, integrate backward from y(1)=1,y'(1)=0 with RK4.
let y=1,z=0,N=2000,dt=-1/N;
for(let i=0;i<N;i++){
 const x=1+i*dt,q=x=>(1-x)**2;
 const k1=z,l1=q(x)*y,k2=z+dt*l1/2,l2=q(x+dt/2)*(y+dt*k1/2);
 const k3=z+dt*l2/2,l3=q(x+dt/2)*(y+dt*k2/2),k4=z+dt*l3,l4=q(x+dt)*(y+dt*k3);
 y+=dt*(k1+2*k2+2*k3+k4)/6;z+=dt*(l1+2*l2+2*l3+l4)/6;
 if(i%100===0)ok(y>=1&&z<0,"backward positive monotone");
}
ok(y>1&&z<0,"compact support left endpoint");
return checks;
})();
console.log(count+' finite checks passed');
