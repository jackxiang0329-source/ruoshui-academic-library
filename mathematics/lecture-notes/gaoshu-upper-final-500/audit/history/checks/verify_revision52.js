"use strict";
const count=(()=>{
// Independent finite numerical tests; proofs are in the text.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=400){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
for(const x of [10,20,40,80,100])for(const b of [-3,0,2]){
 const y=b*Math.exp(-x)+simpson(t=>Math.exp(t-x)*Math.sin(t*t),Math.max(0,x-30),x,Math.ceil(200*x)*2);
 const e=x*x*(y+Math.cos(x*x)/(2*x))-.25*Math.sin(x*x);
 ok(Math.abs(e)<1/x,"chirp second order");
}
for(const n of [1,2,3,4,5,6,7,8])for(const x of [-3,-.5,0,1,5,20]){
 const f=z=>Array.from({length:n},(_,j)=>2**(-j-1)*Math.sin(4**(-j-1)*z)).reduce((a,b)=>a+b,0);
 const F=Array.from({length:n},(_,j)=>2**(j+1)*(1-Math.cos(4**(-j-1)*x))).reduce((a,b)=>a+b,0);
 ok(close(F,simpson(f,0,x,2000),1e-9),"primitive finite sum");
 ok(close(f(x+2*Math.PI*4**n),f(x),1e-9),"common period");
}
for(let j=1;j<=10;j++){
 const x=Math.PI*4**j;
 const F=Array.from({length:20},(_,i)=>2**(i+1)*(1-Math.cos(4**(-i-1)*x))).reduce((a,b)=>a+b,0);
 ok(F>=2**(j+1)-1e-8,"low frequency growth");
}
for(const [V,M] of [[.2,1],[.5,1],[.9,1],[1,2],[3,5],[4.5,5]]){
 const lo=Math.sqrt(1+V*V),hi=1+(Math.sqrt(1+M*M)-1)*V/M;
 for(const k of [10,100,1000]){
 const d=Math.min(.1,(1-V/M)/4,V/(8*M))/k,a=V/(1-d);
 const p=t=>-a*(t-.5)/d;
 const L=(1-2*d)*Math.hypot(1,a)+simpson(t=>Math.hypot(1,p(t)),.5-d,.5+d);
 ok(a<M&&close(a*(1-d),V),"lower construction constraints");
 ok(L>lo&&L<hi&&L-lo<4*d*Math.hypot(1,M),"lower length");
 const w=V/(2*M)-d;
 const U=2*w*Math.hypot(1,M)+1-2*w-4*d+4*simpson(t=>Math.hypot(1,M*t/d),0,d);
 ok(w>0&&w+2*d<.5&&close(2*M*(w+d),V),"upper construction constraints");
 ok(U>lo&&U<hi&&hi-U<4*d*Math.hypot(1,M),"upper length");
 }
}
return checks;
})();
console.log(count+' finite checks passed');
