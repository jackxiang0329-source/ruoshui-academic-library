"use strict";
const count=(()=>{
// Finite numerical and algebraic checks; not proofs of limits.
let checks=0;
function ok(c,m){if(!c)throw Error(m);checks++;}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
for(const n of [2,3,4,8,16,32,64])for(const p of [1,2,3])for(const q of [-2,0,2]){
 const L=t=>t**p*Math.log(Math.E+n*t)**q;
 const v=simpson(t=>L(1-Math.abs(2*t-1)),0,1);
 ok(Math.abs(v-simpson(L,0,1))<1e-7*Math.max(1,v),"peak rescaling");
}
for(const n of [2,5,20,100])for(const p of [.5,1,2,3])ok(Math.abs(simpson(t=>t**p,0,1)-1/(p+1))<1e-5,"zero log exponent");
for(const l of [.25,1,4])for(const c of [-3,0,2])for(const x of [-2,-1,-.5,.5,1,2]){
 const z=c*Math.exp(-l/x**2),zp=2*l*z/x**3;
 ok(Math.abs(x**3*(3*x*x+zp)-2*l*(x**3+z)-(3*x**5-2*l*x**3))<1e-10,"ODE");
}
// Compare logarithms, avoiding underflow. Each tested power is decreasing beyond t=20.
for(const l of [.25,1,4])for(const k of [0,1,2,3,4,5,6]){
 const t=20;
 ok(2*k*Math.log(t)-l*t*t<Math.log(1e-4)&&2*k/t-2*l*t<0,"flat sample");
}
for(const h of [.5,1,2]){
 const w=t=>h*h-t*t,I0=4*(h*Math.cosh(h)-Math.sinh(h)),I2=4*((h**3+12*h)*Math.cosh(h)-(5*h*h+12)*Math.sinh(h)),A=I2/I0;
 ok(Math.abs(I0-simpson(t=>w(t)*Math.cosh(t),-h,h))<1e-9,"I0");
 ok(Math.abs(I2-simpson(t=>w(t)*t*t*Math.cosh(t),-h,h))<1e-8,"I2");
 ok(A>0&&A<h*h,"positive mean");
 for(const sign of [-1,1])ok(Math.abs(simpson(t=>Math.exp(sign*t)*w(t)*(t*t-A),-h,h))<1e-8,"moments");
 ok(simpson(t=>w(t)*t*Math.sinh(t),-h,h)>0,"odd weight");
}
return checks;
})();
console.log(count+' finite checks passed');
