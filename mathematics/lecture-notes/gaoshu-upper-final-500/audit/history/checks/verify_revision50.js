"use strict";
const count=(()=>{
// Finite checks only; general arguments are in the solutions.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function simpson(f,a,b,n=4000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
for(let n=2;n<=100;n++){
const t=1/n;
const d=(1+t)**(-.5)-2/(Math.sqrt(1+t)+1)-.5*((1+t)**(-.5)-1)+t/24*((1+t)**(-1.5)-1);
ok(Math.abs(d)<=.02*t**4+1e-14,"power sum difference");
}
let sum=0;const C=-1.4603545088095868;
for(let n=1;n<=1000;n++){sum+=1/Math.sqrt(n);if([10,20,50,100,200,500,1000].includes(n)){const v=(sum-2*Math.sqrt(n)-C-.5/Math.sqrt(n))*n**1.5;ok(Math.abs(v+1/24)<.001,"power sum correction");}}
for(let m=2;m<=12;m++){
 const angles=Array.from({length:m},(_,k)=>(2*k+1)*Math.PI/(2*m));
 ok(close(angles.reduce((s,t)=>s+Math.cos(t),0),0),"cosine cancellation");
 ok(close(angles.reduce((s,t)=>s+Math.sin(t),0),1/Math.sin(Math.PI/(2*m))),"sine sum");
 for(const x of [-3,-1,-.5,0,.4,1,2,4]){const val=angles.reduce((s,t)=>s+(1-Math.cos(t)*x)/(x*x-2*Math.cos(t)*x+1),0)/m;ok(close(val,1/(1+x**(2*m))),"real partial fractions");}
 const F=x=>angles.reduce((s,t)=>{const c=Math.cos(t),v=Math.sin(t);return s-c/2*Math.log(x*x-2*c*x+1)+v*(Math.atan((x-c)/v)-t+Math.PI/2)},0)/m;
 ok(close(F(0),0),"primitive origin");
 ok(close(F(2),simpson(x=>1/(1+x**(2*m)),0,2),1e-8),"primitive integral");
}
for(const m of [1,2,3])for(const phi of [0,.2,1,Math.PI]){
const d=2*Math.sin(phi/2);
for(const c of [0,.3*d,.8*d,d,1+d]){
 const area=c>=d?0:Math.sqrt(d*d-c*c)-c*Math.acos(c/d);
 const num=.5*simpson(t=>Math.max(0,Math.cos(m*t)-Math.cos(m*t-phi)-c),0,2*Math.PI,24000);
 ok(close(num,area,2e-7),"polar area");
}
if(d>0)for(const eta of [.01,.001,.0001]){
const eps=d*eta,c=d-eps,beta=Math.acos(c/d);
const area=simpson(t=>d*Math.cos(t)-c,0,beta);
ok(Math.abs(area/eps**1.5/((2/3)*Math.sqrt(2/d))-1)<.002,"polar critical constant");
}}
for(const sign of [-1,1])for(const center of [-2,0,3])for(const x of [-8,-3,-1,0,1,3,8]){
const y=sign*Math.tanh(x-center),yp=sign*(1-y*y),ypp=-2*sign*y*yp;
ok(close(ypp,2*y*(y*y-1)),"ODE solution");ok(close(yp*yp,(1-y*y)**2),"energy identity");
}
ok(close(simpson(x=>(1-Math.tanh(x)**2)**2,-15,15),4/3,1e-8),"energy integral");
return checks;
})();
console.log(count+' finite checks passed');
